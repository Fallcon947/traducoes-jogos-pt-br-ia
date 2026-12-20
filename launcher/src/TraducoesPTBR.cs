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

public class Launcher : Form {
    TableLayoutPanel inicio, telaJogo;
    FlowLayoutPanel grade;
    PainelDesenho iconeJogo;
    TextBox folder;
    Label status, statusInicio, titulo, subtitle, details, footer;
    BarraProgresso progress;
    BotaoPlano voltar, browse, apply, restore, help, updates;
    string enderecoAtualizacao;
    EntradaLauncher launcherNovo;   // launcher mais novo no catálogo (o botão Atualizações vira "Atualizar para v...")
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
        Shown += async (s, e) => { await System.Threading.Tasks.Task.Run(() => DetectarTudo()); };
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
            ResultadoAtualizacao resultado = null; EntradaLauncher nova = launcherNovo;
            if (nova == null)
                await Run((path, avisar) => {
                    Catalogos.Atualizar(); nova = AutoAtualizacao.Disponivel();
                    if (nova != null) return "Launcher v" + nova.versao + " disponível.";
                    resultado = Atualizacoes.Consultar(); return resultado.Mensagem;
                }, statusInicio);
            if (nova != null) { await AtualizarLauncher(nova); return; }
            if (resultado != null && resultado.Disponivel) { enderecoAtualizacao = resultado.Endereco; updates.Text = "Ver lançamento"; }
        };
        rodape.Controls.Add(statusInicio, 0, 0); rodape.Controls.Add(updates, 1, 0);
        inicio.Controls.Add(rodape, 0, 2);
    }

    // ---- tela de um jogo: pasta, situação, ações (o mesmo layout para todos os jogos)
    void MontarTelaJogo() {
        telaJogo = new TableLayoutPanel { Dock = DockStyle.Fill, BackColor = Visual.Fundo, Padding = new Padding(44, 24, 44, 20), ColumnCount = 1 };
        int[] alturas = { 46, 128, 28, 42, -1, 60, 76, 30 };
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
            var c = cartoes.FirstOrDefault(x => x.Jogo == atual);
            float lado = Math.Min(iconeJogo.Width, iconeJogo.Height);
            Visual.Icone(e.Graphics, ic ?? (c != null ? c.IconeCinza : null), atual, new RectangleF(0, (iconeJogo.Height - lado) / 2, lado, lado), ic == null);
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

        // Linha de baixo: a barra de progresso (só durante uma operação) e o status.
        var baixo = new TableLayoutPanel { Dock = DockStyle.Fill, BackColor = Visual.Fundo, ColumnCount = 1, RowCount = 2 };
        baixo.RowStyles.Add(new RowStyle(SizeType.AutoSize)); baixo.RowStyles.Add(new RowStyle(SizeType.Percent, 100));
        progress = new BarraProgresso { Dock = DockStyle.Top, Visible = false, Margin = new Padding(0, 8, 0, 2) };
        status = new Label { Dock = DockStyle.Fill, ForeColor = Visual.TextoFraco, BackColor = Visual.Fundo, Padding = new Padding(0, 6, 0, 0) };
        baixo.Controls.Add(progress, 0, 0); baixo.Controls.Add(status, 0, 1);
        telaJogo.Controls.Add(baixo, 0, 6);

        footer = new Label { Dock = DockStyle.Fill, ForeColor = Visual.TextoFraco, BackColor = Visual.Fundo, Font = new Font("Segoe UI", 9f), TextAlign = ContentAlignment.MiddleLeft };
        telaJogo.Controls.Add(footer, 0, 7);

        folder.TextChanged += (s, e) => { if (atual != null && !busy) { pastas[atual.Id] = folder.Text; AtualizarSituacao(); } };
        apply.Click += async (s, e) => {
            var j = atual;
            await Run((path, avisar) => { Installer.Preparar(j, Pacotes.Garantir(j, path, avisar)); return Installer.Apply(path, avisar); }, status);
            AtualizarSituacao();
        };
        // Restaurar original: o mesmo que a antiga opção "Original do jogo" (restaura se houver backup; senão, confere os originais).
        restore.Click += async (s, e) => {
            var j = atual;
            // Com a tradução aplicada, pede confirmação antes de tirar a tradução do jogo.
            Installer.Preparar(j, null);
            bool aplicada = false; try { aplicada = Installer.Instalado(folder.Text); } catch { }
            if (aplicada && MessageBox.Show(this, Textos.ConfirmarRestauracao(j), j.Nome + " · Restaurar original",
                                            MessageBoxButtons.YesNo, MessageBoxIcon.Question, MessageBoxDefaultButton.Button2) != DialogResult.Yes) return;
            await Run((path, avisar) => RestoreOrVerify(j, path, avisar), status);
            AtualizarSituacao();
        };
        help.Click += (s, e) => MessageBox.Show(this, Textos.Ajuda(atual), atual.Nome + " · Primeiros passos", MessageBoxButtons.OK, MessageBoxIcon.Information);
    }

    // Pasta, ícone, versão instalada e compatibilidade de cada jogo (só lê registro e disco). Roda fora da thread da interface;
    // cada cartão deixa o ícone em preto e branco com o anel de carregamento assim que o seu jogo termina. Achada a pasta,
    // o ícone fica colorido; senão, continua em preto e branco.
    // Pergunta, baixa e troca o exe pelo launcher novo do catálogo; sem permissão na pasta, abre a página do release.
    async System.Threading.Tasks.Task AtualizarLauncher(EntradaLauncher nova) {
        if (MessageBox.Show(this, Textos.ConfirmarAtualizacao(nova.versao), "Atualizar o launcher",
                            MessageBoxButtons.YesNo, MessageBoxIcon.Question, MessageBoxDefaultButton.Button1) != DialogResult.Yes) return;
        bool trocado = false, semPermissao = false;
        await Run((path, avisar) => {
            try { string r = AutoAtualizacao.Instalar(nova, avisar); trocado = true; return r; }
            catch (SemPermissao) { semPermissao = true; throw; }
        }, statusInicio);
        if (trocado) {
            if (AutoAtualizacao.Reabrir()) { Close(); return; }
            statusInicio.Text = "Launcher atualizado para a v" + nova.versao + ". Feche e abra de novo para usar a versão nova.";
        } else if (semPermissao) {
            launcherNovo = null; enderecoAtualizacao = AutoAtualizacao.Pagina(nova); updates.Text = "Ver lançamento";
        }
    }

    void DetectarTudo() {
        Catalogos.Atualizar();   // sem conexão, vale o último catálogo guardado (ou só os pacotes locais)
        var nova = AutoAtualizacao.Disponivel();
        if (nova != null) NaInterface(() => {
            if (enderecoAtualizacao != null) return;
            launcherNovo = nova; updates.Text = "Atualizar para v" + nova.versao;
            if (!busy) statusInicio.Text = "Launcher v" + nova.versao + " disponível: clique em Atualizar para v" + nova.versao + ".";
        });
        foreach (var c in cartoes) {
            var j = c.Jogo;
            string pasta = Deteccao.Pasta(j);
            Image ic = string.IsNullOrEmpty(pasta) ? null : Icones.Carregar(j, pasta);
            var sit = Situacao.Avaliar(j, pasta);
            lock (pastas) { if (!pastas.ContainsKey(j.Id)) pastas[j.Id] = pasta; icones[j.Id] = ic; situacoes[j.Id] = sit; }
            var cartao = c;
            NaInterface(() => { cartao.Icone = ic; cartao.Estado = sit.Cartao(j); cartao.CorEstado = sit.Cor; cartao.Procurando = false; });
        }
    }

    void NaInterface(Action a) {
        if (IsDisposed) return;
        if (InvokeRequired) BeginInvoke(a); else a();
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
    static string RestoreOrVerify(Jogo j, string path, Action<string, int> avisar) {
        Installer.Preparar(j, null);
        if (Installer.Instalado(path)) return Installer.Restore(path, avisar);
        var p = Pacotes.Escolher(j, j.VersaoInstalada == null ? null : j.VersaoInstalada(path));
        if (p == null || !p.Baixado) return "A tradução não está aplicada nesta pasta: o jogo já está com os arquivos originais.";
        Installer.Preparar(j, p); Installer.Verify(path, avisar, 0, 100);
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
        Habilitar(false); progress.Valor = -1; progress.Visible = alvo == status;
        alvo.Text = "Conferindo recursos e preparando a operação...";
        Action<string, int> avisar = (texto, pct) => BeginInvoke((Action)(() => {
            alvo.Text = texto; progress.Valor = pct;
        }));
        try { string r = await System.Threading.Tasks.Task.Run(() => action(selected, avisar)); alvo.Text = r; }
        catch (Exception e) { alvo.Text = "Operação interrompida: " + e.Message; }
        finally { busy = false; progress.Visible = false; progress.Valor = -1; Habilitar(true); }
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
        AutoAtualizacao.LimparSobras();   // TraducoesPTBR.exe.old de uma atualização anterior
        // --atualizar-launcher <saida>: baixa e troca o exe pelo launcher mais novo do catálogo, sem abrir a janela.
        if (args.Length == 2 && args[0] == "--atualizar-launcher") {
            try {
                Catalogos.Atualizar(); var nova = AutoAtualizacao.Disponivel();
                File.WriteAllText(args[1], nova == null ? "Nenhuma versão mais recente no catálogo." : AutoAtualizacao.Instalar(nova, null), Encoding.UTF8); return 0;
            } catch (Exception erro) { File.WriteAllText(args[1], erro.Message, Encoding.UTF8); return 1; }
        }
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
        // --preview: grava launcher-procurando.png (antes de achar as pastas), launcher-inicio.png e um launcher-jogo-<id>.png
    // por jogo ao lado do exe (sem aplicar nada).
        if (args.Length == 1 && args[0] == "--preview") {
            using (var window = new Launcher()) {
                window.Show(); Application.DoEvents();
                SavePreview(window, "procurando");
                window.DetectarTudo(); Application.DoEvents();
                SavePreview(window, "inicio");
                foreach (var c in window.cartoes.ToList()) { window.AbrirJogo(c.Jogo); SavePreview(window, "jogo-" + c.Jogo.Id); }
                window.Close();
            }
            return 0;
        }
        Application.Run(new Launcher()); return 0;
    }
}
