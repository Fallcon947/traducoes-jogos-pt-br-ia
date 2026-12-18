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

// Ícone de cada jogo. Enquanto procura a pasta (e se não a achar), o cartão mostra em preto e branco o
// <Pasta>/icone.png do pacote; achada a pasta, mostra colorido o ícone do executável do jogo (ou o icone.png).
// Sem nenhum dos dois, a tela desenha as iniciais do jogo (o repositório não leva arte dos jogos).
public static class Icones {
    [DllImport("user32.dll", CharSet = CharSet.Unicode)]
    static extern int PrivateExtractIcons(string arquivo, int indice, int cx, int cy, IntPtr[] icones, int[] ids, int quantidade, int flags);
    [DllImport("user32.dll")] static extern bool DestroyIcon(IntPtr icone);

    // Ícone colorido do jogo achado: o do executável na pasta do jogo; sem ele, o icone.png do pacote.
    public static Image Carregar(Jogo jogo, string pastaJogo) {
        return DaPasta(jogo, pastaJogo) ?? DoPacote(jogo);
    }

    public static Image DoPacote(Jogo jogo) {
        try {
            string png = Path.Combine(jogo.Base, "icone.png");
            if (File.Exists(png)) using (var s = Image.FromFile(png)) return new Bitmap(s);
        } catch { }
        return null;
    }

    // Cópia em tons de cinza (luminância), com a transparência do original.
    public static Image Cinza(Image img) {
        if (img == null) return null;
        var bmp = new Bitmap(img.Width, img.Height);
        var m = new System.Drawing.Imaging.ColorMatrix(new[] {
            new[] { 0.299f, 0.299f, 0.299f, 0, 0 }, new[] { 0.587f, 0.587f, 0.587f, 0, 0 }, new[] { 0.114f, 0.114f, 0.114f, 0, 0 },
            new[] { 0f, 0, 0, 1, 0 }, new[] { 0f, 0, 0, 0, 1 } });
        using (var g = Graphics.FromImage(bmp)) using (var a = new System.Drawing.Imaging.ImageAttributes()) {
            a.SetColorMatrix(m);
            g.DrawImage(img, new Rectangle(0, 0, img.Width, img.Height), 0, 0, img.Width, img.Height, GraphicsUnit.Pixel, a);
        }
        return bmp;
    }

