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
// O pacote ao lado do exe vale se o SHA-256 do manifest estiver no catálogo assinado (o baixado ou o catalogo.json
// ao lado do exe) ou for o ManifestSha256 abaixo, que é só uma reserva: não precisa mudar a cada release.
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
