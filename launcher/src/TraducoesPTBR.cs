using System;
using System.IO;
using System.Net;
using System.Text.RegularExpressions;
using System.Text;
using System.Linq;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Runtime.InteropServices;
using System.Security.Cryptography;
using System.Web.Script.Serialization;
using System.Windows.Forms;

// Trecho de um arquivo grande: o pacote leva só os bytes que mudam e o backup guarda só os originais deles.
public class Patch { public long offset, size; public string blob, original_sha256, patched_sha256; }
// Entrada com ranges: o arquivo precisa existir com baseline_sha256; size é o tamanho do arquivo inteiro.
public class Entry { public string path, source, baseline_sha256, original_sha256, patched_sha256, blob; public long size; public Patch[] ranges; }
public class IndexEntry { public string path, sha256; }
public class Manifest { public Entry[] files; public Entry[] previous_files; public IndexEntry[] indexes; }
public class BackupEntry { public string path, sha256, patched_sha256; public bool existed; public List<Patch> ranges; }
public class Journal { public string root; public bool complete; public List<BackupEntry> files = new List<BackupEntry>(); }

// Dados de cada jogo suportado. Todos seguem o mesmo padrão de tela e de pacote: uma pasta (Pasta) com manifest.json,
// payload/, traducao.json (versão da tradução e última versão do jogo traduzida) e, opcionalmente, icone.png (senão,
// o ícone vem do executável do jogo). A pasta pode estar ao lado do launcher ou vir do catálogo (Pacotes).
// ManifestSha256 só autoriza o pacote local ao lado do exe; os baixados são autorizados pelo catálogo assinado.
// Os textos da tela saem de Textos.
public class Jogo {
    public string Id, Nome, Plataforma, Pasta, Exe, Processo, PastaDados, ManifestSha256, BackupName;
    public Func<IEnumerable<string>> Candidatos;
    // Versão do jogo instalado, no mesmo formato do campo "jogo" de traducao.json; null se não der para ler.
    public Func<string, string> VersaoInstalada;
    public string Base { get { return Path.Combine(AppDomain.CurrentDomain.BaseDirectory, Pasta); } }
    public InfoTraducao Info { get { return InfoTraducao.Ler(Base); } }
    public override string ToString() { return Nome; }
}

// <Pasta>/traducao.json. Os montadores (PGR/extrator/aplicar.py, ChaosZeroNightmare/extrator/montar.py)
// gravam "jogo" ao gerar o pacote; "traducao" muda à mão a cada release do jogo.
public class InfoTraducao {
    public string traducao, jogo, atualizado_em, conteudo;
    public static InfoTraducao Ler(string pasta) {
        try {
            string p = Path.Combine(pasta, "traducao.json");
            if (File.Exists(p)) return new JavaScriptSerializer().Deserialize<InfoTraducao>(File.ReadAllText(p, Encoding.UTF8)) ?? new InfoTraducao();
        } catch { }
        return new InfoTraducao();
    }
}

public static class Jogos {
    public static readonly Jogo PGR = new Jogo {
        Id = "pgr", Nome = "Punishing: Gray Raven", Plataforma = "Steam", Pasta = "PGR",
        Exe = "PGR.exe", Processo = "PGR", PastaDados = "PGR_Data",
        ManifestSha256 = "a046e7fdab5df1992d4bb77fb28b1bb598d6a72bfde27a4d9d1108c0a0f3b7e0",
        BackupName = ".PGR_PTBR_Backup_v4.9",
        Candidatos = Deteccao.CandidatosPGR, VersaoInstalada = Versoes.PGR
    };
    // Chaos Zero Nightmare: o pacote (ChaosZeroNightmare\manifest.json + payload) é gerado por
    // ChaosZeroNightmare/extrator/montar.py; os testes A a D estão no AGENTS.md. Ao gerar um pacote novo,
    // troque ManifestSha256 pelo SHA-256 que o montador imprime e recompile.
    public static readonly Jogo CZN = new Jogo {
        Id = "czn", Nome = "Chaos Zero Nightmare", Plataforma = "STOVE", Pasta = "ChaosZeroNightmare",
        Exe = @"bin\ucldr_ChaosZeroNightmare_GL_loader_x64.exe", Processo = "ucldr_ChaosZeroNightmare_GL_loader_x64",
        PastaDados = @"bin\appdata\cznlive\gameres", ManifestSha256 = "b14881c0aec220925e1af95d31919e57e579cdc4f2f6e8b8ce6d40738c91bee5",
        BackupName = ".CZN_PTBR_Backup",
        Candidatos = Deteccao.CandidatosCZN, VersaoInstalada = Versoes.CZN
    };
    // Jogos conhecidos; a tela inicial lista todos, em ordem alfabética (os sem pacote aparecem como "não incluída").
    public static readonly Jogo[] Todos = { PGR, CZN };
    public static Jogo Por(string id) {
        var j = Todos.FirstOrDefault(x => String.Equals(x.Id, id, StringComparison.OrdinalIgnoreCase));
        if (j == null) throw new Exception("Jogo desconhecido: " + id);
        return j;
    }
}

// Leitura da versão do jogo instalado (só lê arquivos pequenos da pasta do jogo).
public static class Versoes {
    // PGR: version.json na raiz, no formato {package_version:4.9.1} (sem aspas).
    public static string PGR(string pasta) {
        try {
            var m = Regex.Match(File.ReadAllText(Path.Combine(pasta, "version.json")), @"package_version\W*(\d+(?:\.\d+)*)");
            return m.Success ? m.Groups[1].Value : null;
        } catch { return null; }
    }
    // CZN: build no cabeçalho do manifest.ssra (magia "SSRA", uint32 do build no offset 8).
    public static string CZN(string pasta) {
        try {
            var b = new byte[12];
            using (var s = File.OpenRead(Path.Combine(pasta, @"bin\appdata\cznlive\gameres\manifest.ssra")))
                if (s.Read(b, 0, 12) != 12) return null;
            if (Encoding.ASCII.GetString(b, 0, 4) != "SSRA") return null;
            return "build " + BitConverter.ToUInt32(b, 8);
        } catch { return null; }
    }
}

// O que a tela diz de um jogo: versão instalada, versão para a qual a tradução foi feita e se combinam.
public enum Compatibilidade { SemPacote, SemPasta, Desconhecida, Compativel, Incompativel }
public class Situacao {
    public Compatibilidade Estado;
    public string Instalada, Feita, Traducao, AtualizadaEm;   // AtualizadaEm: data da última atualização da tradução (aaaa-mm-dd)
    public bool Aplicada, IndicesMudaram;
    public Pacote Pacote;                  // pacote escolhido para a versão instalada (null: nenhum conhecido)

    public static Situacao Avaliar(Jogo j, string pasta) {
        var s = new Situacao();
        bool temPasta = !string.IsNullOrEmpty(pasta) && File.Exists(Path.Combine(pasta, j.Exe));
        if (temPasta) {
            s.Instalada = j.VersaoInstalada == null ? null : j.VersaoInstalada(pasta);
            try { s.Aplicada = File.Exists(Path.Combine(pasta, j.BackupName, "journal.json")); } catch { }
        }
        s.Pacote = Pacotes.Escolher(j, s.Instalada);
        var info = j.Info;
        s.Feita = s.Pacote != null ? s.Pacote.JogoVersao : info.jogo;
        s.Traducao = (s.Pacote != null ? s.Pacote.Traducao : info.traducao) ?? "?";
        s.AtualizadaEm = s.Pacote != null ? s.Pacote.AtualizadoEm : info.atualizado_em;
        if (s.Pacote == null) s.Estado = Compatibilidade.SemPacote;
        else if (!temPasta) s.Estado = Compatibilidade.SemPasta;
        else if (string.IsNullOrEmpty(s.Instalada) || string.IsNullOrEmpty(s.Feita)) s.Estado = Compatibilidade.Desconhecida;
        else if (!String.Equals(s.Instalada, s.Feita, StringComparison.OrdinalIgnoreCase)) s.Estado = Compatibilidade.Incompativel;
        else {
            // Mesma versão, mas recursos atualizados depois (hotfix) mudam os índices conferidos pelo pacote.
            s.IndicesMudaram = !Installer.IndicesConferem(pasta, s.Pacote.Indices);
            s.Estado = s.IndicesMudaram ? Compatibilidade.Incompativel : Compatibilidade.Compativel;
        }
        return s;
    }

    // Linhas do cartão da tela inicial: a situação, o detalhe e, se houver, a data da última atualização da tradução.
    public string Cartao(Jogo j) {
        string data = Pacote != null || Traducao != "?" ? Textos.Data(AtualizadaEm, "\nAtualizada em ", "") : "";
        return Situacao2(j) + data;
    }
    string Situacao2(Jogo j) {
        switch (Estado) {
            case Compatibilidade.SemPacote:
                return "Tradução em desenvolvimento\n" + (Traducao != "?" ? "v" + Traducao + " · " : "") + (Instalada != null ? "jogo instalado: " + Instalada : "ainda sem pacote");
            case Compatibilidade.SemPasta: return "Pasta do jogo não encontrada\nclique para escolher";
            case Compatibilidade.Desconhecida: return "Versão do jogo não identificada\ntradução v" + Traducao + " feita para " + (Feita ?? "?");
            case Compatibilidade.Compativel:
                return (Aplicada ? "PT-BR v" + Traducao + " instalado" : "Pronto para aplicar") + "\nJogo " + Instalada + " · compatível";
            default:
                return IndicesMudaram ? "Recursos do jogo atualizados\naguarde uma nova versão da tradução"
                                      : "Jogo " + Instalada + " · tradução feita para " + Feita + "\naguarde uma nova versão da tradução";
        }
    }

    // Uma linha para a tela do jogo.
    public string Linha() {
        switch (Estado) {
            case Compatibilidade.SemPacote: return "A tradução deste jogo ainda não está incluída neste pacote." + (Instalada != null ? " Jogo instalado: " + Instalada + "." : "");
            case Compatibilidade.SemPasta: return "Selecione a pasta do jogo para conferir a versão instalada.";
            case Compatibilidade.Desconhecida: return "Não foi possível ler a versão do jogo instalado. A tradução foi feita para " + (Feita ?? "?") + ".";
            case Compatibilidade.Compativel:
                return "Jogo instalado: " + Instalada + ". Compatível com esta tradução" + (Aplicada ? " (já aplicada)." : ".") + Download();
            default:
                return IndicesMudaram
                    ? "Jogo instalado: " + Instalada + ", mas os recursos foram atualizados depois da tradução. Aguarde uma nova versão da tradução."
                    : "Jogo instalado: " + Instalada + ". A tradução foi feita para " + Feita + ". Aguarde uma nova versão da tradução.";
        }
    }

    string Download() {
        if (Pacote == null || Pacote.Baixado || Pacote.Entrada == null) return "";
        return " O pacote (" + Math.Max(1, Pacote.Entrada.tamanho >> 20) + " MB) será baixado do GitHub ao aplicar.";
    }

    public Color Cor {
        get {
            return Estado == Compatibilidade.Compativel ? Visual.Ok
                 : Estado == Compatibilidade.Incompativel ? Visual.Alerta : Visual.TextoFraco;
        }
    }
}

