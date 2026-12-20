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

public class Situacao {
    public Compatibilidade Estado;
    public string Instalada, Feita, Traducao, AtualizadaEm;   // AtualizadaEm: data da última atualização da tradução (aaaa-mm-dd)
    public bool Aplicada, IndicesMudaram;
    public Pacote Pacote;                  // pacote escolhido para a versão instalada (null: nenhum conhecido)

    public static Situacao Avaliar(Jogo j, string pasta) {
        var s = new Situacao();
        bool temPasta = !string.IsNullOrEmpty(pasta) && File.Exists(Path.Combine(pasta, j.Exe));
        if (temPasta) {
            s.Instalada = j.VersaoInstalada == null ? null : j.VersaoInstalada(pasta);
            try { s.Aplicada = File.Exists(Path.Combine(pasta, j.BackupName, "journal.json")); } catch { }
        }
        s.Pacote = Pacotes.Escolher(j, s.Instalada);
        var info = j.Info;
        s.Feita = s.Pacote != null ? s.Pacote.JogoVersao : info.jogo;
        s.Traducao = (s.Pacote != null ? s.Pacote.Traducao : info.traducao) ?? "?";
        s.AtualizadaEm = s.Pacote != null ? s.Pacote.AtualizadoEm : info.atualizado_em;
        if (s.Pacote == null) s.Estado = Compatibilidade.SemPacote;
        else if (!temPasta) s.Estado = Compatibilidade.SemPasta;
        else if (string.IsNullOrEmpty(s.Instalada) || string.IsNullOrEmpty(s.Feita)) s.Estado = Compatibilidade.Desconhecida;
        else if (!String.Equals(s.Instalada, s.Feita, StringComparison.OrdinalIgnoreCase)) s.Estado = Compatibilidade.Incompativel;
        else {
            // Mesma versão, mas recursos atualizados depois (hotfix) mudam os índices conferidos pelo pacote.
            s.IndicesMudaram = !Installer.IndicesConferem(pasta, s.Pacote.Indices);
            s.Estado = s.IndicesMudaram ? Compatibilidade.Incompativel : Compatibilidade.Compativel;
        }
        return s;
    }

    // Linhas do cartão da tela inicial: a situação, o detalhe e, se houver, a data da última atualização da tradução.
    public string Cartao(Jogo j) {
        string data = Pacote != null || Traducao != "?" ? Textos.Data(AtualizadaEm, "\nAtualizada em ", "") : "";
        return Situacao2(j) + data;
    }
    string Situacao2(Jogo j) {
        switch (Estado) {
            case Compatibilidade.SemPacote:
                return "Tradução em desenvolvimento\n" + (Traducao != "?" ? "v" + Traducao + " · " : "") + (Instalada != null ? "jogo instalado: " + Instalada : "ainda sem pacote");
            case Compatibilidade.SemPasta: return "Pasta do jogo não encontrada\nclique para escolher";
            case Compatibilidade.Desconhecida: return "Versão do jogo não identificada\ntradução v" + Traducao + " feita para " + (Feita ?? "?");
            case Compatibilidade.Compativel:
                return (Aplicada ? "PT-BR v" + Traducao + " instalado" : "Pronto para aplicar") + "\nJogo " + Instalada + " · compatível";
            default:
                return IndicesMudaram ? "Recursos do jogo atualizados\naguarde uma nova versão da tradução"
                                      : "Jogo " + Instalada + " · tradução feita para " + Feita + "\naguarde uma nova versão da tradução";
        }
    }

    // Uma linha para a tela do jogo.
    public string Linha() {
        switch (Estado) {
            case Compatibilidade.SemPacote: return "A tradução deste jogo ainda não está incluída neste pacote." + (Instalada != null ? " Jogo instalado: " + Instalada + "." : "");
            case Compatibilidade.SemPasta: return "Selecione a pasta do jogo para conferir a versão instalada.";
            case Compatibilidade.Desconhecida: return "Não foi possível ler a versão do jogo instalado. A tradução foi feita para " + (Feita ?? "?") + ".";
            case Compatibilidade.Compativel:
                return "Jogo instalado: " + Instalada + ". Compatível com esta tradução" + (Aplicada ? " (já aplicada)." : ".") + Download();
            default:
                return IndicesMudaram
                    ? "Jogo instalado: " + Instalada + ", mas os recursos foram atualizados depois da tradução. Aguarde uma nova versão da tradução."
                    : "Jogo instalado: " + Instalada + ". A tradução foi feita para " + Feita + ". Aguarde uma nova versão da tradução.";
        }
    }

