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

// Ícone de cada jogo: <Pasta>/icone.png, se houver; senão, o do executável do jogo instalado.
// Sem nenhum dos dois, a tela desenha as iniciais do jogo (o repositório não leva arte dos jogos).
public static class Icones {
    [DllImport("user32.dll", CharSet = CharSet.Unicode)]
    static extern int PrivateExtractIcons(string arquivo, int indice, int cx, int cy, IntPtr[] icones, int[] ids, int quantidade, int flags);
    [DllImport("user32.dll")] static extern bool DestroyIcon(IntPtr icone);

    public static Image Carregar(Jogo jogo, string pastaJogo) {
        try {
            string png = Path.Combine(jogo.Base, "icone.png");
            if (File.Exists(png)) using (var s = Image.FromFile(png)) return new Bitmap(s);
        } catch { }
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

    public static void Icone(Graphics g, Image icone, Jogo jogo, RectangleF r) {
        g.SmoothingMode = SmoothingMode.AntiAlias; g.InterpolationMode = InterpolationMode.HighQualityBicubic;
        if (icone != null) { g.DrawImage(icone, r); return; }
        using (var p = Arredondado(r, r.Width * 0.22f))
        using (var b = new LinearGradientBrush(r, ControlPaint.Light(Destaque, 0.15f), ControlPaint.Dark(Destaque, 0.2f), 45f)) g.FillPath(b, p);
        using (var f = new Font("Segoe UI Semibold", r.Height * 0.34f, GraphicsUnit.Pixel))
        using (var fmt = new StringFormat { Alignment = StringAlignment.Center, LineAlignment = StringAlignment.Center })
            g.DrawString(Iniciais(jogo.Nome), f, Brushes.White, r, fmt);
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
public class CartaoJogo : Control {
    public readonly Jogo Jogo;
    public Image Icone;
    public string Estado = "Procurando a pasta do jogo...";
    public Color CorEstado = Visual.TextoFraco;
    bool sobre;

    public CartaoJogo(Jogo jogo) {
        Jogo = jogo;
        SetStyle(ControlStyles.UserPaint | ControlStyles.AllPaintingInWmPaint | ControlStyles.OptimizedDoubleBuffer |
                 ControlStyles.ResizeRedraw | ControlStyles.Selectable, true);
        BackColor = Visual.Fundo; Size = new Size(230, 282); Margin = new Padding(0, 0, 24, 24);
        Cursor = Cursors.Hand; TabStop = true; AccessibleName = jogo.Nome; AccessibleRole = AccessibleRole.PushButton;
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
        Visual.Icone(g, Icone, Jogo, new RectangleF((Width - lado) / 2, 30, lado, lado));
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
