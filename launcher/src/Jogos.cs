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

public static class Jogos {
    public static readonly Jogo PGR = new Jogo {
        Id = "pgr", Nome = "Punishing: Gray Raven", Plataforma = "Steam", Pasta = "PGR",
        Exe = "PGR.exe", Processo = "PGR", PastaDados = "PGR_Data",
        ManifestSha256 = "09e7a98f64feb22d1dc5fa34ab2d285be1ceeb7f12e483a4c994349df15e75e4",
        BackupName = ".PGR_PTBR_Backup_v4.9",
        Candidatos = Deteccao.CandidatosPGR, VersaoInstalada = Versoes.PGR
    };
    // Chaos Zero Nightmare: o pacote (ChaosZeroNightmare\manifest.json + payload) é gerado por
    // ChaosZeroNightmare/extrator/montar.py; os testes A a D estão no AGENTS.md.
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