// Textos da tela, iguais para todos os jogos (só mudam nome, plataforma e versões).
public static class Textos {
    public static string Subtitulo(Jogo j, Situacao s) {
        if (s.Pacote == null && s.Traducao == "?") return "Tradução PT-BR em desenvolvimento · cliente " + j.Plataforma;
        return "Tradução PT-BR v" + s.Traducao + Data(s.AtualizadaEm, " (atualizada em ", ")") + " · cliente " + j.Plataforma +
               " · última versão do jogo traduzida: " + (s.Feita ?? "?");
    }
    // "2026-12-08" -> "08/12/2026", entre o prefixo e o sufixo; vazio se a data faltar ou não for reconhecida.
    public static string Data(string iso, string antes, string depois) {
        DateTime d;
        if (string.IsNullOrEmpty(iso) || !DateTime.TryParseExact(iso, "yyyy-MM-dd", System.Globalization.CultureInfo.InvariantCulture,
                                                                  System.Globalization.DateTimeStyles.None, out d)) return "";
        return antes + d.ToString("dd/MM/yyyy") + depois;
    }
    public static string Detalhes(Jogo j, Situacao s) {
        string conteudo = s.Pacote != null ? s.Pacote.Conteudo : j.Info.conteudo;
        return (string.IsNullOrEmpty(conteudo) ? "" : conteudo + "\r\n\r\n") +
               "Aplicar tradução baixa o pacote se preciso, confere os arquivos do jogo, guarda os originais num backup dentro da pasta do jogo e instala o PT-BR.\r\n" +
               "Restaurar original devolve os arquivos originais pelo backup e remove o que a tradução adicionou.";
    }
    public static string Aplicado(Jogo j) {
        string v = Installer.PacoteAtual != null ? Installer.PacoteAtual.Traducao : j.Info.traducao;
        return j.Nome + ": tradução PT-BR v" + (v ?? "?") + " aplicada e conferida. Abra o jogo pela " + j.Plataforma + ", com o idioma em inglês.";
    }
    public static string Ajuda(Jogo j) {
        return "1. Atualize o jogo pela " + j.Plataforma + " e feche-o.\n" +
               "2. Confira na tela inicial se a versão instalada é compatível com a tradução.\n" +
               "3. Selecione a pasta do jogo e clique em Aplicar tradução. A verificação e o backup são automáticos.\n" +
               "4. Abra o jogo pela " + j.Plataforma + ", com o idioma em inglês.\n" +
               "5. Para voltar ao original, clique em Restaurar original.\n" +
               "6. Se o jogo atualizar, restaure o original e espere uma nova versão da tradução (botão Atualizações na tela inicial).";
    }
}

// ---- Catálogo de pacotes (catalogo.json + catalogo.sig na branch main do repositório; launcher/release.py gera).
// O launcher só aceita um catálogo assinado pela chave privada do projeto; a pública fica abaixo.
public class EntradaCatalogo {
    public string traducao, jogo, atualizado_em, conteudo, tag, url, sha256, manifest_sha256;
    public long tamanho;
    public Dictionary<string, string> indices;
}
public class Catalogo {
    public int formato;
    public string repositorio, gerado_em;
    public Dictionary<string, EntradaCatalogo[]> jogos;
}

public static class Catalogos {
    // Endereço do catálogo. A variável TRADUCOES_PTBR_CATALOGO troca o endereço (testes com servidor local);
    // a assinatura continua obrigatória.
    const string UrlPadrao = "https://raw.githubusercontent.com/Fallcon947/traducoes-jogos-pt-br-ia/main/catalogo.json";
    // <chave-publica>
    public const string ChavePublica = "<RSAKeyValue><Modulus>tzSojLiyXAC3uJtoxNnBxlCVGGwgFS/oECoPS1NpsMVAuTysprIsTlxIf+K+pi5oSErVuIPmvgm9qpwXrqQdaPMepHK9cK7T5yn1BbZ6HRJsCtr29cNDjraVn2t9KEoV3q0U7ul2W3RT3sluPfMztOhOZeBYtRiopAuIyXrPO6AtwZ5HKAAW6Atis5w3q4STo8bdFSC8GqPGc3KgH+BUeRAyoGpTmqImqC0fX2ZR5E4t6Evk+hsFmzU/whkM1DBJRPI4gIbgFTNZAbgIWIBvmHvdCYAI5bI9F8hF14bEIYH8eZkIRCxz5dHUT4EQYOIZ725MbPaTs5ASWyjOTzR1CVv0v02B0fbCqcqCWiMzbCcBsiZBnxrLKLA6AT5UCHFkEpLBVogXKSdN/NO/97V8KIOmpCLLt4I8tbfHAJprNsvTYVIAujeCXLpEKGzf9bGPwjINavAZymx9HAhrAXNzwnwLRmzv0nB5oQbPSZ11S1CiRCzAehAQu3yXjlanZvsP</Modulus><Exponent>AQAB</Exponent></RSAKeyValue>";
    // </chave-publica>
    static Catalogo atual;
    static bool lido;
    static readonly object trava = new object();

    public static string Url { get { string v = Environment.GetEnvironmentVariable("TRADUCOES_PTBR_CATALOGO"); return string.IsNullOrEmpty(v) ? UrlPadrao : v; } }
    public static string Cache { get { return Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData), "TraducoesPTBR"); } }

    public static bool AssinaturaValida(byte[] dados, string assinaturaBase64) {
        if (string.IsNullOrEmpty(ChavePublica) || string.IsNullOrEmpty(assinaturaBase64)) return false;
        try {
            using (var rsa = new RSACryptoServiceProvider(new CspParameters(24)))   // PROV_RSA_AES: aceita SHA-256
            using (var sha = SHA256.Create()) {
                rsa.PersistKeyInCsp = false;
                rsa.FromXmlString(ChavePublica);
                return rsa.VerifyHash(sha.ComputeHash(dados), CryptoConfig.MapNameToOID("SHA256"), Convert.FromBase64String(assinaturaBase64.Trim()));
            }
        } catch { return false; }
    }

    static Catalogo Interpretar(byte[] dados, string assinatura) {
        if (!AssinaturaValida(dados, assinatura)) return null;
        var c = new JavaScriptSerializer { MaxJsonLength = 8 * 1024 * 1024 }.Deserialize<Catalogo>(Encoding.UTF8.GetString(dados));
        return c != null && c.jogos != null ? c : null;
    }

    // Último catálogo válido guardado em %LocalAppData%\TraducoesPTBR (conferido de novo a cada leitura).
    public static Catalogo Atual {
        get {
            lock (trava) {
                if (!lido) {
                    lido = true;
                    try {
                        string c = Path.Combine(Cache, "catalogo.json"), s = Path.Combine(Cache, "catalogo.sig");
                        if (File.Exists(c) && File.Exists(s)) atual = Interpretar(File.ReadAllBytes(c), File.ReadAllText(s));
                    } catch { atual = null; }
                }
                return atual;
            }
        }
    }

    // Baixa o catálogo e a assinatura. Devolve null se deu certo, ou o motivo da falha (o cache continua valendo).
    public static string Atualizar() {
        try {
            ServicePointManager.SecurityProtocol |= SecurityProtocolType.Tls12;
            byte[] dados; string assinatura;
            using (var w = new ConsultaGitHub()) {
                w.Headers[HttpRequestHeader.UserAgent] = "TraducoesPTBR/" + Atualizacoes.VersaoAtual;
                w.Headers[HttpRequestHeader.CacheControl] = "no-cache";
                dados = w.DownloadData(Url);
                w.Headers[HttpRequestHeader.UserAgent] = "TraducoesPTBR/" + Atualizacoes.VersaoAtual;
                assinatura = Encoding.ASCII.GetString(w.DownloadData(Url.Substring(0, Url.Length - ".json".Length) + ".sig"));
            }
            var c = Interpretar(dados, assinatura);
            if (c == null) return "Catálogo recebido com assinatura inválida; ignorado.";
            Directory.CreateDirectory(Cache);
            File.WriteAllBytes(Path.Combine(Cache, "catalogo.json"), dados);
            File.WriteAllText(Path.Combine(Cache, "catalogo.sig"), assinatura);
            lock (trava) { atual = c; lido = true; }
            return null;
        } catch (Exception e) { return "Não foi possível consultar o catálogo de pacotes: " + e.Message; }
    }

    public static EntradaCatalogo[] Entradas(Jogo j) {
        var c = Atual; EntradaCatalogo[] l;
        return c != null && c.jogos.TryGetValue(j.Id, out l) && l != null ? l : new EntradaCatalogo[0];
    }
}

// Pacote de tradução de um jogo: a pasta com manifest.json e payload/ (local ou baixada) ou uma entrada do
// catálogo ainda não baixada (Pasta == null).
public class Pacote {
    public string Pasta, ManifestSha256, Traducao, JogoVersao, AtualizadoEm, Conteudo;
    public bool Local;                    // pasta ao lado do exe (ZIP completo ou repositório)
    public EntradaCatalogo Entrada;       // de onde veio, se veio do catálogo
    public Dictionary<string, string> Indices;
    public bool Baixado { get { return Pasta != null; } }
}

public static class Pacotes {
    static string HashArquivo(string p) { try { return File.Exists(p) ? Installer.Hash(p) : null; } catch { return null; } }
    static int[] Numeros(string v) { return Regex.Matches(v ?? "", @"\d+").Cast<Match>().Select(m => int.Parse(m.Value)).ToArray(); }
    public static int Comparar(string a, string b) {
        int[] x = Numeros(a), y = Numeros(b);
        for (int i = 0; i < Math.Max(x.Length, y.Length); i++) {
            int p = i < x.Length ? x[i] : 0, q = i < y.Length ? y[i] : 0;
            if (p != q) return p.CompareTo(q);
        }
        return 0;
    }
    static Dictionary<string, string> IndicesDoManifest(string pasta) {
        try {
            var m = new JavaScriptSerializer { MaxJsonLength = 32 * 1024 * 1024 }.Deserialize<Manifest>(File.ReadAllText(Path.Combine(pasta, "manifest.json"), Encoding.UTF8));
            return (m.indexes ?? new IndexEntry[0]).ToDictionary(i => i.path, i => i.sha256);
        } catch { return null; }
    }
    public static string PastaBaixada(Jogo j, EntradaCatalogo e) { return Path.Combine(Catalogos.Cache, "pacotes", j.Id, e.traducao); }

    // Todos os pacotes confiáveis que o launcher conhece para o jogo.
    public static List<Pacote> Candidatos(Jogo j) {
        var lista = new List<Pacote>();
        var entradas = Catalogos.Entradas(j);
        // 1) pasta ao lado do exe: vale se o manifest for o fixado no código ou um dos publicados no catálogo
        string local = HashArquivo(Path.Combine(j.Base, "manifest.json"));
        if (local != null && (local == j.ManifestSha256 || entradas.Any(e => e.manifest_sha256 == local))) {
            var info = j.Info;
            lista.Add(new Pacote { Pasta = j.Base, ManifestSha256 = local, Local = true, Traducao = info.traducao, JogoVersao = info.jogo,
                                   AtualizadoEm = info.atualizado_em, Conteudo = info.conteudo, Indices = IndicesDoManifest(j.Base),
                                   Entrada = entradas.FirstOrDefault(e => e.manifest_sha256 == local) });
        }
        // 2) entradas do catálogo, já baixadas ou não
        foreach (var e in entradas) {
            if (lista.Any(p => p.ManifestSha256 == e.manifest_sha256)) continue;
            string pasta = PastaBaixada(j, e);
            bool baixado = HashArquivo(Path.Combine(pasta, "manifest.json")) == e.manifest_sha256;
            lista.Add(new Pacote { Pasta = baixado ? pasta : null, ManifestSha256 = e.manifest_sha256, Traducao = e.traducao,
                                   JogoVersao = e.jogo, AtualizadoEm = e.atualizado_em ?? (baixado ? InfoTraducao.Ler(pasta).atualizado_em : null),
                                   Conteudo = e.conteudo, Entrada = e, Indices = e.indices });
        }
        return lista;
    }

    // O pacote certo para a versão instalada: o que foi feito para ela (o mais novo); senão, o mais novo de todos.
    // Em empate, prefere o que já está no disco.
    public static Pacote Escolher(Jogo j, string versaoInstalada) {
        var c = Candidatos(j);
        if (c.Count == 0) return null;
        var feitos = string.IsNullOrEmpty(versaoInstalada) ? new List<Pacote>()
            : c.Where(p => String.Equals(p.JogoVersao, versaoInstalada, StringComparison.OrdinalIgnoreCase)).ToList();
        var base_ = feitos.Count > 0 ? feitos : c;
        return base_.OrderByDescending(p => p, Comparer<Pacote>.Create((a, b) => {
            int v = Comparar(a.Traducao, b.Traducao);
            return v != 0 ? v : (a.Baixado ? 1 : 0).CompareTo(b.Baixado ? 1 : 0);
        })).First();
    }

    // Garante o pacote no disco para a pasta do jogo, baixando se preciso. progresso(texto, porcentagem ou -1).
    public static Pacote Garantir(Jogo j, string pastaJogo, Action<string, int> progresso) {
        string versao = j.VersaoInstalada == null ? null : j.VersaoInstalada(pastaJogo);
        var p = Escolher(j, versao);
        if (p == null) throw new Exception("Não há pacote da tradução de " + j.Nome + " neste launcher nem no catálogo. Confira a conexão e tente de novo.");
        if (!p.Baixado) Baixar(j, p, progresso);
        return p;
    }

