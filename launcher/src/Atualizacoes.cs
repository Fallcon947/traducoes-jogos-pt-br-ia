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
    public const string VersaoAtual = "1.8";
    public const string Repositorio = "https://github.com/Fallcon947/traducoes-jogos-pt-br-ia";
    const string Api = "https://api.github.com/repos/Fallcon947/traducoes-jogos-pt-br-ia/releases?per_page=30";
    static readonly Regex Tag = new Regex(@"^v?(?<base>\d+\.\d+(?:\.\d+)?)(?:-beta(?:\.(?<beta>\d+))?)?$");

    internal static bool TryVersion(string tag, out Version number, out int beta) {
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

    internal static int Compare(Version left, int leftBeta, Version right, int rightBeta) {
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

// ---- Atualização automática do launcher. A versão nova vem do catálogo assinado (entrada "launcher", gravada por
// release.py launcher): o ZIP só é aceito com o tamanho e o SHA-256 do catálogo, e o exe de dentro dele com o
// exe_sha256. O Windows não deixa sobrescrever um exe em execução, mas deixa renomeá-lo: o atual vira
// TraducoesPTBR.exe.old, o novo entra no lugar e é aberto; a próxima abertura apaga o .old.
public static class AutoAtualizacao {
    // Caminho do exe em execução (os testes trocam por outro).
    public static string Exe = Application.ExecutablePath;
    const string NomeNoZip = "TraducoesPTBR.exe";

    // Entrada do catálogo (baixado ou ao lado do exe) com um launcher mais novo que este, ou null.
    public static EntradaLauncher Disponivel() {
        Version melhor; int melhorBeta; Atualizacoes.TryVersion(Atualizacoes.VersaoAtual, out melhor, out melhorBeta);
        EntradaLauncher r = null;
        foreach (var c in new[] { Catalogos.Atual, Catalogos.Local }) {
            var e = c == null ? null : c.launcher;
            Version v; int beta;
            if (e == null || string.IsNullOrEmpty(e.url) || string.IsNullOrEmpty(e.sha256) || string.IsNullOrEmpty(e.exe_sha256)) continue;
            if (!Atualizacoes.TryVersion(e.versao, out v, out beta) || Atualizacoes.Compare(v, beta, melhor, melhorBeta) <= 0) continue;
            melhor = v; melhorBeta = beta; r = e;
        }
        return r;
    }

    // Página do release da versão (para quem não pode trocar o exe na pasta dele).
    public static string Pagina(EntradaLauncher e) {
        return Atualizacoes.Repositorio + "/releases/tag/" + Uri.EscapeDataString(string.IsNullOrEmpty(e.tag) ? "v" + e.versao : e.tag);
    }

    // Sobras de uma atualização anterior. O processo antigo pode ainda estar fechando: tenta por alguns segundos.
    public static void LimparSobras() {
        if (!File.Exists(Exe + ".old") && !File.Exists(Exe + ".new")) return;
        var t = new System.Threading.Thread(() => {
            for (int i = 0; i < 20; i++) {
                bool restou = false;
                foreach (var s in new[] { Exe + ".old", Exe + ".new" }) {
                    try { if (File.Exists(s)) File.Delete(s); } catch { restou = true; }
                }
                if (!restou) return;
                System.Threading.Thread.Sleep(300);
            }
        }) { IsBackground = true };
        t.Start();
        t.Join(1000);   // na linha de comando o processo pode terminar logo: dá um tempo para a primeira tentativa
    }

    static string Sha(string arquivo) { using (var sha = SHA256.Create()) using (var s = File.OpenRead(arquivo)) return BitConverter.ToString(sha.ComputeHash(s)).Replace("-", "").ToLowerInvariant(); }

    // Baixa, confere e troca o exe. Depois disso, quem chamou abre o Exe de novo e fecha este processo.
    public static string Instalar(EntradaLauncher e, Action<string, int> avisar) {
        string pasta = Path.GetDirectoryName(Exe), novo = Exe + ".new", velho = Exe + ".old";
        // permissão de escrita na pasta do launcher (ex.: Program Files exige administrador)
        try { File.WriteAllText(novo, ""); File.Delete(novo); }
        catch (UnauthorizedAccessException) { throw new SemPermissao(pasta); }

        string downloads = Path.Combine(Catalogos.Cache, "downloads");
        Directory.CreateDirectory(downloads);
        string zip = Path.Combine(downloads, "launcher-" + e.versao + ".zip.part");
        try {
            ServicePointManager.SecurityProtocol |= SecurityProtocolType.Tls12;
            var pedido = (HttpWebRequest)WebRequest.Create(e.url);
            pedido.UserAgent = "TraducoesPTBR/" + Atualizacoes.VersaoAtual; pedido.Timeout = 30000; pedido.ReadWriteTimeout = 60000;
            long lidos = 0; string hash;
            using (var resposta = (HttpWebResponse)pedido.GetResponse())
            using (var origem = resposta.GetResponseStream())
            using (var destino = new FileStream(zip, FileMode.Create, FileAccess.Write, FileShare.None))
            using (var sha = SHA256.Create()) {
                long total = e.tamanho > 0 ? e.tamanho : resposta.ContentLength;
                var buf = new byte[1 << 16]; int n;
                while ((n = origem.Read(buf, 0, buf.Length)) > 0) {
                    destino.Write(buf, 0, n); sha.TransformBlock(buf, 0, n, null, 0); lidos += n;
                    if (e.tamanho > 0 && lidos > e.tamanho) throw new Exception("O download passou do tamanho esperado; cancelado.");
                    if (avisar != null) avisar("Baixando o launcher v" + e.versao + "...", total > 0 ? (int)(lidos * 100 / total) : -1);
                }
                sha.TransformFinalBlock(new byte[0], 0, 0);
                hash = BitConverter.ToString(sha.Hash).Replace("-", "").ToLowerInvariant();
            }
            if ((e.tamanho > 0 && lidos != e.tamanho) || hash != e.sha256) throw new Exception("O launcher baixado não confere com o catálogo (download incompleto ou alterado). Tente de novo.");

            using (var arquivo = new FileStream(zip, FileMode.Open, FileAccess.Read))
            using (var z = new System.IO.Compression.ZipArchive(arquivo, System.IO.Compression.ZipArchiveMode.Read)) {
                var entrada = z.Entries.FirstOrDefault(x => x.FullName == NomeNoZip);
                if (entrada == null) throw new Exception("O ZIP do launcher não tem o " + NomeNoZip + ".");
                using (var de = entrada.Open()) using (var para = new FileStream(novo, FileMode.Create, FileAccess.Write)) de.CopyTo(para);
            }
            if (Sha(novo) != e.exe_sha256) { File.Delete(novo); throw new Exception("O exe do launcher baixado não confere com o catálogo."); }

            if (avisar != null) avisar("Trocando o launcher...", 100);
            if (File.Exists(velho)) File.Delete(velho);
            File.Move(Exe, velho);
            try { File.Move(novo, Exe); }
            catch { File.Move(velho, Exe); throw; }
        } catch (UnauthorizedAccessException) {
            try { if (File.Exists(novo)) File.Delete(novo); } catch { }
            throw new SemPermissao(pasta);
        } finally {
            try { if (File.Exists(zip)) File.Delete(zip); } catch { }
        }
        return "Launcher atualizado para a v" + e.versao + ". Abrindo a versão nova...";
    }

    // Abre o exe (já trocado) e devolve true se conseguiu; quem chamou fecha este processo.
    public static bool Reabrir() {
        try { Process.Start(new ProcessStartInfo(Exe) { UseShellExecute = false, WorkingDirectory = Path.GetDirectoryName(Exe) }); return true; }
        catch { return false; }
    }
}

public class SemPermissao : Exception {
    public SemPermissao(string pasta) : base("Sem permissão para trocar o launcher na pasta " + pasta + ". Baixe a versão nova pela página de lançamentos e extraia o ZIP por cima.") { }
}
