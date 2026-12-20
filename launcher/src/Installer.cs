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

// Progresso de uma etapa da aplicação, pelo tamanho dos arquivos: leva de "inicio" a "fim" (%) quando todos passam.
class Etapa {
    readonly Action<string, int> avisar; readonly string texto; readonly int inicio, fim; readonly long total; long feito; int ultimo = -1;
    public Etapa(Action<string, int> avisar, string texto, int inicio, int fim, IEnumerable<Entry> arquivos)
        : this(avisar, texto, inicio, fim, arquivos.Sum(f => Math.Max(1, f.size))) { }
    public Etapa(Action<string, int> avisar, string texto, int inicio, int fim, long total) {
        this.avisar = avisar; this.texto = texto; this.inicio = inicio; this.fim = fim;
        this.total = Math.Max(1, total);
        Avancar(0);
    }
    public void Avancar(Entry f) { Avancar(Math.Max(1, f.size)); }
    public void Avancar(long n) {
        if (avisar == null) return;
        feito += n;
        int pct = inicio + (int)((fim - inicio) * Math.Min(1.0, (double)feito / total));
        if (pct != ultimo) { ultimo = pct; avisar(texto, pct); }
    }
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
    public static string Verify(string path) { return Verify(path, null, 0, 100); }
    public static string Verify(string path, Action<string, int> avisar, int inicio, int fim) {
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
        var etapa = new Etapa(avisar, "Conferindo os arquivos do jogo e do pacote...", inicio, fim, m.files);
        foreach (var f in m.files) {
            etapa.Avancar(f);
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
                    // Trechos: reaplica sobre o mesmo original; com outros trechos, o backup é refeito a partir do original.
                    if (f.ranges == null || !SameRanges(b.ranges, f.ranges) || b.sha256 != f.baseline_sha256) {
                        string atual = f.ranges != null && b.existed ? Hash(dst) : null;
                        // O jogo atualizou e trocou o arquivo pelo original novo que este pacote espera: o backup será refeito.
                        if (atual != null && atual == f.baseline_sha256) { updateNeeded = true; continue; }
                        // Outra versão da tradução, aplicada por este launcher sobre o mesmo original: os trechos antigos
                        // voltam do backup e o backup é refeito com os trechos desta versão.
                        if (atual != null && b.ranges != null && atual == b.patched_sha256 && b.sha256 == f.baseline_sha256) {
                            if (!BackupOk(Path.Combine(root, BackupName), b)) throw new Exception("Backup ausente ou corrompido: " + f.path);
                            updateNeeded = true; continue;
                        }
                        throw new Exception("Esta versão do pacote grava outros trechos. Use Restaurar tudo antes de aplicar: " + f.path);
                    }
                    if (!BackupOk(Path.Combine(root, BackupName), b)) throw new Exception("Backup ausente ou corrompido: " + f.path);
                    string cur = Hash(dst);
                    // Aceita o original e a tradução gravada antes por este launcher (outra versão, nos mesmos trechos).
                    if (cur != f.patched_sha256 && cur != f.baseline_sha256 && cur != b.patched_sha256) throw new Exception("Arquivo instalado foi alterado. Restaure o original antes de reaplicar: " + f.path);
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
                // Outra versão da tradução, gravada por este launcher (diário) sobre o original que este pacote espera.
                if (current == b.patched_sha256 && (!b.existed || b.sha256 == f.baseline_sha256)) previous = true;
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
        // Arquivos que saíram do pacote: os que ainda têm a tradução antiga voltam ao original pelo backup.
        if (journal != null) foreach (var b in Orfaos(m, journal)) {
            updateNeeded = true;
            if (OrfaoTraduzido(root, b) && !BackupOk(Path.Combine(root, BackupName), b)) throw new Exception("Backup ausente ou corrompido: " + b.path);
        }
        return journal != null ? (updateNeeded ? "Instalação compatível. Os recursos serão atualizados ou repostos, preservando o backup original." : "PT-BR já instalado. Arquivos e backup conferidos.") : "Compatível: índices, originais e pacote conferidos. Pronto para aplicar.";
    }
    public static string Apply(string path) { return Apply(path, null); }
    // avisar(texto, porcentagem): conferência 0-40%, backup dos originais 40-60%, gravação 60-100%.
    public static string Apply(string path, Action<string, int> avisar) {
        Closed(); string root = Root(path); string status = Verify(root, avisar, 0, 40);
        Manifest m = Load();
        bool upgrading = File.Exists(JournalPath(root));
        if (upgrading && Orfaos(m, ReadJournal(root)).Count == 0 && m.files.All(f => File.Exists(Safe(root,f.path)) && Hash(Safe(root,f.path)) == f.patched_sha256)) return status;
        string backupRoot = Path.Combine(root, BackupName);
        if (!upgrading && Directory.Exists(backupRoot) && Directory.EnumerateFileSystemEntries(backupRoot).Any()) throw new Exception("A pasta de backup já contém arquivos sem registro. Preserve-a antes de continuar.");
        var j = upgrading ? ReadJournal(root) : new Journal { root = root };
        var registered = j.files.ToDictionary(x => x.path,StringComparer.OrdinalIgnoreCase);
        // Conclui e confere todos os backups antes de substituir arquivos do jogo.
        var backup = new Etapa(avisar, "Guardando o backup dos arquivos originais...", 40, 60, m.files);
        foreach (var f in m.files) {
            backup.Avancar(f);
            BackupEntry previousBackup;
            if (registered.TryGetValue(f.path,out previousBackup)) {
                if (f.ranges != null) {
                    if (previousBackup.sha256 != f.baseline_sha256 || !SameRanges(previousBackup.ranges, f.ranges)) {
                        // O jogo trocou o arquivo pelo original novo (Verify conferiu o hash): refaz o backup dos trechos a partir dele.
                        string arq = Safe(root, f.path);
                        // Ou está nele outra versão da tradução, com outros trechos: os trechos antigos voltam do backup antes.
                        if (previousBackup.existed && previousBackup.sha256 == f.baseline_sha256 && previousBackup.ranges != null && Hash(arq) == previousBackup.patched_sha256)
                            RestoreOne(backupRoot, root, previousBackup);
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
        var gravacao = new Etapa(avisar, "Aplicando a tradução...", 60, 100, m.files);
        var orfaos = upgrading ? Orfaos(m, j) : new List<BackupEntry>();
        try {
            // Arquivos que esta versão não traduz mais: a tradução antiga sai (o original volta) e eles saem do diário.
            foreach (var b in orfaos) if (OrfaoTraduzido(root, b)) RestoreOne(backupRoot, root, b);
            if (orfaos.Count > 0) { j.files.RemoveAll(orfaos.Contains); SaveJournal(root, j); }
            foreach (var f in m.files) {
                gravacao.Avancar(f);
                string dst=Safe(root,f.path); Directory.CreateDirectory(Path.GetDirectoryName(dst));
                if (f.ranges != null) { foreach (var r in f.ranges) WriteRange(dst, r.offset, File.ReadAllBytes(Safe(Path.Combine(Pacote,"payload"),r.blob))); }
                else File.Copy(Safe(Path.Combine(Pacote,"payload"),f.blob ?? f.path),dst,true);
                if (Hash(dst)!=f.patched_sha256) throw new Exception("Falha ao conferir arquivo aplicado: " + f.path);
            }
            j.complete=true; SaveJournal(root,j);
            foreach (var b in orfaos) ApagarBackup(backupRoot, b);
        } catch (Exception e) {
            try { RestoreFiles(root,j,false); } catch (Exception rollback) { throw new Exception(e.Message + "\r\nA restauração automática não terminou: " + rollback.Message + "\r\nO backup foi preservado. Use Restaurar tudo."); }
            throw new Exception("A aplicação falhou e os originais foram restaurados. " + e.Message);
        }
        return Textos.Aplicado(Atual);
    }
    // Arquivo que o jogo substituiu ou apagou depois da instalação (não é mais o traduzido nem o original registrado):
    // a tradução já não está nele e o backup é de uma versão antiga do jogo. Fica como está, sem restaurar. Repor um
    // arquivo apagado deixaria no jogo uma cópia antiga que ele não usa mais (ex.: bundles que a 7.0.0 tirou de
    // document/matrix do PGR); se o jogo ainda precisar dele, ele mesmo baixa de novo.
    static bool AtualizadoPeloJogo(string root, BackupEntry b) {
        string dst = Safe(root, b.path);
        if (!File.Exists(dst)) return b.existed && !Directory.Exists(dst);
        string atual = Hash(dst);
        return atual != b.patched_sha256 && (!b.existed || atual != b.sha256);
    }
    // Arquivos do diário que este pacote não grava mais (nem usa como referência): saíram da tradução.
    static List<BackupEntry> Orfaos(Manifest m, Journal j) {
        var usados = new HashSet<string>(m.files.Select(f => f.path), StringComparer.OrdinalIgnoreCase);
        foreach (var f in m.files) if (f.source != null) usados.Add(f.source);
        return j.files.Where(b => !usados.Contains(b.path)).ToList();
    }
    // O órfão ainda tem a tradução antiga gravada por este launcher: volta ao original ao aplicar por cima.
    static bool OrfaoTraduzido(string root, BackupEntry b) { string d = Safe(root, b.path); return File.Exists(d) && Hash(d) == b.patched_sha256; }
    static void ApagarBackup(string backupRoot, BackupEntry b) {
        try {
            if (b.ranges == null) { string s = SavedPath(backupRoot, b.path); if (File.Exists(s)) File.Delete(s); }
            else foreach (var r in b.ranges) { string s = SavedRange(backupRoot, b.path, r); if (File.Exists(s)) File.Delete(s); }
        } catch { }
    }
    // Peso de um arquivo no progresso da restauração: o tamanho dele no jogo (é o que se confere e regrava).
    static long Peso(string root, BackupEntry b) { try { var f = new FileInfo(Safe(root, b.path)); return Math.Max(1, f.Exists ? f.Length : 1); } catch { return 1; } }
    // Restaura e devolve quantos arquivos voltaram ao original e quantos o jogo já tinha trocado (ficam como estão).
    static int[] RestoreFiles(string root, Journal j, bool protectChanges, Action<string, int> avisar = null) {
        CheckJournalRoot(root,j);
        string backupRoot=Path.Combine(root,BackupName);
        var restaurar = new List<BackupEntry>(); int pulados = 0;
        var pesos = j.files.ToDictionary(b => b, b => Peso(root, b));
        var conferencia = new Etapa(avisar, "Conferindo o backup dos arquivos originais...", 0, 40, pesos.Values.Sum());
        foreach (var b in j.files) {
            conferencia.Avancar(pesos[b]);
            if (AtualizadoPeloJogo(root, b)) { pulados++; continue; }
            if (!BackupOk(backupRoot,b)) throw new Exception("Backup ausente ou alterado: " + b.path);
            string dst=Safe(root,b.path);
            if (protectChanges && File.Exists(dst)) {
                string actual=Hash(dst);
                if (actual!=b.patched_sha256 && (!b.existed || actual!=b.sha256)) throw new Exception("O jogo atualizou ou o arquivo mudou após a instalação. O backup foi preservado; não vou sobrescrever: " + b.path);
            }
            restaurar.Add(b);
        }
        j.complete=false;SaveJournal(root,j);
        var gravacao = new Etapa(avisar, "Restaurando os arquivos originais...", 40, 100, restaurar.Sum(b => pesos[b]));
        foreach (var b in restaurar) { gravacao.Avancar(pesos[b]); RestoreOne(backupRoot,root,b); }
        string archive=Path.Combine(root,BackupName+"-restaurado-"+DateTime.Now.ToString("yyyyMMdd-HHmmss-fff"));
        Directory.Move(backupRoot,archive);
        return new[] { restaurar.Count, pulados };
    }
    // Depois de uma restauração bem-sucedida, os backups de restaurações anteriores (originais de versões antigas
    // do jogo) não servem mais: fica só o mais recente. Devolve os bytes liberados; falhas são ignoradas.
    static long LimparRestaurados(string root) {
        string prefixo = BackupName + "-restaurado-";
        var antigos = Directory.GetDirectories(root, prefixo + "*").Select(d => new DirectoryInfo(d))
            .Where(d => (d.Attributes & FileAttributes.ReparsePoint) == 0)
            .OrderByDescending(d => d.Name, StringComparer.Ordinal).Skip(1).ToList();
        long liberados = 0;
        foreach (var d in antigos) {
            try {
                long tam = d.EnumerateFiles("*", SearchOption.AllDirectories).Sum(f => f.Length);
                d.Delete(true); liberados += tam;
            } catch { }
        }
        return liberados;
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
    public static string Restore(string path) { return Restore(path, null); }
    public static string Restore(string path, Action<string, int> avisar) {
        Closed();string root=Root(path);
        if (!File.Exists(JournalPath(root))) throw new Exception("Nenhuma instalação deste pacote foi encontrada nesta pasta.");
        Journal j=ReadJournal(root);
        int[] n = RestoreFiles(root,j,true,avisar);
        long liberados = LimparRestaurados(root);
        return Textos.Restaurado(Atual, n[0], n[1], liberados);
    }
}