    static void Avisar(Action<string, int> progresso, string texto, int pct) { if (progresso != null) progresso(texto, pct); }

    public static void Baixar(Jogo j, Pacote p, Action<string, int> progresso) {
        var e = p.Entrada;
        if (e == null || string.IsNullOrEmpty(e.url)) throw new Exception("Pacote sem endereço de download.");
        string downloads = Path.Combine(Catalogos.Cache, "downloads");
        Directory.CreateDirectory(downloads);
        string zip = Path.Combine(downloads, j.Id + "-" + e.traducao + ".zip.part");
        ServicePointManager.SecurityProtocol |= SecurityProtocolType.Tls12;
        // download com SHA-256 calculado durante a gravação
        var pedido = (HttpWebRequest)WebRequest.Create(e.url);
        pedido.UserAgent = "TraducoesPTBR/" + Atualizacoes.VersaoAtual; pedido.Timeout = 30000; pedido.ReadWriteTimeout = 60000;
        pedido.AllowAutoRedirect = true;
        long total = e.tamanho, lidos = 0; string hash;
        using (var resposta = (HttpWebResponse)pedido.GetResponse())
        using (var origem = resposta.GetResponseStream())
        using (var destino = new FileStream(zip, FileMode.Create, FileAccess.Write, FileShare.None))
        using (var sha = SHA256.Create()) {
            if (total <= 0) total = resposta.ContentLength;
            var buf = new byte[1 << 20]; int n, ultimo = -1;
            while ((n = origem.Read(buf, 0, buf.Length)) > 0) {
                destino.Write(buf, 0, n); sha.TransformBlock(buf, 0, n, null, 0); lidos += n;
                if (e.tamanho > 0 && lidos > e.tamanho) throw new Exception("O download passou do tamanho esperado; cancelado.");
                int pct = total > 0 ? (int)(lidos * 100 / total) : -1;
                if (pct != ultimo) {
                    ultimo = pct;
                    Avisar(progresso, "Baixando o pacote de " + j.Nome + ": " + (lidos >> 20) + " de " + (total > 0 ? (total >> 20).ToString() : "?") + " MB", pct);
                }
            }
            sha.TransformFinalBlock(new byte[0], 0, 0);
            hash = BitConverter.ToString(sha.Hash).Replace("-", "").ToLowerInvariant();
        }
        if ((e.tamanho > 0 && lidos != e.tamanho) || hash != e.sha256) { TryDelete(zip); throw new Exception("O arquivo baixado não confere com o catálogo (download incompleto ou alterado). Tente de novo."); }

        // extração numa pasta temporária, só dentro dela, e troca atômica pela pasta final
        string final = PastaBaixada(j, e), temp = final + ".tmp";
        if (Directory.Exists(temp)) Directory.Delete(temp, true);
        Directory.CreateDirectory(temp);
        string raiz = Path.GetFullPath(temp).TrimEnd(Path.DirectorySeparatorChar) + Path.DirectorySeparatorChar;
        using (var arquivo = new FileStream(zip, FileMode.Open, FileAccess.Read))
        using (var z = new System.IO.Compression.ZipArchive(arquivo, System.IO.Compression.ZipArchiveMode.Read)) {
            int i = 0, quantos = z.Entries.Count;
            foreach (var entrada in z.Entries) {
                i++;
                string nome = entrada.FullName.Replace('\\', '/');
                string prefixo = j.Pasta + "/";
                if (!nome.StartsWith(prefixo, StringComparison.OrdinalIgnoreCase)) throw new Exception("ZIP fora do formato esperado: " + nome);
                nome = nome.Substring(prefixo.Length);
                if (nome.Length == 0 || nome.EndsWith("/")) continue;
                string alvo = Path.GetFullPath(Path.Combine(raiz, nome.Replace('/', Path.DirectorySeparatorChar)));
                if (Path.IsPathRooted(nome) || !alvo.StartsWith(raiz, StringComparison.OrdinalIgnoreCase)) throw new Exception("Caminho inválido no ZIP: " + entrada.FullName);
                Directory.CreateDirectory(Path.GetDirectoryName(alvo));
                using (var de = entrada.Open()) using (var para = new FileStream(alvo, FileMode.Create, FileAccess.Write)) de.CopyTo(para);
                if (i % 200 == 0 || i == quantos) Avisar(progresso, "Extraindo o pacote: " + i + " de " + quantos + " arquivos", i * 100 / quantos);
            }
        }
        if (HashArquivo(Path.Combine(temp, "manifest.json")) != e.manifest_sha256) { Directory.Delete(temp, true); TryDelete(zip); throw new Exception("O manifest do pacote baixado não confere com o catálogo."); }
        // guarda só esta versão do pacote deste jogo
        string pastaJogo = Path.GetDirectoryName(final);
        foreach (var d in Directory.GetDirectories(pastaJogo)) if (!String.Equals(d, temp, StringComparison.OrdinalIgnoreCase)) Directory.Delete(d, true);
        Directory.Move(temp, final);
        TryDelete(zip);
        p.Pasta = final;
        Avisar(progresso, "Pacote baixado e conferido.", 100);
    }

    static void TryDelete(string p) { try { if (File.Exists(p)) File.Delete(p); } catch { } }
}

