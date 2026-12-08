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