    string Download() {
        if (Pacote == null || Pacote.Baixado || Pacote.Entrada == null) return "";
        return " O pacote (" + Math.Max(1, Pacote.Entrada.tamanho >> 20) + " MB) será baixado do GitHub ao aplicar.";
    }

    public Color Cor {
        get {
            return Estado == Compatibilidade.Compativel ? Visual.Ok
                 : Estado == Compatibilidade.Incompativel ? Visual.Alerta : Visual.TextoFraco;
        }
    }
}

// Textos da tela, iguais para todos os jogos (só mudam nome, plataforma e versões).
public static class Textos {
    public static string Subtitulo(Jogo j, Situacao s) {
        if (s.Pacote == null && s.Traducao == "?") return "Tradução PT-BR em desenvolvimento · cliente " + j.Plataforma;
        return "Tradução PT-BR v" + s.Traducao + Data(s.AtualizadaEm, " (atualizada em ", ")") + " · cliente " + j.Plataforma +
               " · última versão do jogo traduzida: " + (s.Feita ?? "?");
    }
    // "2026-12-08" -> "08/12/2026", entre o prefixo e o sufixo; vazio se a data faltar ou não for reconhecida.
    public static string Data(string iso, string antes, string depois) {
        DateTime d;
        if (string.IsNullOrEmpty(iso) || !DateTime.TryParseExact(iso, "yyyy-MM-dd", System.Globalization.CultureInfo.InvariantCulture,
                                                                  System.Globalization.DateTimeStyles.None, out d)) return "";
        return antes + d.ToString("dd/MM/yyyy") + depois;
    }
    public static string Detalhes(Jogo j, Situacao s) {
        string conteudo = s.Pacote != null ? s.Pacote.Conteudo : j.Info.conteudo;
        return (string.IsNullOrEmpty(conteudo) ? "" : conteudo + "\r\n\r\n") +
               "Aplicar tradução baixa o pacote se preciso, confere os arquivos do jogo, guarda os originais num backup dentro da pasta do jogo e instala o PT-BR.\r\n" +
               "Restaurar original devolve os arquivos originais pelo backup e remove o que a tradução adicionou.";
    }
    public static string Aplicado(Jogo j) {
        string v = Installer.PacoteAtual != null ? Installer.PacoteAtual.Traducao : j.Info.traducao;
        return j.Nome + ": tradução PT-BR v" + (v ?? "?") + " aplicada e conferida. Abra o jogo pela " + j.Plataforma + ", com o idioma em inglês.";
    }
    // Resultado de Restaurar original: quantos arquivos voltaram, quantos o jogo já tinha trocado e o espaço liberado.
    public static string Restaurado(Jogo j, int restaurados, int pulados, long liberados) {
        string s = j.Nome + ": originais restaurados (" + restaurados + (restaurados == 1 ? " arquivo" : " arquivos") + ").";
        if (pulados > 0) s += " " + pulados + (pulados == 1 ? " arquivo já tinha sido atualizado ou apagado" : " arquivos já tinham sido atualizados ou apagados") + " pelo jogo e " + (pulados == 1 ? "ficou" : "ficaram") + " como " + (pulados == 1 ? "está" : "estão") + ".";
        if (liberados >= 1 << 20) s += " Backups de restaurações anteriores apagados: " + (liberados >> 20) + " MB liberados.";
        return s + " O backup desta instalação foi guardado numa pasta com o sufixo \"restaurado\".";
    }
    public static string ConfirmarAtualizacao(string versao) {
        return "Há um launcher novo: v" + versao + ".\n\nAtualizar agora? O launcher baixa a versão nova, confere pelo catálogo assinado, troca o próprio arquivo e abre de novo. As traduções aplicadas nos jogos não mudam.";
    }
    public static string ConfirmarRestauracao(Jogo j) {
        return "Restaurar os arquivos originais de " + j.Nome + "?\n\nA tradução sai do jogo. Para voltar a ela, basta clicar em Aplicar tradução de novo.";
    }
    public static string Ajuda(Jogo j) {
        return "1. Atualize o jogo pela " + j.Plataforma + " e feche-o.\n" +
               "2. Confira na tela inicial se a versão instalada é compatível com a tradução.\n" +
               "3. Selecione a pasta do jogo e clique em Aplicar tradução. A verificação e o backup são automáticos.\n" +
               "4. Abra o jogo pela " + j.Plataforma + ", com o idioma em inglês.\n" +
               "5. Para voltar ao original, clique em Restaurar original.\n" +
               "6. Se o jogo atualizar, restaure o original e espere uma nova versão da tradução (botão Atualizações na tela inicial).";
    }
}