public static class Installer {
    public static readonly string Base = AppDomain.CurrentDomain.BaseDirectory;
    // Jogo da operação atual. A interface e a linha de comando definem antes de chamar Verify/Apply/Restore.
    public static Jogo Atual = Jogos.PGR;
    static string BackupName { get { return Atual.BackupName; } }
    // Pacote da operação (Pacotes.Garantir/Escolher). null: a pasta ao lado do exe, com o hash fixo em Jogo.ManifestSha256.
    public static Pacote PacoteAtual;
    static string Pacote { get { return PacoteAtual != null ? PacoteAtual.Pasta : Atual.Base; } }
    public static void Preparar(Jogo j, Pacote p) { Atual = j; PacoteAtual = p; }
    static JavaScriptSerializer Json = new JavaScriptSerializer { MaxJsonLength = 32 * 1024 * 1024 };
    static Manifest Load() {
        string path = Path.Combine(Pacote, "manifest.json");
        if (!File.Exists(path)) throw new Exception("Pacote de " + Atual.Nome + " ausente: falta " + path + ".");
        byte[] bytes = File.ReadAllBytes(path);
        using (var hash = SHA256.Create()) {
            string actual = BitConverter.ToString(hash.ComputeHash(bytes)).Replace("-", "").ToLowerInvariant();
            string esperado = PacoteAtual != null ? PacoteAtual.ManifestSha256 : Atual.ManifestSha256;
            if (actual != esperado) throw new Exception("Manifesto alterado. Baixe o pacote de novo (ou extraia novamente o ZIP completo).");
        }
        return Json.Deserialize<Manifest>(Encoding.UTF8.GetString(bytes));
    }
    public static string Hash(string path) { using (var sha = SHA256.Create()) using (var s = File.OpenRead(path)) return BitConverter.ToString(sha.ComputeHash(s)).Replace("-", "").ToLowerInvariant(); }
    static string Root(string path) { string r = Path.GetFullPath(path).TrimEnd(Path.DirectorySeparatorChar); if (!File.Exists(Path.Combine(r, Atual.Exe))) throw new Exception("Selecione a pasta que contém " + Atual.Exe + "."); return r; }
    static string Safe(string root, string relative) {
        string r = Path.GetFullPath(root).TrimEnd(Path.DirectorySeparatorChar) + Path.DirectorySeparatorChar;
        string p = Path.GetFullPath(Path.Combine(r, relative.Replace('/', Path.DirectorySeparatorChar)));
        if (Path.IsPathRooted(relative) || !p.StartsWith(r, StringComparison.OrdinalIgnoreCase)) throw new Exception("Caminho inválido no pacote.");
        string current = Path.GetDirectoryName(p);
        while (current != null && current.StartsWith(r, StringComparison.OrdinalIgnoreCase)) {
            if (Directory.Exists(current) && (File.GetAttributes(current) & FileAttributes.ReparsePoint) != 0) throw new Exception("A pasta contém um redirecionamento de caminho: " + current);
            current = Path.GetDirectoryName(current);
        }
        if (File.Exists(p) && (File.GetAttributes(p) & FileAttributes.ReparsePoint) != 0) throw new Exception("Arquivo redirecionado: " + relative);
        return p;
    }
    // ---- trechos (ranges)
    static string HashBytes(byte[] b) { using (var sha = SHA256.Create()) return BitConverter.ToString(sha.ComputeHash(b)).Replace("-", "").ToLowerInvariant(); }
    static string SavedPath(string backupRoot, string rel) { return Safe(Path.Combine(backupRoot, "original"), rel); }
    static string SavedRange(string backupRoot, string rel, Patch r) { return Safe(Path.Combine(backupRoot, "original"), rel + ".range-" + r.offset); }
    static byte[] ReadRange(string path, long offset, long size) {
        var buf = new byte[size];
        using (var s = new FileStream(path, FileMode.Open, FileAccess.Read, FileShare.Read)) {
            if (offset + size > s.Length) throw new Exception("Trecho fora do arquivo: " + path);
            s.Seek(offset, SeekOrigin.Begin); int lidos = 0;
            while (lidos < size) { int n = s.Read(buf, lidos, (int)size - lidos); if (n <= 0) throw new Exception("Leitura incompleta: " + path); lidos += n; }
        }
        return buf;
    }
    static void WriteRange(string path, long offset, byte[] data) {
        using (var s = new FileStream(path, FileMode.Open, FileAccess.Write, FileShare.None)) {
            if (offset + data.Length > s.Length) throw new Exception("Trecho fora do arquivo: " + path);
            s.Seek(offset, SeekOrigin.Begin); s.Write(data, 0, data.Length); s.Flush(true);
        }
    }
    static bool SameRanges(List<Patch> a, Patch[] b) {
        return a != null && b != null && a.Count == b.Length && a.Zip(b, (x, y) => x.offset == y.offset && x.size == y.size && x.original_sha256 == y.original_sha256).All(v => v);
    }
    // Backup íntegro: arquivo inteiro com o hash registrado ou, por trechos, cada trecho com o hash original.
    static bool BackupOk(string backupRoot, BackupEntry b) {
        if (!b.existed) return true;
        if (b.ranges == null) { string saved = SavedPath(backupRoot, b.path); return File.Exists(saved) && Hash(saved) == b.sha256; }
        foreach (var r in b.ranges) {
            string saved = SavedRange(backupRoot, b.path, r);
            if (!File.Exists(saved) || new FileInfo(saved).Length != r.size || Hash(saved) != r.original_sha256) return false;
        }
        return true;
    }
    static void RestoreOne(string backupRoot, string root, BackupEntry b) {
        string dst = Safe(root, b.path);
        if (!b.existed) { if (File.Exists(dst)) File.Delete(dst); return; }
        if (b.ranges == null) { Directory.CreateDirectory(Path.GetDirectoryName(dst)); File.Copy(SavedPath(backupRoot, b.path), dst, true); }
        else {
            if (!File.Exists(dst)) throw new Exception("Arquivo ausente; repare o jogo pelo launcher dele: " + b.path);
            foreach (var r in b.ranges) WriteRange(dst, r.offset, File.ReadAllBytes(SavedRange(backupRoot, b.path, r)));
        }
        if (Hash(dst) != b.sha256) throw new Exception("Falha ao restaurar: " + b.path);
    }
    static void Closed() { if (Process.GetProcessesByName(Atual.Processo).Length > 0) throw new Exception("Feche o " + Atual.Nome + " antes de aplicar ou restaurar a tradução."); }
    // Os índices de recursos do jogo ainda são os da base do pacote? (Leitura só; usada na tela inicial.)
    public static bool IndicesConferem(string root, Dictionary<string, string> indices) {
        if (indices == null) return true;
        try {
            foreach (var i in indices) {
                string p = Path.Combine(root, i.Key.Replace('/', Path.DirectorySeparatorChar));
                if (!File.Exists(p) || Hash(p) != i.Value) return false;
            }
            return true;
        } catch { return false; }
    }
    public static bool Instalado(string path) { return File.Exists(Path.Combine(path, BackupName, "journal.json")); }
    static string JournalPath(string root) { return Path.Combine(root, BackupName, "journal.json"); }
    static Journal ReadJournal(string root) { return Json.Deserialize<Journal>(File.ReadAllText(JournalPath(root), Encoding.UTF8)); }
    static void SaveJournal(string root, Journal j) {
        string target = JournalPath(root), temp = target + ".tmp";
        Directory.CreateDirectory(Path.GetDirectoryName(target));
        File.WriteAllText(temp, Json.Serialize(j), new UTF8Encoding(false));
        if (File.Exists(target)) File.Replace(temp, target, null); else File.Move(temp, target);
    }
    static void CheckJournalRoot(string root, Journal j) { if (!String.Equals(root, j.root, StringComparison.OrdinalIgnoreCase)) throw new Exception("Este backup pertence a outra instalação."); }
    static void CheckReference(string root, Entry f, Manifest m, Dictionary<string, BackupEntry> registered) {
        // Cada substituição depende de sua fonte atual, inclusive quando já instalada.
        string source = Safe(root, f.source);
        string saved = Safe(Path.Combine(root, BackupName, "original"), f.source);
        BackupEntry b;
        if (File.Exists(source)) {
            string actual = Hash(source);
            if (actual == f.baseline_sha256) return;
            // Uma fonte traduzida conhecida exige o original exato registrado no backup.
            Entry own = m.files.FirstOrDefault(x => String.Equals(x.path, f.source, StringComparison.OrdinalIgnoreCase) && x.baseline_sha256 == f.baseline_sha256);
            bool known = own != null && (actual == own.patched_sha256 || (m.previous_files != null && m.previous_files.Any(x => String.Equals(x.path, f.source, StringComparison.OrdinalIgnoreCase) && x.patched_sha256 == actual)));
            if (known && registered.TryGetValue(f.source, out b) && b.existed && b.sha256 == f.baseline_sha256 && File.Exists(saved) && Hash(saved) == f.baseline_sha256) return;
            throw new Exception("O recurso de referência mudou após a base validada: " + f.source + ". Um backup antigo não valida o recurso atual. Nenhum arquivo foi aplicado.");
        }
        if (Directory.Exists(source)) throw new Exception("Caminho do recurso de referência bloqueado: " + f.source);
        // Uma fonte ausente exige registro comprovado, não apenas um arquivo de backup.
        if (registered.TryGetValue(f.source, out b) && b.existed && b.sha256 == f.baseline_sha256 && File.Exists(saved) && Hash(saved) == f.baseline_sha256) return;
        throw new Exception("Recurso de referência ausente ou backup sem comprovação: " + f.source);
    }
    public static string Verify(string path) {
        string root = Root(path); Manifest m = Load();
        // O cabeçalho ou tamanho UnityFS não comprova a validade de um catálogo desconhecido.
        // Exige hashes confiáveis exatos enquanto não houver leitura completa do catálogo.
        foreach (var i in m.indexes) {
            string p = Safe(root, i.path);
            if (!File.Exists(p)) throw new Exception("Índice de recursos ausente: " + i.path + ". Conclua ou repare o download do jogo antes de continuar.");
            if (Hash(p) != i.sha256) throw new Exception("Índice de recursos diferente da base validada: " + i.path + ". Pode ser uma atualização ou corrupção. Esta atualização ainda não foi validada para o pacote. Nenhum arquivo foi aplicado; use uma versão da tradução compatível com o jogo atualizado.");
        }
        Journal journal = File.Exists(JournalPath(root)) ? ReadJournal(root) : null;
        if (journal != null) { CheckJournalRoot(root, journal); if (!journal.complete) throw new Exception("Há uma operação interrompida. Use Restaurar tudo antes de continuar."); }
        bool updateNeeded = false;
        var registered = journal == null ? new Dictionary<string, BackupEntry>() : journal.files.ToDictionary(x => x.path, StringComparer.OrdinalIgnoreCase);
        foreach (var f in m.files) {
            if (f.ranges != null) {
                foreach (var r in f.ranges) {
                    string pr = Safe(Path.Combine(Pacote, "payload"), r.blob);
                    if (r.offset < 0 || r.offset + r.size > f.size || !File.Exists(pr) || new FileInfo(pr).Length != r.size || Hash(pr) != r.patched_sha256) throw new Exception("Pacote incompleto ou alterado: " + f.path + ". Extraia o ZIP completo novamente.");
                }
            } else {
                string payload = Safe(Path.Combine(Pacote, "payload"), f.blob ?? f.path);
                if (!File.Exists(payload) || new FileInfo(payload).Length != f.size || Hash(payload) != f.patched_sha256) throw new Exception("Pacote incompleto ou alterado: " + f.path + ". Extraia o ZIP completo novamente.");
            }
            if (!String.Equals(f.path, f.source, StringComparison.OrdinalIgnoreCase)) CheckReference(root, f, m, registered);
            string dst = Safe(root, f.path); BackupEntry b;
            if (f.ranges != null && !File.Exists(dst)) throw new Exception("Arquivo do jogo ausente: " + f.path + ". Conclua ou repare o download do jogo.");
            if (registered.TryGetValue(f.path, out b)) {
                if (f.ranges != null || b.ranges != null) {
                    // Trechos: só reaplica sobre o mesmo original e os mesmos trechos; senão, restaurar antes.
                    if (f.ranges == null || !SameRanges(b.ranges, f.ranges) || b.sha256 != f.baseline_sha256) {
                        // O jogo atualizou e trocou o arquivo pelo original novo que este pacote espera: o backup será refeito.
                        if (f.ranges != null && b.existed && Hash(dst) == f.baseline_sha256) { updateNeeded = true; continue; }
                        throw new Exception("Esta versão do pacote grava outros trechos. Use Restaurar tudo antes de aplicar: " + f.path);
                    }
                    if (!BackupOk(Path.Combine(root, BackupName), b)) throw new Exception("Backup ausente ou corrompido: " + f.path);
                    string cur = Hash(dst);
                    if (cur != f.patched_sha256 && cur != f.baseline_sha256) throw new Exception("Arquivo instalado foi alterado. Restaure o original antes de reaplicar: " + f.path);
                    if (cur != f.patched_sha256) updateNeeded = true;
                    continue;
                }
                if (!File.Exists(dst)) {
                    if (Directory.Exists(dst)) throw new Exception("Caminho bloqueado por uma pasta: " + f.path);
                    if (b.existed) {
                        string saved = Safe(Path.Combine(root, BackupName, "original"), f.path);
                        if (b.sha256 != f.baseline_sha256 || !File.Exists(saved) || Hash(saved) != b.sha256)
                            throw new Exception("Original ausente e backup incompatível ou corrompido: " + f.path);
                    }
                    CheckReference(root, f, m, registered);
                    updateNeeded=true; continue;
                }
                string current = Hash(dst);
                bool previous = m.previous_files != null && m.previous_files.Any(x => String.Equals(x.path,f.path,StringComparison.OrdinalIgnoreCase) && x.patched_sha256 == current);
                if (current != f.patched_sha256 && !previous && current != f.baseline_sha256) throw new Exception("Arquivo instalado foi alterado. Restaure o original antes de reaplicar: " + f.path);
                if (current != f.patched_sha256) updateNeeded = true;
                // O jogo atualizou o arquivo depois da instalação: o atual é o original novo e o backup será renovado.
                if (b.existed && b.sha256 != f.baseline_sha256 && current != f.baseline_sha256) throw new Exception("O backup não corresponde à base desta versão: " + f.path);
                if (b.existed && (!File.Exists(Safe(Path.Combine(root, BackupName, "original"), f.path)) || Hash(Safe(Path.Combine(root, BackupName, "original"), f.path)) != b.sha256)) throw new Exception("Backup ausente ou corrompido: " + f.path);
                continue;
            }
            if (journal != null) updateNeeded = true;
            if (File.Exists(dst)) {
                if (Hash(dst) != f.baseline_sha256) throw new Exception("Original incompatível ou já modificado: " + f.path);
            } else {
                CheckReference(root, f, m, registered);
            }
        }
        return journal != null ? (updateNeeded ? "Instalação compatível. Os recursos serão atualizados ou repostos, preservando o backup original." : "PT-BR já instalado. Arquivos e backup conferidos.") : "Compatível: índices, originais e pacote conferidos. Pronto para aplicar.";
    }
    public static string Apply(string path) {
        Closed(); string root = Root(path); string status = Verify(root);
        Manifest m = Load();
        bool upgrading = File.Exists(JournalPath(root));
        if (upgrading && m.files.All(f => File.Exists(Safe(root,f.path)) && Hash(Safe(root,f.path)) == f.patched_sha256)) return status;
        string backupRoot = Path.Combine(root, BackupName);
        if (!upgrading && Directory.Exists(backupRoot) && Directory.EnumerateFileSystemEntries(backupRoot).Any()) throw new Exception("A pasta de backup já contém arquivos sem registro. Preserve-a antes de continuar.");
        var j = upgrading ? ReadJournal(root) : new Journal { root = root };
        var registered = j.files.ToDictionary(x => x.path,StringComparer.OrdinalIgnoreCase);
        // Conclui e confere todos os backups antes de substituir arquivos do jogo.
        foreach (var f in m.files) {
            BackupEntry previousBackup;
            if (registered.TryGetValue(f.path,out previousBackup)) {
                if (f.ranges != null) {
                    if (previousBackup.sha256 != f.baseline_sha256 || !SameRanges(previousBackup.ranges, f.ranges)) {
                        // O jogo trocou o arquivo pelo original novo (Verify conferiu o hash): refaz o backup dos trechos a partir dele.
                        string arq = Safe(root, f.path);
                        if (Hash(arq) != f.baseline_sha256) throw new Exception("Original incompatível ou já modificado: " + f.path);
                        var novos = new List<Patch>(); var dados = new List<byte[]>();
                        foreach (var r in f.ranges) {
                            byte[] orig = ReadRange(arq, r.offset, r.size);
                            if (HashBytes(orig) != r.original_sha256) throw new Exception("Trecho original diferente do esperado: " + f.path);
                            novos.Add(new Patch { offset=r.offset, size=r.size, original_sha256=r.original_sha256, patched_sha256=r.patched_sha256 }); dados.Add(orig);
                        }
                        if (previousBackup.ranges != null)
                            foreach (var r in previousBackup.ranges) { string velho = SavedRange(backupRoot, f.path, r); if (File.Exists(velho)) File.Delete(velho); }
                        for (int i = 0; i < novos.Count; i++) {
                            string saved = SavedRange(backupRoot, f.path, novos[i]); Directory.CreateDirectory(Path.GetDirectoryName(saved));
                            File.WriteAllBytes(saved, dados[i]);
                            if (Hash(saved) != novos[i].original_sha256) throw new Exception("Falha na verificação do backup.");
                        }
                        previousBackup.sha256 = f.baseline_sha256; previousBackup.ranges = novos; SaveJournal(root, j);
                    }
                    previousBackup.patched_sha256=f.patched_sha256; continue;
                }
                string cur = Safe(root, f.path);
                if (previousBackup.existed && previousBackup.sha256 != f.baseline_sha256 && File.Exists(cur) && Hash(cur) == f.baseline_sha256) {
                    // O jogo substituiu o arquivo traduzido por um original novo: ele passa a ser o backup.
                    string saved = Safe(Path.Combine(backupRoot, "original"), f.path);
                    Directory.CreateDirectory(Path.GetDirectoryName(saved)); File.Copy(cur, saved, true);
                    if (Hash(saved) != f.baseline_sha256) throw new Exception("Falha na verificação do backup.");
                    previousBackup.sha256 = f.baseline_sha256; SaveJournal(root, j);
                }
                previousBackup.patched_sha256=f.patched_sha256; continue;
            }
            string dst = Safe(root, f.path); bool exists = File.Exists(dst);
            var b = new BackupEntry { path=f.path, existed=exists, sha256=exists ? Hash(dst) : null, patched_sha256=f.patched_sha256 };
            if (f.ranges != null) {
                if (b.sha256 != f.baseline_sha256) throw new Exception("Original incompatível ou já modificado: " + f.path);
                b.ranges = new List<Patch>();
                foreach (var r in f.ranges) {
                    byte[] orig = ReadRange(dst, r.offset, r.size);
                    if (HashBytes(orig) != r.original_sha256) throw new Exception("Trecho original diferente do esperado: " + f.path);
                    string saved = SavedRange(backupRoot, f.path, r); Directory.CreateDirectory(Path.GetDirectoryName(saved));
                    if (File.Exists(saved)) throw new Exception("O backup já contém este trecho: " + saved);
                    File.WriteAllBytes(saved, orig);
                    if (Hash(saved) != r.original_sha256) throw new Exception("Falha na verificação do backup.");
                    b.ranges.Add(new Patch { offset=r.offset, size=r.size, original_sha256=r.original_sha256, patched_sha256=r.patched_sha256 });
                }
            } else if (exists) { string saved = Safe(Path.Combine(backupRoot, "original"), f.path); Directory.CreateDirectory(Path.GetDirectoryName(saved)); File.Copy(dst, saved, false); if (Hash(saved) != b.sha256) throw new Exception("Falha na verificação do backup."); }
            j.files.Add(b);
        }
        j.complete=false; SaveJournal(root, j);
        try {
            foreach (var f in m.files) {
                string dst=Safe(root,f.path); Directory.CreateDirectory(Path.GetDirectoryName(dst));
                if (f.ranges != null) { foreach (var r in f.ranges) WriteRange(dst, r.offset, File.ReadAllBytes(Safe(Path.Combine(Pacote,"payload"),r.blob))); }
                else File.Copy(Safe(Path.Combine(Pacote,"payload"),f.blob ?? f.path),dst,true);
                if (Hash(dst)!=f.patched_sha256) throw new Exception("Falha ao conferir arquivo aplicado: " + f.path);
            }
            j.complete=true; SaveJournal(root,j);
        } catch (Exception e) {
            try { RestoreFiles(root,j,false); } catch (Exception rollback) { throw new Exception(e.Message + "\r\nA restauração automática não terminou: " + rollback.Message + "\r\nO backup foi preservado. Use Restaurar tudo."); }
            throw new Exception("A aplicação falhou e os originais foram restaurados. " + e.Message);
        }
        return Textos.Aplicado(Atual);
    }
    // Arquivo que o jogo substituiu depois da instalação (não é mais o traduzido nem o original registrado):
    // a tradução já não está nele e o backup é de uma versão antiga do jogo. Fica como está, sem restaurar.
    static bool AtualizadoPeloJogo(string root, BackupEntry b) {
        string dst = Safe(root, b.path);
        if (!File.Exists(dst)) return false;
        string atual = Hash(dst);
        return atual != b.patched_sha256 && (!b.existed || atual != b.sha256);
    }
    static void RestoreFiles(string root, Journal j, bool protectChanges) {
        CheckJournalRoot(root,j);
        string backupRoot=Path.Combine(root,BackupName);
        var restaurar = new List<BackupEntry>();
        foreach (var b in j.files) {
            if (AtualizadoPeloJogo(root, b)) continue;
            if (!BackupOk(backupRoot,b)) throw new Exception("Backup ausente ou alterado: " + b.path);
            string dst=Safe(root,b.path);
            if (protectChanges && File.Exists(dst)) {
                string actual=Hash(dst);
                if (actual!=b.patched_sha256 && (!b.existed || actual!=b.sha256)) throw new Exception("O jogo atualizou ou o arquivo mudou após a instalação. O backup foi preservado; não vou sobrescrever: " + b.path);
            }
            restaurar.Add(b);
        }
        j.complete=false;SaveJournal(root,j);
        foreach (var b in restaurar) RestoreOne(backupRoot,root,b);
        string archive=Path.Combine(root,BackupName+"-restaurado-"+DateTime.Now.ToString("yyyyMMdd-HHmmss-fff"));
        Directory.Move(backupRoot,archive);
    }
    public static string ValidateRestore(string path) {
        Closed();string root=Root(path);if(!File.Exists(JournalPath(root)))throw new Exception("Nenhuma instalação registrada.");
        Journal j=ReadJournal(root);bool protectChanges=true;
        CheckJournalRoot(root,j);
        string backupRoot=Path.Combine(root,BackupName);
        foreach (var b in j.files) {
            if (AtualizadoPeloJogo(root, b)) continue;
            if (!BackupOk(backupRoot,b)) throw new Exception("Backup ausente ou alterado: " + b.path);
            string dst=Safe(root,b.path);
            if (protectChanges && File.Exists(dst)) {
                string actual=Hash(dst);
                if (actual!=b.patched_sha256 && (!b.existed || actual!=b.sha256)) throw new Exception("O jogo atualizou ou o arquivo mudou após a instalação. O backup foi preservado; não vou sobrescrever: " + b.path);
            }
        }
        return "Restauração dos textos conferida.";
    }
    public static string Restore(string path) {
        Closed();string root=Root(path);
        if (!File.Exists(JournalPath(root))) throw new Exception("Nenhuma instalação deste pacote foi encontrada nesta pasta.");
        Journal j=ReadJournal(root);RestoreFiles(root,j,true);
        return "Originais restaurados e arquivos extras removidos. O backup foi preservado em uma pasta com o sufixo restaurado.";
    }
}


