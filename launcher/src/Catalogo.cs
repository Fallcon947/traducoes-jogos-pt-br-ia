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

// ---- Catálogo de pacotes (catalogo.json + catalogo.sig na branch main do repositório; launcher/release.py gera).
// O launcher só aceita um catálogo assinado pela chave privada do projeto; a pública fica abaixo.
public class EntradaCatalogo {
    public string traducao, jogo, atualizado_em, conteudo, tag, url, sha256, manifest_sha256;
    public long tamanho;
    public Dictionary<string, string> indices;
}
// Versão mais recente do próprio launcher (release.py launcher): ZIP do release v<versao> e o exe dentro dele.
public class EntradaLauncher {
    public string versao, tag, url, sha256, exe_sha256;
    public long tamanho;
}
public class Catalogo {
    public int formato;
    public string repositorio, gerado_em;
    public Dictionary<string, EntradaCatalogo[]> jogos;
    public EntradaLauncher launcher;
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

    // catalogo.json + catalogo.sig ao lado do exe (no repositório, regravados por release.py pacote): valem se a
    // assinatura conferir. Assim o pacote recém-montado é aceito antes de o catálogo chegar ao GitHub, sem trocar
    // Jogo.ManifestSha256 nem recompilar.
    static Catalogo local;
    static bool localLido;
    public static Catalogo Local {
        get {
            lock (trava) {
                if (!localLido) {
                    localLido = true;
                    try {
                        string c = Path.Combine(Installer.Base, "catalogo.json"), s = Path.Combine(Installer.Base, "catalogo.sig");
                        if (File.Exists(c) && File.Exists(s)) local = Interpretar(File.ReadAllBytes(c), File.ReadAllText(s));
                    } catch { local = null; }
                }
                return local;
            }
        }
    }

    // Entradas do jogo no catálogo baixado e no local, sem repetir pacotes (mesmo manifest).
    public static EntradaCatalogo[] Entradas(Jogo j) {
        var r = new List<EntradaCatalogo>();
        foreach (var c in new[] { Atual, Local }) {
            EntradaCatalogo[] l;
            if (c == null || !c.jogos.TryGetValue(j.Id, out l) || l == null) continue;
            foreach (var e in l) if (!r.Any(x => x.manifest_sha256 == e.manifest_sha256)) r.Add(e);
        }
        return r.ToArray();
    }
}
