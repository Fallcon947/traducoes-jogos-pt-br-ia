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

    // O payload/ tem todos os arquivos que o manifest pede, no tamanho certo? (O conteúdo, Installer.Verify confere.)
    // Um pacote com manifest novo e payload antigo (ex.: repositório atualizado sem remontar) não conta como presente:
    // o launcher usa o pacote já baixado ou baixa o do catálogo. Só o resultado positivo fica guardado.
    static readonly HashSet<string> completos = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
    static long Tamanho(string p) { try { var f = new FileInfo(p); return f.Exists ? f.Length : -1; } catch { return -1; } }
    public static bool PayloadCompleto(string pasta, string manifestSha) {
        string chave = pasta + "|" + manifestSha;
        lock (completos) if (completos.Contains(chave)) return true;
        bool ok;
        try {
            var m = new JavaScriptSerializer { MaxJsonLength = 32 * 1024 * 1024 }.Deserialize<Manifest>(File.ReadAllText(Path.Combine(pasta, "manifest.json"), Encoding.UTF8));
            string payload = Path.Combine(pasta, "payload");
            ok = m.files != null && m.files.All(f => f.ranges != null
                ? f.ranges.All(r => Tamanho(Path.Combine(payload, r.blob)) == r.size)
                : Tamanho(Path.Combine(payload, f.blob ?? f.path)) == f.size);
        } catch { ok = false; }
        if (ok) lock (completos) completos.Add(chave);
        return ok;
    }

    // Todos os pacotes confiáveis que o launcher conhece para o jogo.
    public static List<Pacote> Candidatos(Jogo j) {
        var lista = new List<Pacote>();
        var entradas = Catalogos.Entradas(j);
        // 1) pasta ao lado do exe: vale se o manifest for o fixado no código ou um dos publicados no catálogo
        //    e se o payload/ estiver completo
        string local = HashArquivo(Path.Combine(j.Base, "manifest.json"));
        if (local != null && (local == j.ManifestSha256 || entradas.Any(e => e.manifest_sha256 == local)) && PayloadCompleto(j.Base, local)) {
            var info = j.Info;
            lista.Add(new Pacote { Pasta = j.Base, ManifestSha256 = local, Local = true, Traducao = info.traducao, JogoVersao = info.jogo,
                                   AtualizadoEm = info.atualizado_em, Conteudo = info.conteudo, Indices = IndicesDoManifest(j.Base),
                                   Entrada = entradas.FirstOrDefault(e => e.manifest_sha256 == local) });
        }
        // 2) entradas do catálogo, já baixadas ou não
        foreach (var e in entradas) {
            if (lista.Any(p => p.ManifestSha256 == e.manifest_sha256)) continue;
            string pasta = PastaBaixada(j, e);
            bool baixado = HashArquivo(Path.Combine(pasta, "manifest.json")) == e.manifest_sha256 && PayloadCompleto(pasta, e.manifest_sha256);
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