public class ResultadoAtualizacao {
    public bool Disponivel;
    public string Versao, Mensagem, Endereco;
}
public class LancamentoGitHub { public string tag_name; public bool draft, prerelease; }
public class ConsultaGitHub : WebClient {
    protected override WebRequest GetWebRequest(Uri endereco) {
        WebRequest pedido = base.GetWebRequest(endereco); pedido.Timeout=12000;
        var http=pedido as HttpWebRequest; if(http!=null)http.ReadWriteTimeout=12000;
        return pedido;
    }
}
public static class Atualizacoes {
    public const string VersaoAtual = "1.3";
    public const string Repositorio = "https://github.com/Fallcon947/traducoes-jogos-pt-br-ia";
    const string Api = "https://api.github.com/repos/Fallcon947/traducoes-jogos-pt-br-ia/releases?per_page=30";
    static readonly Regex Tag = new Regex(@"^v?(?<base>\d+\.\d+(?:\.\d+)?)(?:-beta(?:\.(?<beta>\d+))?)?$");

    static bool TryVersion(string tag, out Version number, out int beta) {
        number = null;
        beta = -1;
        var match = Tag.Match(tag ?? "");
        if (!match.Success || !Version.TryParse(match.Groups["base"].Value, out number)) return false;
        number = new Version(number.Major, number.Minor, Math.Max(number.Build, 0));   // "1.0" == "1.0.0"
        if (!tag.Contains("-beta")) return true;
        var index = match.Groups["beta"];
        beta = 0;
        return !index.Success || int.TryParse(index.Value, out beta);
    }

    static int Compare(Version left, int leftBeta, Version right, int rightBeta) {
        int comparison = left.CompareTo(right);
        if (comparison != 0) return comparison;
        if (leftBeta < 0) return rightBeta < 0 ? 0 : 1;
        return rightBeta < 0 ? -1 : leftBeta.CompareTo(rightBeta);
    }

    public static ResultadoAtualizacao Interpretar(string conteudo) {
        var json = new JavaScriptSerializer { MaxJsonLength = 8 * 1024 * 1024 };
        var releases = json.Deserialize<LancamentoGitHub[]>(conteudo) ?? new LancamentoGitHub[0];
        Version best;
        int bestBeta;
        TryVersion(VersaoAtual, out best, out bestBeta);
        string bestTag = null;
        foreach (var release in releases) {
            Version number;
            int beta;
            if (release == null || release.draft || !TryVersion(release.tag_name, out number, out beta)) continue;
            if (release.prerelease && beta < 0) continue;
            if (Compare(number, beta, best, bestBeta) <= 0) continue;
            best = number;
            bestBeta = beta;
            bestTag = release.tag_name;
        }
        if (bestTag == null) return new ResultadoAtualizacao { Mensagem = "Nenhuma versão mais recente encontrada." };
        return new ResultadoAtualizacao {
            Disponivel = true, Versao = bestTag.TrimStart('v'),
            Endereco = Repositorio + "/releases/tag/" + Uri.EscapeDataString(bestTag),
            Mensagem = "Nova versão disponível (" + bestTag + "). Clique em Ver lançamento para abrir o GitHub."
        };
    }

    public static ResultadoAtualizacao Consultar() {
        ServicePointManager.SecurityProtocol |= SecurityProtocolType.Tls12;
        try {
            using (var client = new ConsultaGitHub()) {
                client.Headers[HttpRequestHeader.UserAgent] = "TraducoesPTBR/" + VersaoAtual;
                client.Headers[HttpRequestHeader.Accept] = "application/vnd.github+json";
                client.Headers["X-GitHub-Api-Version"] = "2022-11-28";
                client.Encoding = Encoding.UTF8;
                return Interpretar(client.DownloadString(Api));
            }
        } catch (WebException error) {
            throw new Exception("Não foi possível consultar o GitHub. Confira a conexão e tente novamente.", error);
        }
    }
}


// Localização da pasta de cada jogo. Só lê registro e disco.
public static class Deteccao {
    static Microsoft.Win32.RegistryHive HKCU = Microsoft.Win32.RegistryHive.CurrentUser, HKLM = Microsoft.Win32.RegistryHive.LocalMachine;
    static Microsoft.Win32.RegistryView V32 = Microsoft.Win32.RegistryView.Registry32, V64 = Microsoft.Win32.RegistryView.Registry64;

    // Primeira pasta candidata que contém o executável e a pasta de dados do jogo; "" se não achar.
    public static string Pasta(Jogo jogo) {
        try { foreach (var c in jogo.Candidatos()) { try { var r = GameDir(jogo, c); if (r != null) return r; } catch { } } } catch { }
        return "";
    }

    public static string GameDir(Jogo jogo, string path) {
        if (string.IsNullOrWhiteSpace(path)) return null;
        path = Environment.ExpandEnvironmentVariables(path.Trim().Trim('"')).Replace('/', '\\');
        if (path.EndsWith(jogo.Exe, StringComparison.OrdinalIgnoreCase)) path = Path.GetDirectoryName(path);
        if (!Directory.Exists(path)) return null;
        foreach (var d in new[] { path, Path.Combine(path, "Punishing Gray Raven") })
            if (File.Exists(Path.Combine(d, jogo.Exe)) && (jogo.PastaDados == null || Directory.Exists(Path.Combine(d, jogo.PastaDados)))) return Path.GetFullPath(d).TrimEnd('\\');
        return null;
    }

    public static string RegValue(Microsoft.Win32.RegistryHive hive, Microsoft.Win32.RegistryView view, string key, string name) {
        try { using (var b = Microsoft.Win32.RegistryKey.OpenBaseKey(hive, view)) using (var k = b.OpenSubKey(key)) return k == null ? null : k.GetValue(name) as string; } catch { return null; }
    }