    static Image DaPasta(Jogo jogo, string pastaJogo) {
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

    // cinza: jogo ainda não achado (as iniciais saem em cinza; o ícone já vem em cinza de Icones.Cinza).
    public static void Icone(Graphics g, Image icone, Jogo jogo, RectangleF r, bool cinza = false) {
        g.SmoothingMode = SmoothingMode.AntiAlias; g.InterpolationMode = InterpolationMode.HighQualityBicubic;
        if (icone != null) { g.DrawImage(icone, r); return; }
        Color cor = cinza ? Color.FromArgb(120, 126, 138) : Destaque;
        using (var p = Arredondado(r, r.Width * 0.22f))
        using (var b = new LinearGradientBrush(r, ControlPaint.Light(cor, 0.15f), ControlPaint.Dark(cor, 0.2f), 45f)) g.FillPath(b, p);
        using (var f = new Font("Segoe UI Semibold", r.Height * 0.34f, GraphicsUnit.Pixel))
        using (var fmt = new StringFormat { Alignment = StringAlignment.Center, LineAlignment = StringAlignment.Center })
            g.DrawString(Iniciais(jogo.Nome), f, Brushes.White, r, fmt);
    }

    // Anel de carregamento no centro de r, sobre um disco escuro: um arco que gira (angulo em graus).
    public static void Carregando(Graphics g, RectangleF r, float angulo) {
        g.SmoothingMode = SmoothingMode.AntiAlias;
        float lado = Math.Min(r.Width, r.Height) * 0.46f, espessura = Math.Max(3f, lado * 0.09f);
        var disco = new RectangleF(r.X + (r.Width - lado) / 2, r.Y + (r.Height - lado) / 2, lado, lado);
        using (var b = new SolidBrush(Color.FromArgb(170, Fundo))) g.FillEllipse(b, disco);
        disco.Inflate(-lado * 0.2f, -lado * 0.2f);
        using (var trilho = new Pen(Color.FromArgb(70, 255, 255, 255), espessura)) g.DrawEllipse(trilho, disco);
        using (var arco = new Pen(DestaqueSobre, espessura) { StartCap = LineCap.Round, EndCap = LineCap.Round })
            g.DrawArc(arco, disco, angulo, 100);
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

// Barra de progresso com pintura própria: trilho escuro, preenchimento na cor de destaque e a porcentagem no meio.
// Valor de 0 a 100; -1 (indeterminado) mostra um trecho que corre pela barra, sem porcentagem.
public class BarraProgresso : Control {
    int valor = -1; float fase;
    readonly Timer relogio = new Timer { Interval = 30 };

    public BarraProgresso() {
        SetStyle(ControlStyles.UserPaint | ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer | ControlStyles.ResizeRedraw, true);
        BackColor = Visual.Fundo; Height = 26; Font = new Font("Segoe UI Semibold", 9.5f);
        AccessibleRole = AccessibleRole.ProgressBar;
        relogio.Tick += (s, e) => { fase = (fase + 0.015f) % 1.35f; Invalidate(); };
    }

    public int Valor {
        get { return valor; }
        set {
            valor = value < 0 ? -1 : Math.Min(100, value);
            AccessibleName = valor < 0 ? "Em andamento" : valor + "%";
            Animar(); Invalidate();
        }
    }

    void Animar() { relogio.Enabled = Visible && valor < 0; }
    protected override void OnVisibleChanged(EventArgs e) { Animar(); base.OnVisibleChanged(e); }
    protected override void Dispose(bool disposing) { if (disposing) relogio.Dispose(); base.Dispose(disposing); }

    protected override void OnPaint(PaintEventArgs e) {
        var g = e.Graphics; g.SmoothingMode = SmoothingMode.AntiAlias;
        var r = new RectangleF(0.5f, 0.5f, Width - 1.5f, Height - 1.5f);
        float raio = Math.Min(8f, r.Height / 2);
        using (var trilho = Visual.Arredondado(r, raio)) {
            using (var b = new SolidBrush(Visual.Cartao)) g.FillPath(b, trilho);
            var antes = g.Clip; g.SetClip(trilho, CombineMode.Intersect);
            RectangleF cheio = valor < 0
                ? new RectangleF(r.X + (fase - 0.35f) * r.Width, r.Y, r.Width * 0.35f, r.Height)
                : new RectangleF(r.X, r.Y, r.Width * valor / 100f, r.Height);
            if (cheio.Width > 0)
                using (var b = new LinearGradientBrush(new RectangleF(r.X, r.Y, r.Width, r.Height), Visual.DestaqueSobre, Visual.Destaque, 0f)) g.FillRectangle(b, cheio);
            g.Clip = antes;
            using (var pen = new Pen(Visual.Borda)) g.DrawPath(pen, trilho);
        }
        if (valor >= 0)
            TextRenderer.DrawText(g, valor + "%", Font, ClientRectangle, Color.White,
                TextFormatFlags.HorizontalCenter | TextFormatFlags.VerticalCenter | TextFormatFlags.SingleLine);
    }
}

// Painel com pintura própria e sem cintilação.
public class PainelDesenho : Panel {
    public PainelDesenho() { DoubleBuffered = true; ResizeRedraw = true; }
}

// Cartão clicável de um jogo na tela inicial.
// Enquanto procura a pasta, mostra o ícone em preto e branco com um anel de carregamento; achada a pasta,
// o ícone colorido (Icone). Sem pasta, fica o preto e branco.
public class CartaoJogo : Control {
    public readonly Jogo Jogo;
    public Image Icone;                   // colorido, da pasta do jogo; null enquanto não acha
    public readonly Image IconeCinza;     // icone.png do pacote em tons de cinza
    public string Estado = "Procurando a pasta do jogo...";
    public Color CorEstado = Visual.TextoFraco;
    bool sobre, procurando = true;
    float giro;
    readonly Timer relogio = new Timer { Interval = 30 };

    public bool Procurando {
        get { return procurando; }
        set { procurando = value; relogio.Enabled = value; Invalidate(); }
    }

    public CartaoJogo(Jogo jogo) {
        Jogo = jogo;
        using (var original = Icones.DoPacote(jogo)) IconeCinza = Icones.Cinza(original);
        relogio.Tick += (s, e) => { giro = (giro + 9) % 360; Invalidate(new Rectangle((Width - 112) / 2, 28, 112, 112)); };
        relogio.Enabled = true;
        SetStyle(ControlStyles.UserPaint | ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer |
                 ControlStyles.ResizeRedraw | ControlStyles.Selectable, true);
        BackColor = Visual.Fundo; Size = new Size(230, 282); Margin = new Padding(0, 0, 24, 24);
        Cursor = Cursors.Hand; TabStop = true; AccessibleName = jogo.Nome; AccessibleRole = AccessibleRole.PushButton;
    }

    protected override void Dispose(bool disposing) {
        if (disposing) { relogio.Dispose(); if (IconeCinza != null) IconeCinza.Dispose(); }
        base.Dispose(disposing);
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
        var ri = new RectangleF((Width - lado) / 2, 30, lado, lado);
        bool achado = !procurando && Icone != null;
        Visual.Icone(g, achado ? Icone : IconeCinza, Jogo, ri, !achado);
        if (procurando) Visual.Carregando(g, ri, giro);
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
