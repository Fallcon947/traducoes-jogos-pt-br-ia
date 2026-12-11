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
    public const string VersaoAtual = "1.4";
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