    // Bibliotecas da Steam (registro + libraryfolders.vdf).
    public static List<string> BibliotecasSteam() {
        var steams = new List<string> {
            RegValue(HKCU, V64, @"Software\Valve\Steam", "SteamPath"),
            RegValue(HKLM, V32, @"SOFTWARE\Valve\Steam", "InstallPath"),
            RegValue(HKLM, V64, @"SOFTWARE\Valve\Steam", "InstallPath"),
            Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ProgramFilesX86), "Steam"),
            Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ProgramFiles), "Steam") };
        var libraries = new List<string>();
        foreach (var s in steams.Where(x => !string.IsNullOrEmpty(x))) {
            var steam = s.Replace('/', '\\'); libraries.Add(steam);
            foreach (var vdf in new[] { Path.Combine(steam, @"steamapps\libraryfolders.vdf"), Path.Combine(steam, @"config\libraryfolders.vdf") }) {
                string text = null; try { if (File.Exists(vdf)) text = File.ReadAllText(vdf); } catch { }
                if (text == null) continue;
                foreach (Match m in Regex.Matches(text, "\"(?:path|\\d+)\"\\s+\"([^\"]+)\""))
                    libraries.Add(m.Groups[1].Value.Replace(@"\\", @"\"));
            }
        }
        return libraries.Distinct(StringComparer.OrdinalIgnoreCase).ToList();
    }

    // Programas instalados (chaves de desinstalação) cujo nome casa com o padrão.
    public static IEnumerable<string> Desinstalacao(string padrao) {
        foreach (var hive in new[] { HKLM, HKCU }) foreach (var view in new[] { V64, V32 }) {
            var found = new List<string>();
            try {
                using (var b = Microsoft.Win32.RegistryKey.OpenBaseKey(hive, view))
                using (var u = b.OpenSubKey(@"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall")) if (u != null)
                    foreach (var n in u.GetSubKeyNames()) using (var k = u.OpenSubKey(n)) {
                        var name = k == null ? null : k.GetValue("DisplayName") as string;
                        if (name == null || !Regex.IsMatch(name, padrao, RegexOptions.IgnoreCase)) continue;
                        found.Add(k.GetValue("InstallLocation") as string); found.Add(k.GetValue("InstallPath") as string);
                    }
            } catch { }
            foreach (var f in found) yield return f;
        }
    }

    // Executáveis já abertos neste Windows (MuiCache) e regras do firewall que citam o executável.
    public static IEnumerable<string> ExecutaveisConhecidos(string exe) {
        var exes = new List<string>();
        try {
            using (var k = Microsoft.Win32.Registry.CurrentUser.OpenSubKey(@"Software\Classes\Local Settings\Software\Microsoft\Windows\Shell\MuiCache")) if (k != null)
                foreach (var n in k.GetValueNames()) { var i = n.IndexOf(@"\" + exe, StringComparison.OrdinalIgnoreCase); if (i > 0) exes.Add(n.Substring(0, i)); }
        } catch { }
        try {
            using (var k = Microsoft.Win32.Registry.LocalMachine.OpenSubKey(@"SYSTEM\CurrentControlSet\Services\SharedAccess\Parameters\FirewallPolicy\FirewallRules")) if (k != null)
                foreach (var n in k.GetValueNames()) {
                    var m = Regex.Match(k.GetValue(n) as string ?? "", @"\|App=([^|]*\\" + Regex.Escape(exe) + @")\|", RegexOptions.IgnoreCase);
                    if (m.Success) exes.Add(m.Groups[1].Value);
                }
        } catch { }
        return exes;
    }

    // Pastas comuns em cada unidade fixa.
    public static IEnumerable<string> PastasComuns(string nomePasta) {
        foreach (var drive in DriveInfo.GetDrives()) {
            bool ok = false; try { ok = drive.DriveType == DriveType.Fixed && drive.IsReady; } catch { }
            if (!ok) continue;
            var r = drive.RootDirectory.FullName;
            foreach (var rel in new[] { @"SteamLibrary\steamapps\common", @"Steam\steamapps\common", @"Program Files (x86)\Steam\steamapps\common",
                                        @"Program Files\Steam\steamapps\common", @"Games\Steam\steamapps\common", @"Games\SteamLibrary\steamapps\common",
                                        "", "Games", @"Jogos\Games", "Jogos", @"Smilegate\Games", @"Program Files (x86)\Smilegate\Games",
                                        "Program Files", "Program Files (x86)" })
                yield return Path.Combine(r, rel, nomePasta);
        }
    }

    public static IEnumerable<string> CandidatosPGR() {
        foreach (var lib in BibliotecasSteam()) {
            var apps = Path.Combine(lib, "steamapps");
            yield return Path.Combine(apps, @"common\Punishing Gray Raven");
            string[] acfs = new string[0]; try { if (Directory.Exists(apps)) acfs = Directory.GetFiles(apps, "appmanifest_*.acf"); } catch { }
            foreach (var acf in acfs) {
                string text = null; try { text = File.ReadAllText(acf); } catch { }
                if (text == null || text.IndexOf("Punishing", StringComparison.OrdinalIgnoreCase) < 0) continue;
                var m = Regex.Match(text, "\"installdir\"\\s+\"([^\"]+)\"");
                if (m.Success) yield return Path.Combine(apps, "common", m.Groups[1].Value);
            }
        }
        foreach (var f in Desinstalacao("Punishing|Gray Raven|PGR")) yield return f;
        foreach (var e in ExecutaveisConhecidos("PGR.exe")) yield return e;
        foreach (var p in PastasComuns("Punishing Gray Raven")) yield return p;
    }

    public static IEnumerable<string> CandidatosCZN() {
        foreach (var f in Desinstalacao("Chaos ?Zero ?Nightmare")) yield return f;
        // O executável fica em <jogo>\bin: a pasta do jogo é a de cima.
        foreach (var e in ExecutaveisConhecidos("ucldr_ChaosZeroNightmare_GL_loader_x64.exe")) { yield return e; yield return Path.GetDirectoryName(e.TrimEnd('\\')); }
        foreach (var p in PastasComuns("ChaosZeroNightmare")) yield return p;
    }
}


// Ícone de cada jogo: <Pasta>/icone.png, se houver; senão, o do executável do jogo instalado.
// Sem nenhum dos dois, a tela desenha as iniciais do jogo (o repositório não leva arte dos jogos).
public static class Icones {
    [DllImport("user32.dll", CharSet = CharSet.Unicode)]
    static extern int PrivateExtractIcons(string arquivo, int indice, int cx, int cy, IntPtr[] icones, int[] ids, int quantidade, int flags);
    [DllImport("user32.dll")] static extern bool DestroyIcon(IntPtr icone);

    public static Image Carregar(Jogo jogo, string pastaJogo) {
        try {
            string png = Path.Combine(jogo.Base, "icone.png");
            if (File.Exists(png)) using (var s = Image.FromFile(png)) return new Bitmap(s);
        } catch { }
        if (string.IsNullOrEmpty(pastaJogo)) return null;
        string exe = Path.Combine(pastaJogo, jogo.Exe);
        if (!File.Exists(exe)) return null;
        try {
            var h = new IntPtr[1]; var ids = new int[1];
            if (PrivateExtractIcons(exe, 0, 256, 256, h, ids, 1, 0) > 0 && h[0] != IntPtr.Zero) {
                try { using (var icone = Icon.FromHandle(h[0])) return icone.ToBitmap(); }
                finally { DestroyIcon(h[0]); }
            }
        } catch { }
        return null;
    }
}

public static class Visual {
    public static readonly Color Fundo = Color.FromArgb(15, 17, 24), Cartao = Color.FromArgb(26, 30, 41), CartaoSobre = Color.FromArgb(36, 42, 57),
        Borda = Color.FromArgb(46, 53, 70), Texto = Color.FromArgb(236, 240, 248), TextoFraco = Color.FromArgb(150, 162, 186),
        Destaque = Color.FromArgb(104, 136, 255), DestaqueSobre = Color.FromArgb(128, 156, 255),
        Ok = Color.FromArgb(112, 206, 146), Alerta = Color.FromArgb(240, 184, 96),
        Desabilitado = Color.FromArgb(40, 46, 61), TextoDesabilitado = Color.FromArgb(176, 186, 206);

    public static GraphicsPath Arredondado(RectangleF r, float raio) {
        var p = new GraphicsPath(); float d = raio * 2;
        p.AddArc(r.X, r.Y, d, d, 180, 90); p.AddArc(r.Right - d, r.Y, d, d, 270, 90);
        p.AddArc(r.Right - d, r.Bottom - d, d, d, 0, 90); p.AddArc(r.X, r.Bottom - d, d, d, 90, 90);
        p.CloseFigure(); return p;
    }

    public static string Iniciais(string nome) {
        string s = "";
        foreach (var parte in nome.Split(new[] { ' ', ':', '-' }, StringSplitOptions.RemoveEmptyEntries)) {
            if (char.IsLetter(parte[0])) s += char.ToUpperInvariant(parte[0]);
            if (s.Length == 2) break;
        }
        return s.Length == 0 ? "?" : s;
    }

    public static void Icone(Graphics g, Image icone, Jogo jogo, RectangleF r) {
        g.SmoothingMode = SmoothingMode.AntiAlias; g.InterpolationMode = InterpolationMode.HighQualityBicubic;
        if (icone != null) { g.DrawImage(icone, r); return; }
        using (var p = Arredondado(r, r.Width * 0.22f))
        using (var b = new LinearGradientBrush(r, ControlPaint.Light(Destaque, 0.15f), ControlPaint.Dark(Destaque, 0.2f), 45f)) g.FillPath(b, p);
        using (var f = new Font("Segoe UI Semibold", r.Height * 0.34f, GraphicsUnit.Pixel))
        using (var fmt = new StringFormat { Alignment = StringAlignment.Center, LineAlignment = StringAlignment.Center })
            g.DrawString(Iniciais(jogo.Nome), f, Brushes.White, r, fmt);
    }

    public static BotaoPlano Botao(string texto, bool primario) { return new BotaoPlano(texto, primario); }
}

// Botão com pintura própria: o mesmo visual em qualquer jogo e texto legível também quando desabilitado
// (o botão padrão do Windows desenha o texto desabilitado em cinza quase invisível sobre fundo escuro).
public class BotaoPlano : Control {
    public readonly bool Primario;
    bool sobre, apertado;

    public BotaoPlano(string texto, bool primario) {
        Primario = primario; Text = texto;
        SetStyle(ControlStyles.UserPaint | ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer |
                 ControlStyles.ResizeRedraw | ControlStyles.Selectable | ControlStyles.SupportsTransparentBackColor, true);
        BackColor = Visual.Fundo; Size = new Size(150, 40); Margin = new Padding(0, 0, 10, 0);
        Font = new Font("Segoe UI Semibold", 10f); Cursor = Cursors.Hand; TabStop = true;
        AccessibleRole = AccessibleRole.PushButton;
    }

    protected override void OnTextChanged(EventArgs e) { AccessibleName = Text; Invalidate(); base.OnTextChanged(e); }
    protected override void OnMouseEnter(EventArgs e) { sobre = true; Invalidate(); base.OnMouseEnter(e); }
    protected override void OnMouseLeave(EventArgs e) { sobre = apertado = false; Invalidate(); base.OnMouseLeave(e); }
    protected override void OnMouseDown(MouseEventArgs e) { if (e.Button == MouseButtons.Left) { apertado = true; Focus(); Invalidate(); } base.OnMouseDown(e); }
    protected override void OnMouseUp(MouseEventArgs e) { apertado = false; Invalidate(); base.OnMouseUp(e); }
    protected override void OnGotFocus(EventArgs e) { Invalidate(); base.OnGotFocus(e); }
    protected override void OnLostFocus(EventArgs e) { Invalidate(); base.OnLostFocus(e); }
    protected override void OnEnabledChanged(EventArgs e) { Cursor = Enabled ? Cursors.Hand : Cursors.Default; Invalidate(); base.OnEnabledChanged(e); }
    protected override bool IsInputKey(Keys k) { return k == Keys.Enter || k == Keys.Space || base.IsInputKey(k); }
    protected override void OnKeyDown(KeyEventArgs e) {
        if (Enabled && (e.KeyCode == Keys.Enter || e.KeyCode == Keys.Space)) { OnClick(EventArgs.Empty); e.Handled = true; }
        base.OnKeyDown(e);
    }

    protected override void OnPaint(PaintEventArgs e) {
        var g = e.Graphics; g.SmoothingMode = SmoothingMode.AntiAlias;
        Color fundo, borda, texto;
        if (!Enabled) { fundo = Visual.Desabilitado; borda = Visual.Borda; texto = Visual.TextoDesabilitado; }
        else if (Primario) { fundo = apertado ? Visual.Destaque : sobre ? Visual.DestaqueSobre : Visual.Destaque; borda = fundo; texto = Color.White; }
        else { fundo = apertado ? Visual.Borda : sobre ? Visual.CartaoSobre : Visual.Cartao; borda = Focused ? Visual.Destaque : Visual.Borda; texto = Visual.Texto; }
        var r = new RectangleF(0.5f, 0.5f, Width - 1.5f, Height - 1.5f);
        using (var p = Visual.Arredondado(r, 8)) {
            using (var b = new SolidBrush(fundo)) g.FillPath(b, p);
            using (var pen = new Pen(borda, Enabled && Focused && Primario ? 2f : 1f)) g.DrawPath(pen, p);
        }
        TextRenderer.DrawText(g, Text, Font, new Rectangle(4, 0, Width - 8, Height), texto,
            TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.EndEllipsis | TextFormatFlags.SingleLine);
    }
}

// Painel com pintura própria e sem cintilação.
public class PainelDesenho : Panel {
    public PainelDesenho() { DoubleBuffered = true; ResizeRedraw = true; }
}

// Cartão clicável de um jogo na tela inicial.
public class CartaoJogo : Control {
    public readonly Jogo Jogo;
    public Image Icone;
    public string Estado = "Procurando a pasta do jogo...";
    public Color CorEstado = Visual.TextoFraco;
    bool sobre;

    public CartaoJogo(Jogo jogo) {
        Jogo = jogo;
        SetStyle(ControlStyles.UserPaint | ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer |
                 ControlStyles.ResizeRedraw | ControlStyles.Selectable, true);
        BackColor = Visual.Fundo; Size = new Size(230, 282); Margin = new Padding(0, 0, 24, 24);
        Cursor = Cursors.Hand; TabStop = true; AccessibleName = jogo.Nome; AccessibleRole = AccessibleRole.PushButton;
    }

    protected override void OnMouseEnter(EventArgs e) { sobre = true; Invalidate(); base.OnMouseEnter(e); }
    protected override void OnMouseLeave(EventArgs e) { sobre = false; Invalidate(); base.OnMouseLeave(e); }
    protected override void OnGotFocus(EventArgs e) { Invalidate(); base.OnGotFocus(e); }
    protected override void OnLostFocus(EventArgs e) { Invalidate(); base.OnLostFocus(e); }
    protected override void OnEnabledChanged(EventArgs e) { Invalidate(); base.OnEnabledChanged(e); }
    protected override bool IsInputKey(Keys k) { return k == Keys.Enter || k == Keys.Space || base.IsInputKey(k); }
    protected override void OnKeyDown(KeyEventArgs e) {
        if (e.KeyCode == Keys.Enter || e.KeyCode == Keys.Space) { OnClick(EventArgs.Empty); e.Handled = true; }
        base.OnKeyDown(e);
    }

    protected override void OnPaint(PaintEventArgs e) {
        var g = e.Graphics; g.SmoothingMode = SmoothingMode.AntiAlias;
        g.TextRenderingHint = System.Drawing.Text.TextRenderingHint.ClearTypeGridFit;
        bool ativo = Enabled && (sobre || Focused);
        var r = new RectangleF(1, 1, Width - 3, Height - 3);
        using (var p = Visual.Arredondado(r, 18)) {
            using (var b = new SolidBrush(ativo ? Visual.CartaoSobre : Visual.Cartao)) g.FillPath(b, p);
            using (var pen = new Pen(ativo ? Visual.Destaque : Visual.Borda, ativo ? 2f : 1f)) g.DrawPath(pen, p);
        }
        const float lado = 108;
        Visual.Icone(g, Icone, Jogo, new RectangleF((Width - lado) / 2, 30, lado, lado));
        using (var fmt = new StringFormat { Alignment = StringAlignment.Center, Trimming = StringTrimming.EllipsisWord }) {
            using (var f = new Font("Segoe UI Semibold", 12.5f)) using (var b = new SolidBrush(Visual.Texto))
                g.DrawString(Jogo.Nome, f, b, new RectangleF(14, 154, Width - 28, 52), fmt);
            var linhas = Estado.Split('\n');
            using (var f = new Font("Segoe UI Semibold", 9.5f)) using (var b = new SolidBrush(CorEstado))
                g.DrawString(linhas[0], f, b, new RectangleF(12, 208, Width - 24, 22), fmt);
            if (linhas.Length > 1)
                using (var f = new Font("Segoe UI", 9f)) using (var b = new SolidBrush(Visual.TextoFraco))
                    g.DrawString(linhas[1], f, b, new RectangleF(12, 231, Width - 24, linhas.Length > 2 ? 20 : 40), fmt);
            if (linhas.Length > 2)   // data da última atualização da tradução
                using (var f = new Font("Segoe UI", 8.5f)) using (var b = new SolidBrush(Visual.TextoFraco))
                    g.DrawString(linhas[2], f, b, new RectangleF(12, 252, Width - 24, 20), fmt);
        }
    }
}

public class Launcher : Form {
    TableLayoutPanel inicio, telaJogo;
    FlowLayoutPanel grade;
    PainelDesenho iconeJogo;
    TextBox folder;
    Label status, statusInicio, titulo, subtitle, details, footer;
    ProgressBar progress;
    BotaoPlano voltar, browse, apply, restore, help, updates;
    string enderecoAtualizacao;
    bool busy;
    Jogo atual;
    readonly List<CartaoJogo> cartoes = new List<CartaoJogo>();
    readonly Dictionary<string, string> pastas = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
    readonly Dictionary<string, Image> icones = new Dictionary<string, Image>(StringComparer.OrdinalIgnoreCase);
    readonly Dictionary<string, Situacao> situacoes = new Dictionary<string, Situacao>(StringComparer.OrdinalIgnoreCase);

    static Label Rotulo(string texto, float tamanho, bool forte, Color cor) {
        return new Label { Text = texto, AutoSize = true, ForeColor = cor, BackColor = Visual.Fundo,
            Font = new Font(forte ? "Segoe UI Semibold" : "Segoe UI", tamanho), Margin = new Padding(0, 0, 0, 4) };
    }

    public Launcher() {
        Text = "Traduções PT-BR · launcher v" + Atualizacoes.VersaoAtual;
        ClientSize = new Size(1040, 720); MinimumSize = new Size(900, 700);
        Icon = Icon.ExtractAssociatedIcon(Application.ExecutablePath);
        BackColor = Visual.Fundo; ForeColor = Visual.Texto; Font = new Font("Segoe UI", 10f);
        StartPosition = FormStartPosition.CenterScreen; AutoScaleMode = AutoScaleMode.Dpi; DoubleBuffered = true;
        MontarInicio(); MontarTelaJogo();
        Controls.Add(telaJogo); Controls.Add(inicio);
        telaJogo.Visible = false;
        Shown += async (s, e) => {
            await System.Threading.Tasks.Task.Run(() => DetectarTudo());
            foreach (var c in cartoes) c.Invalidate();
        };
    }

    // ---- tela inicial: um cartão por jogo, em ordem alfabética
    void MontarInicio() {
        inicio = new TableLayoutPanel { Dock = DockStyle.Fill, BackColor = Visual.Fundo, Padding = new Padding(44, 36, 44, 20), ColumnCount = 1, RowCount = 3 };
        inicio.RowStyles.Add(new RowStyle(SizeType.Absolute, 112));
        inicio.RowStyles.Add(new RowStyle(SizeType.Percent, 100));
        inicio.RowStyles.Add(new RowStyle(SizeType.Absolute, 52));

        var cabecalho = new FlowLayoutPanel { Dock = DockStyle.Fill, FlowDirection = FlowDirection.TopDown, WrapContents = false, BackColor = Visual.Fundo };
        cabecalho.Controls.Add(Rotulo("Traduções PT-BR", 26f, true, Visual.Texto));
        cabecalho.Controls.Add(Rotulo("Escolha um jogo para instalar ou restaurar a tradução.", 11f, false, Visual.TextoFraco));
        inicio.Controls.Add(cabecalho, 0, 0);

        grade = new FlowLayoutPanel { Dock = DockStyle.Fill, AutoScroll = true, BackColor = Visual.Fundo, Padding = new Padding(2, 8, 0, 0) };
        foreach (var j in Jogos.Todos.OrderBy(x => x.Nome, StringComparer.CurrentCultureIgnoreCase)) {
            var c = new CartaoJogo(j);
            c.Click += (s, e) => { if (!busy) AbrirJogo(((CartaoJogo)s).Jogo); };
            cartoes.Add(c); grade.Controls.Add(c);
        }
        inicio.Controls.Add(grade, 0, 1);

        var rodape = new TableLayoutPanel { Dock = DockStyle.Fill, BackColor = Visual.Fundo, ColumnCount = 2, RowCount = 1 };
        rodape.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 100));
        rodape.ColumnStyles.Add(new ColumnStyle(SizeType.Absolute, 160));
        statusInicio = new Label { Dock = DockStyle.Fill, TextAlign = ContentAlignment.MiddleLeft, ForeColor = Visual.TextoFraco, BackColor = Visual.Fundo,
            Text = "Launcher v" + Atualizacoes.VersaoAtual + " · " + Atualizacoes.Repositorio.Replace("https://", "") };
        updates = Visual.Botao("Atualizações", false); updates.Dock = DockStyle.Fill; updates.Margin = new Padding(0, 6, 0, 6);
        updates.Click += async (s, e) => {
            if (enderecoAtualizacao != null) {
                try { Process.Start(new ProcessStartInfo(enderecoAtualizacao) { UseShellExecute = true }); }
                catch { statusInicio.Text = "Abra os lançamentos pelo endereço: " + Atualizacoes.Repositorio + "/releases"; }
                return;
            }
            ResultadoAtualizacao resultado = null;
            await Run((path, avisar) => { resultado = Atualizacoes.Consultar(); return resultado.Mensagem; }, statusInicio);
            if (resultado != null && resultado.Disponivel) { enderecoAtualizacao = resultado.Endereco; updates.Text = "Ver lançamento"; }
        };
        rodape.Controls.Add(statusInicio, 0, 0); rodape.Controls.Add(updates, 1, 0);
        inicio.Controls.Add(rodape, 0, 2);
    }

    // ---- tela de um jogo: pasta, situação, ações (o mesmo layout para todos os jogos)
    void MontarTelaJogo() {
        telaJogo = new TableLayoutPanel { Dock = DockStyle.Fill, BackColor = Visual.Fundo, Padding = new Padding(44, 24, 44, 20), ColumnCount = 1 };
        int[] alturas = { 46, 128, 28, 42, -1, 60, 62, 30 };
        foreach (int h in alturas) telaJogo.RowStyles.Add(h < 0 ? new RowStyle(SizeType.Percent, 100) : new RowStyle(SizeType.Absolute, h));
        telaJogo.RowCount = alturas.Length;

        voltar = Visual.Botao("←  Todos os jogos", false); voltar.Width = 180; voltar.Height = 36;
        voltar.Click += (s, e) => VoltarAoInicio();
        telaJogo.Controls.Add(voltar, 0, 0);

        var cabecalho = new TableLayoutPanel { Dock = DockStyle.Fill, BackColor = Visual.Fundo, ColumnCount = 2, RowCount = 1, Padding = new Padding(0, 8, 0, 8) };
        cabecalho.ColumnStyles.Add(new ColumnStyle(SizeType.Absolute, 124));
        cabecalho.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 100));
        iconeJogo = new PainelDesenho { Dock = DockStyle.Fill, BackColor = Visual.Fundo, Margin = new Padding(0, 0, 18, 0) };
        iconeJogo.Paint += (s, e) => {
            if (atual == null) return;
            Image ic; icones.TryGetValue(atual.Id, out ic);
            float lado = Math.Min(iconeJogo.Width, iconeJogo.Height);
            Visual.Icone(e.Graphics, ic, atual, new RectangleF(0, (iconeJogo.Height - lado) / 2, lado, lado));
        };
        var textos = new FlowLayoutPanel { Dock = DockStyle.Fill, FlowDirection = FlowDirection.TopDown, WrapContents = false, BackColor = Visual.Fundo, Padding = new Padding(0, 14, 0, 0) };
        titulo = Rotulo("", 22f, true, Visual.Texto);
        subtitle = Rotulo("", 10.5f, false, Visual.TextoFraco); subtitle.MaximumSize = new Size(760, 0);
        textos.Controls.Add(titulo); textos.Controls.Add(subtitle);
        cabecalho.Controls.Add(iconeJogo, 0, 0); cabecalho.Controls.Add(textos, 1, 0);
        telaJogo.Controls.Add(cabecalho, 0, 1);

        telaJogo.Controls.Add(Rotulo("Pasta do jogo", 10f, true, Visual.TextoFraco), 0, 2);
        var linhaPasta = new TableLayoutPanel { Dock = DockStyle.Fill, BackColor = Visual.Fundo, ColumnCount = 2 };
        linhaPasta.ColumnStyles.Add(new ColumnStyle(SizeType.Percent, 100));
        linhaPasta.ColumnStyles.Add(new ColumnStyle(SizeType.Absolute, 150));
        folder = new TextBox { Dock = DockStyle.Fill, BackColor = Visual.Cartao, ForeColor = Visual.Texto, BorderStyle = BorderStyle.FixedSingle, Font = new Font("Segoe UI", 11f), Margin = new Padding(0, 4, 10, 0) };
        browse = Visual.Botao("Procurar...", false); browse.Dock = DockStyle.Fill; browse.Margin = new Padding(0, 0, 0, 2);
        browse.Click += (s, e) => {
            using (var d = new FolderBrowserDialog()) {
                d.Description = "Selecione a pasta que contém " + atual.Exe;
                if (Directory.Exists(folder.Text)) d.SelectedPath = folder.Text;
                if (d.ShowDialog(this) == DialogResult.OK) folder.Text = d.SelectedPath;
            }
        };
        linhaPasta.Controls.Add(folder, 0, 0); linhaPasta.Controls.Add(browse, 1, 0);
        telaJogo.Controls.Add(linhaPasta, 0, 3);

        details = new Label { Dock = DockStyle.Fill, Padding = new Padding(14), Margin = new Padding(0, 12, 0, 0), BackColor = Visual.Cartao, ForeColor = Visual.TextoFraco };
        telaJogo.Controls.Add(details, 0, 4);

        var acoes = new FlowLayoutPanel { Dock = DockStyle.Fill, BackColor = Visual.Fundo, Padding = new Padding(0, 14, 0, 0), WrapContents = false };
        apply = Visual.Botao("Aplicar tradução", true); apply.Width = 180;
        restore = Visual.Botao("Restaurar original", false); restore.Width = 180;
        help = Visual.Botao("Ajuda", false); help.Width = 100;
        acoes.Controls.AddRange(new Control[] { apply, restore, help });
        telaJogo.Controls.Add(acoes, 0, 5);

        var baixo = new TableLayoutPanel { Dock = DockStyle.Fill, BackColor = Visual.Fundo, ColumnCount = 1, RowCount = 2 };
        baixo.RowStyles.Add(new RowStyle(SizeType.Percent, 100)); baixo.RowStyles.Add(new RowStyle(SizeType.Absolute, 6));
        status = new Label { Dock = DockStyle.Fill, ForeColor = Visual.TextoFraco, BackColor = Visual.Fundo, Padding = new Padding(0, 6, 0, 0) };
        progress = new ProgressBar { Dock = DockStyle.Fill, Style = ProgressBarStyle.Marquee, Visible = false };
        baixo.Controls.Add(status, 0, 0); baixo.Controls.Add(progress, 0, 1);
        telaJogo.Controls.Add(baixo, 0, 6);

        footer = new Label { Dock = DockStyle.Fill, ForeColor = Visual.TextoFraco, BackColor = Visual.Fundo, Font = new Font("Segoe UI", 9f), TextAlign = ContentAlignment.MiddleLeft };
        telaJogo.Controls.Add(footer, 0, 7);

        folder.TextChanged += (s, e) => { if (atual != null && !busy) { pastas[atual.Id] = folder.Text; AtualizarSituacao(); } };
        apply.Click += async (s, e) => {
            var j = atual;
            await Run((path, avisar) => { Installer.Preparar(j, Pacotes.Garantir(j, path, avisar)); return Installer.Apply(path); }, status);
            AtualizarSituacao();
        };
        // Restaurar original: o mesmo que a antiga opção "Original do jogo" (restaura se houver backup; senão, confere os originais).
        restore.Click += async (s, e) => { var j = atual; await Run((path, avisar) => RestoreOrVerify(j, path), status); AtualizarSituacao(); };
        help.Click += (s, e) => MessageBox.Show(this, Textos.Ajuda(atual), atual.Nome + " · Primeiros passos", MessageBoxButtons.OK, MessageBoxIcon.Information);
    }

    // Pasta, ícone, versão instalada e compatibilidade de cada jogo (só lê registro e disco). Roda fora da thread da interface.
    void DetectarTudo() {
        Catalogos.Atualizar();   // sem conexão, vale o último catálogo guardado (ou só os pacotes locais)
        foreach (var c in cartoes) {
            var j = c.Jogo;
            string pasta = Deteccao.Pasta(j);
            Image ic = Icones.Carregar(j, pasta);
            var sit = Situacao.Avaliar(j, pasta);
            lock (pastas) { if (!pastas.ContainsKey(j.Id)) pastas[j.Id] = pasta; icones[j.Id] = ic; situacoes[j.Id] = sit; }
            c.Icone = ic; c.Estado = sit.Cartao(j); c.CorEstado = sit.Cor;
        }
    }

    void AbrirJogo(Jogo j) {
        atual = j; Installer.Preparar(j, null);
        titulo.Text = j.Nome;
        string p; folder.Text = pastas.TryGetValue(j.Id, out p) ? p : "";
        var sit = AtualizarSituacao();
        status.Text = sit.Pacote != null ? "Feche o jogo antes de aplicar ou restaurar. Verificação, backup dos originais e instalação são automáticos." : "";
        inicio.Visible = false; telaJogo.Visible = true; iconeJogo.Invalidate(); voltar.Focus();
    }

    // Recalcula a situação do jogo aberto (versão instalada x versão traduzida) e atualiza o rodapé.
    Situacao AtualizarSituacao() {
        if (atual == null) return null;
        var sit = Situacao.Avaliar(atual, folder.Text);
        situacoes[atual.Id] = sit;
        subtitle.Text = Textos.Subtitulo(atual, sit); details.Text = Textos.Detalhes(atual, sit);
        footer.Text = sit.Linha(); footer.ForeColor = sit.Cor;
        apply.Enabled = !busy && sit.Pacote != null;
        restore.Enabled = !busy && (sit.Pacote != null || sit.Aplicada);
        return sit;
    }

    void VoltarAoInicio() {
        foreach (var c in cartoes) {
            string p; pastas.TryGetValue(c.Jogo.Id, out p);
            var sit = Situacao.Avaliar(c.Jogo, p); situacoes[c.Jogo.Id] = sit;
            c.Estado = sit.Cartao(c.Jogo); c.CorEstado = sit.Cor;
            if (c.Icone == null && !string.IsNullOrEmpty(p)) { c.Icone = Icones.Carregar(c.Jogo, p); icones[c.Jogo.Id] = c.Icone; }
            c.Invalidate();
        }
        telaJogo.Visible = false; inicio.Visible = true;
        var atualCartao = cartoes.FirstOrDefault(x => x.Jogo == atual); if (atualCartao != null) atualCartao.Focus();
    }

    // Restaura pelo backup; sem tradução aplicada, confere os originais com o pacote que já estiver no disco.
    static string RestoreOrVerify(Jogo j, string path) {
        Installer.Preparar(j, null);
        if (Installer.Instalado(path)) return Installer.Restore(path);
        var p = Pacotes.Escolher(j, j.VersaoInstalada == null ? null : j.VersaoInstalada(path));
        if (p == null || !p.Baixado) return "A tradução não está aplicada nesta pasta: o jogo já está com os arquivos originais.";
        Installer.Preparar(j, p); Installer.Verify(path);
        return "Recursos originais conferidos. Nenhuma tradução deste pacote está aplicada.";
    }

    void Habilitar(bool sim) {
        foreach (var c in new Control[] { voltar, browse, help, updates, folder }) c.Enabled = sim;
        if (sim) AtualizarSituacao(); else apply.Enabled = restore.Enabled = false;
        foreach (var c in cartoes) c.Enabled = sim;
    }

    // Roda a ação fora da thread da interface. A ação recebe a pasta e um avisar(texto, porcentagem ou -1).
    async System.Threading.Tasks.Task Run(Func<string, Action<string, int>, string> action, Label alvo) {
        if (busy) return; busy = true; string selected = folder.Text; if (atual != null) Installer.Preparar(atual, null);
        Habilitar(false); progress.Visible = alvo == status; progress.Style = ProgressBarStyle.Marquee;
        alvo.Text = "Conferindo recursos e preparando a operação...";
        Action<string, int> avisar = (texto, pct) => BeginInvoke((Action)(() => {
            alvo.Text = texto;
            if (pct < 0) progress.Style = ProgressBarStyle.Marquee;
            else { progress.Style = ProgressBarStyle.Continuous; progress.Value = Math.Max(0, Math.Min(100, pct)); }
        }));
        try { string r = await System.Threading.Tasks.Task.Run(() => action(selected, avisar)); alvo.Text = r; }
        catch (Exception e) { alvo.Text = "Operação interrompida: " + e.Message; }
        finally { busy = false; progress.Visible = false; progress.Style = ProgressBarStyle.Marquee; Habilitar(true); }
    }

    protected override void OnFormClosing(FormClosingEventArgs e) {
        if (busy) { e.Cancel = true; (telaJogo.Visible ? status : statusInicio).Text = "Aguarde a operação terminar antes de fechar o launcher."; }
        base.OnFormClosing(e);
    }

    protected override void Dispose(bool disposing) {
        if (disposing) foreach (var i in icones.Values) if (i != null) i.Dispose();
        base.Dispose(disposing);
    }

    static void SavePreview(Launcher window, string label) {
        window.Refresh(); Application.DoEvents();
        using (var bitmap = new Bitmap(window.Width, window.Height)) {
            window.DrawToBitmap(bitmap, new Rectangle(Point.Empty, bitmap.Size));
            bitmap.Save(Path.Combine(Installer.Base, "launcher-" + label + ".png"));
        }
    }

    // Uma opção da linha de comando para o jogo de Installer.Atual. --apply e --baixar baixam o pacote se preciso;
    // --verify usa só o pacote que já estiver no disco.
    static string Comando(string opcao, string pasta) {
        var j = Installer.Atual;
        Func<string> versao = () => j.VersaoInstalada == null ? null : j.VersaoInstalada(pasta);
        switch (opcao) {
            case "--verify": {
                Catalogos.Atualizar();
                var p = Pacotes.Escolher(j, versao());
                if (p == null || !p.Baixado) throw new Exception("O pacote de " + j.Nome + " não está no disco. Rode --baixar antes.");
                Installer.Preparar(j, p); return Installer.Verify(pasta);
            }
            case "--apply": Catalogos.Atualizar(); Installer.Preparar(j, Pacotes.Garantir(j, pasta, null)); return Installer.Apply(pasta);
            case "--baixar": {
                string erro = Catalogos.Atualizar();
                var p = Pacotes.Garantir(j, pasta, null);
                return "Pacote v" + p.Traducao + " (jogo " + p.JogoVersao + ") em " + p.Pasta + (erro != null ? "\r\n" + erro : "");
            }
            case "--restore": return Installer.Restore(pasta);
            case "--validate-restore": return Installer.ValidateRestore(pasta);
            case "--detectar": return Deteccao.Pasta(j);
            default: return null;
        }
    }

    // Linha de comando: [--jogo <id>] --verify|--apply|--baixar|--restore|--validate-restore|--detectar <pasta> [saida].
    // Sem --jogo, usa o PGR.
    [STAThread] public static int Main(string[] args) {
        if (args.Length == 2 && args[0] == "--consultar-atualizacoes") {
            try { var resultado = Atualizacoes.Consultar(); File.WriteAllText(args[1], resultado.Mensagem, Encoding.UTF8); return 0; }
            catch (Exception erro) { File.WriteAllText(args[1], erro.Message, Encoding.UTF8); return 1; }
        }
        if (args.Length >= 2 && args[0] == "--jogo") {
            try { Installer.Preparar(Jogos.Por(args[1]), null); } catch (Exception e) { Console.Error.WriteLine(e.Message); return 2; }
            args = args.Skip(2).ToArray();
        }
        if (args.Length >= 2 && args[0].StartsWith("--")) {
            try {
                string result = Comando(args[0], args[1]);
                if (result == null) throw new Exception("Opção desconhecida."); if (args.Length >= 3) File.WriteAllText(args[2], result, Encoding.UTF8); return 0;
            } catch (Exception e) { if (args.Length >= 3) File.WriteAllText(args[2], e.ToString(), Encoding.UTF8); return 1; }
        }
        Application.EnableVisualStyles(); Application.SetCompatibleTextRenderingDefault(false);
        // --preview: grava launcher-inicio.png e um launcher-jogo-<id>.png por jogo ao lado do exe (sem aplicar nada).
        if (args.Length == 1 && args[0] == "--preview") {
            using (var window = new Launcher()) {
                window.Show(); window.DetectarTudo(); Application.DoEvents();
                SavePreview(window, "inicio");
                foreach (var c in window.cartoes.ToList()) { window.AbrirJogo(c.Jogo); SavePreview(window, "jogo-" + c.Jogo.Id); }
                window.Close();
            }
            return 0;
        }
        Application.Run(new Launcher()); return 0;
    }
}
