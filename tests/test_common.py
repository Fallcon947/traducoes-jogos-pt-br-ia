"""Testes de common/: integridade, glossário, memória, QA comum e lotes (com um jogo de mentira).

Rode da raiz do repositório:  python -m unittest discover -s tests
Só usa a biblioteca padrão; não precisa do jogo instalado nem do .env.
"""
import io
import json
import os
import re
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest import mock

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from common import estado as E  # noqa: E402
from common import glossario as G  # noqa: E402
from common import integridade as I  # noqa: E402
from common import lotes as L  # noqa: E402
from common import qa as Q  # noqa: E402
from common.memoria import Memoria  # noqa: E402


class Integridade(unittest.TestCase):
    def test_restos_do_ingles_e_de_portugal(self):
        casos = [('data', 'February 4, 2162', 'Fevereiro 4, 2162', '4 de fevereiro de 2162'),
                 ('data', 'On December 20, 2160', 'Em dezembro de 20, 2160', 'Em dezembro de 2160'),
                 ('hora', 'at 5:00 PM', 'às 5 00 PM', 'às 17h'),
                 ('hora', '00:00:03', '00 00 03', '00:00:03'),
                 ('possessivo', "Wanshi's curly hair", "Wanshi 's cabelos cacheados", 'cabelos cacheados de Wanshi'),
                 ('espaco', 'Mako-3', 'Mako- 3', 'Mako-3'),
                 ('espaco', 'open 24/7', 'aberto 24 / 7', 'aberto 24/7'),
                 ('espaco', '(Look at Lucia)', '(Olhe para Lucia )', '(Olhe para Lucia)'),
                 ('milhar', '7,000 Serum', '7,000 de Soro', '7.000 de Soro'),
                 ('milhar', '0.001', '0.001', '0,001'),
                 ('repetida?:suave', 'soft, gentle song', 'canção suave e suave', 'canção suave e gentil'),
                 ('repetida?:azul', 'azure blue', 'azul azul', 'azul-celeste'),
                 ('europeu:está a brilhar', 'is glowing', 'está a brilhar', 'está brilhando')]
        for tipo, en, errado, certo in casos:
            if errado != en:
                self.assertIn(tipo, I.verificar(en, errado))
            self.assertEqual(I.verificar(en, certo), [])
        for en, pt in (('I know', 'Estou a par disso'), ('There lies the woman', 'Lá está a mulher'),
                       ('sense where I am at any time', 'sentir onde estou a qualquer momento'),
                       ('hundreds upon hundreds', 'centenas e centenas'), ('thousands upon thousands', 'milhares e milhares'), ('He continues to sing', 'Ele continua a cantar'),
                       ('Epiphanies and Divine Epiphanies', 'Epifanias e Epifanias Divinas'),
                       ('very very cold', 'frio frio'), ("Hugo's Solutions here", "a Hugo's Solutions aqui"),
                       ('time and again', 'muitas e muitas vezes'), ('It stops to rest', 'Ele para para descansar')):
            self.assertEqual(I.verificar(en, pt), [], pt)

    def test_acento_trocado_por_interrogacao(self):
        self.assertIn('acento', I.corrompido('No', 'N?o'))
        self.assertIn('acento', I.corrompido('Punishment', 'Puni??o'))
        self.assertIn('acento', I.corrompido('Activate it', 'Ativ?-lo'))
        self.assertIn('acento', I.corrompido('who is he', 'quem ? ele'))

    def test_pergunta_legitima_nao_e_acento(self):
        self.assertEqual(I.corrompido('Are you okay?', 'Você está bem?'), [])
        self.assertEqual(I.corrompido('Why? What?', 'Por quê? O quê?'), [])

    def test_mojibake_e_controle(self):
        self.assertIn('mojibake', I.corrompido('Done', 'ConcluÃ­do'))
        self.assertIn('mojibake', I.corrompido('x', 'a�b'))
        self.assertIn('controle', I.corrompido('ok', 'o\x07k'))
        for pt in ('Vamos juntes', 'Oi, todes!', 'Elu chegou', 'nós mesmes', 'sozinhx', 'amig@s'):
            self.assertIn('neutra', I.corrompido('Hi', pt), pt)
        self.assertEqual(I.corrompido('Hi', 'Segure firme: os grandes líderes da cidade foram juntos. Ele enche o vórtex.'), [])
        self.assertEqual(I.corrompido('a\x07b', 'c\x07d'), [])   # o EN já tem

    def test_ingles_misturado(self):
        p = I.verificar('Moving cards to the top', 'moving cartas para the top')
        self.assertTrue(any(x.startswith('misto:') for x in p))
        # nome próprio copiado do EN não conta
        self.assertEqual(I.ingles_no_pt('Shadow of the Moon awaits', 'Shadow of the Moon espera'), [])

    def test_codigos_e_gaguejo_nao_sao_ingles(self):
        self.assertEqual(I.verificar('#result_damage_0# Damage', '#result_damage_0# de Dano'), [])
        self.assertEqual(I.verificar('Create ^card@card_ds04^', 'Cria ^card@card_ds04^'), [])
        self.assertEqual(I.verificar('Th-that is it!', 'Is-isso é ela!'), [])

    def test_ordinal_europeu_hora(self):
        self.assertEqual(I.verificar('the 14th time', 'pela 14th vez'), ['ordinal'])
        self.assertEqual(I.verificar('the 14th time', 'pela 14ª vez'), [])
        self.assertEqual(I.verificar('Economic data', 'Comunidade Económica'), ['europeu:económica'])
        self.assertEqual(I.verificar('It equips no item', 'Ela não equipa um item'), [])   # verbo, igual nos dois países
        self.assertEqual(I.verificar('Economic data', 'Comunidade Econômica também'), [])
        self.assertEqual(I.verificar('At 10:00 AM', 'Às 10: 00 AM'), ['hora'])
        self.assertEqual(I.verificar('2-Set: 10 Resolve', 'Conjunto 2: 10 de Determinação'), [])

    def test_marcas_duplas_e_enchimento(self):
        self.assertIn('marcas:dupla', I.verificar('<b>x</b>', '<b><b>x</b>'))
        self.assertIn('marcas:enchimento', I.verificar('Hit.', 'Golpe.<color=#ff0000> </color>'))

    def test_sugerir_acentos(self):
        vocab = I.vocabulario(['Não sei', 'não quero', 'Punição justa'])
        s = I.sugerir_acentos('N?o sei da Puni??o', vocab)
        self.assertIn('Não', s)
        self.assertIn('Punição', s)


class Estado(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir)
        self.raiz = os.path.join(self.dir, 'Jogo')
        os.mkdir(self.raiz)
        with open(os.path.join(self.raiz, 'ROADMAP.md'), 'w', encoding='utf-8') as f:
            f.write('# Roadmap\n\nTexto à mão.\n\n## 5. Interface\n\n<!-- etapa: interface/ --><!-- /etapa -->\n\n'
                    '## 6. Resto\n\n<!-- etapa: historia/ !historia/main --><!-- /etapa -->\n')
        self.contagem = {'interface/a.json': (10, 0), 'historia/main1.json': (5, 5), 'historia/sub.json': (0, 8)}

    def _gerar(self):
        E.gerar(self.raiz, self.contagem, lambda a: a.split('/')[0], 'Jogo')
        with open(os.path.join(self.raiz, 'ROADMAP.md'), encoding='utf-8') as f:
            return f.read()

    def test_roadmap_com_progresso_etapas_e_mapa(self):
        r = self._gerar()
        self.assertIn('Texto à mão.', r)
        self.assertLess(r.index('## Progresso'), r.index('## 5. Interface'))      # progresso antes das etapas
        self.assertIn('<!-- etapa: interface/ -->**Progresso:** ✅ 100% (10 textos em 1 arquivo(s)).', r)
        self.assertIn('**Progresso:** 0,0% (0 de 8 textos); 8 pendentes em 1 de 1 arquivo(s).', r)   # exclui main
        mapa = r[r.index('# Mapa por arquivo'):]
        self.assertGreater(r.index('# Mapa por arquivo'), r.index('## 6. Resto'))   # mapa no fim
        self.assertIn('## historia', mapa)
        self.assertNotIn('## interface', mapa)                                     # área completa fica de fora
        self.assertLess(mapa.index('`historia/sub.json`'), mapa.index('`historia/main1.json`'))   # ⬜ antes de 🔄
        self.contagem['historia/sub.json'] = (8, 0)
        r = self._gerar()                                                          # regravar não duplica
        self.assertEqual((r.count('## Progresso'), r.count('# Mapa por arquivo')), (1, 1))
        self.assertIn('-->**Progresso:** ✅ 100% (8 textos em 1 arquivo(s)).<!--', r)


class Glossario(unittest.TestCase):
    def setUp(self):
        self.g = G.compilar([
            dict(termo='Construct', traducao='Construto', categoria='conceito', genero='m', notas='',
                 variantes=['Constructo'], status='aprovado'),
            dict(termo='Memory', traducao='Memória', categoria='modo', genero='f', notas='',
                 variantes=[], status='aprovado'),
            dict(termo='Faint', traducao='Desmaio', categoria='combate', genero=None, notas='',
                 variantes=[], status='aprovado'),
            dict(termo='Faint Memory', traducao='Memória Tênue', categoria='modo', genero='f', notas='',
                 variantes=[], status='proposta'),
        ])

    def test_plural_e_flexao(self):
        self.assertEqual([t['termo'] for t in G.termos_em('Two Constructs', self.g)], ['Construct'])
        self.assertEqual([t['termo'] for t in G.termos_em('all memories', self.g)], ['Memory'])

    def test_termo_mais_longo_vence(self):
        nomes = {t['termo'] for t in G.termos_em('A Faint Memory', self.g)}
        self.assertIn('Faint Memory', nomes)
        self.assertNotIn('Faint', nomes)

    def test_formatar(self):
        self.assertEqual(G.formatar([self.g[0]]), ['Construct = Construto (masc.)'])
        self.assertTrue(G.formatar([self.g[3]])[0].endswith('{proposta}'))

    def test_validar(self):
        self.assertEqual(G.validar(self.g), [])
        self.assertTrue(G.validar([dict(termo='x', categoria='nada')]))

    def test_variantes(self):
        self.assertEqual([t['termo'] for t in G.variantes_em('Um Constructo', self.g)], ['Construct'])
        self.assertEqual(G.variantes_em('Um Construto', self.g), [])

    def test_tabela_tem_cabecalho_e_termos(self):
        t = '\n'.join(G.tabela(self.g))
        self.assertIn('Construct', t)
        self.assertIn('Construto', t)


class QAComum(unittest.TestCase):
    def setUp(self):
        self.g = G.compilar([
            dict(termo='Construct', traducao='Construto', categoria='conceito', genero='m', notas='',
                 variantes=['Constructo'], status='aprovado'),
            dict(termo='Gray Raven', traducao='Gray Raven', categoria='faccao', genero='f', notas='',
                 variantes=[], status='aprovado'),
        ])

    def test_glossario_contexto(self):
        t = {'termo': 'Pinion', 'traducao': 'Asa', 'categoria': 'conceito', 'genero': 'f', 'notas': '',
             'contexto': 'asa de ave; a peça = pinhão', 'variantes': [], 'status': 'aprovado'}
        self.assertEqual(G.validar([t]), [])
        self.assertEqual(G.formatar([t]), ['Pinion = Asa (fem.) [contexto: asa de ave; a peça = pinhão]'])
        self.assertIn('| Pinion | Asa | fem. |  | asa de ave; a peça = pinhão | — |', G.tabela([t]))
        self.assertTrue(G.validar([dict(t, contexto=1)]))

    def test_glossario_varios_sentidos(self):
        a = {'termo': 'Order', 'traducao': 'Ordem', 'categoria': 'atributo', 'genero': 'f', 'notas': '',
             'contexto': 'organização', 'variantes': ['Pedido'], 'status': 'aprovado', 'maiusculas': True}
        b = dict(a, traducao='Pedir', categoria='interface', genero=None, contexto='comida', variantes=['Ordenar'])
        self.assertEqual(G.validar([a, b]), [])
        self.assertTrue(G.validar([a, dict(b, contexto='')]))
        self.assertTrue(G.validar([a, dict(b, traducao='Ordem')]))
        g = G.compilar([a, b])
        self.assertEqual(Q.glossario('Order coffee', 'Pedir café', g), [])
        self.assertEqual(Q.glossario('Chaos Order', 'Ordem do Caos', g), [])
        self.assertEqual(Q.glossario('Order coffee', 'Mandar café', g), ['glossario:Order'])
        self.assertEqual(Q.variantes('Pedir um Pedido', g), [])
        self.assertEqual([v for t, v in Q.variantes('Ordenar café', g)], ['Ordenar'])
        self.assertEqual(len(G.termos_em('Order coffee', g)), 2)

    def test_glossario(self):
        self.assertEqual(Q.glossario('A Construct', 'Um Construto', self.g), [])
        self.assertEqual(Q.glossario('A Construct', 'Um robô', self.g), ['glossario:Construct'])
        self.assertEqual(Q.glossario('Gray Raven squad', 'esquadrão Corvo', self.g), ['glossario:Gray Raven'])
        self.assertEqual(Q.glossario('Gray Raven squad', 'esquadrão Corvo', self.g, exigir_mantidos=False), [])
        self.assertEqual(Q.glossario('A Construct', 'Um robô', self.g, pular=lambda t, en: True), [])

    def test_glossario_confere_o_termo_inteiro(self):
        def t(termo, traducao, genero='m', **k):
            return dict(dict(termo=termo, traducao=traducao, categoria='conceito', genero=genero, notas='', variantes=[],
                             status='aprovado'), **k)
        g = G.compilar([t('Project Winter', 'Projeto Inverno'), t('Punishing Virus', 'Vírus Punishing'),
                        t('Chaos Contamination', 'Contaminação de Chaos', 'f', variantes=['Contaminação do Caos']),
                        t('Echo', 'Echo', 'f', contexto='personagem', variantes=['Eco'])])
        self.assertEqual(Q.glossario('Project Winter', 'o Projeto Inverno', g), [])
        self.assertEqual(Q.glossario('Project Winter', 'o Projeto Winter', g), ['glossario:Project Winter'])
        self.assertEqual(Q.glossario('the Punishing Virus', 'o vírus', g), ['glossario?:Punishing Virus'])
        self.assertEqual(Q.glossario('the Punishing Virus', 'a doença', g), ['glossario:Punishing Virus'])
        # a forma certa em outro ponto não esconde a errada; sem o termo no EN, a variante não conta
        pt = 'Contaminação de Chaos e Contaminação do Caos'
        self.assertEqual(len(Q.variantes(pt, g, en='Chaos Contamination')), 1)
        self.assertEqual(Q.variantes('Um Eco distante', g, en='A distant sound'), [])
        self.assertEqual(Q.concordancia('o Contaminação de Chaos', g), ['o Contaminação de Chaos'])
        self.assertEqual(Q.concordancia('pelo <b>Contaminação de Chaos</b>', g), ['pelo Contaminação de Chaos'])
        self.assertEqual(Q.concordancia('a Contaminação de Chaos, do Projeto Inverno, o Echo', g), [])
        self.assertEqual(Q.concordancia('da Projeto Inverno', g), ['da Projeto Inverno'])
        self.assertEqual(Q.concordancia('da Projeto Inverno', g, pular={'Project Winter'}), [])

    def test_variantes_neutro_tamanho_repeticao(self):
        self.assertEqual([v for t, v in Q.variantes('Um Constructo', self.g)], ['Constructo'])
        self.assertTrue(Q.neutro('Obrigado(a)'))
        self.assertFalse(Q.neutro('Agradeço'))
        self.assertFalse(Q.neutro('Abrir caixa (o)', 'Open box (o)'))
        self.assertTrue(Q.neutro('Obrigado(a)', 'Thanks (o)'))

    def _g(self, *termos):
        base = dict(categoria='combate', genero=None, notas='', variantes=[], status='aprovado')
        return G.compilar([dict(base, termo=a, traducao=b) for a, b in termos])

    def test_glossario_aceita_flexoes(self):
        g = self._g(('Believer', 'Fiel'), ('Retain', 'Reter'), ('Freeze', 'Congelamento'), ('Beacon', 'Farol'))
        for en, pt in (('Believers pray', 'Os Fiéis rezam'), ('Retain 1 card', 'retém 1 carta'),
                       ('$Retain$ed', '$retida$'), ('Retain', 'Retenção'), ('Retain', 'Retenha'), ("Won't Freeze", 'que Não Congela'), ('Beacons', 'Faróis')):
            self.assertEqual(Q.glossario(en, pt, g), [], pt)
        for en, pt in (('Retain 1 card', 'retorno de 1 carta'), ('Believers', 'Os crentes'), ('Beacons', 'faroeste')):
            self.assertTrue(Q.glossario(en, pt, g), pt)

    def test_ingles_ignora_nomes_mantidos_e_sons(self):
        g = self._g(('White Altair', 'White Altair'))
        self.assertFalse(Q.ingles('White Altair...!', 'White Altair...!', g))
        self.assertTrue(Q.ingles('White Altair...!', 'White Altair...!'))
        self.assertTrue(Q.ingles('White Altair attacks', 'White Altair attacks', g))
        self.assertFalse(Q.ingles('*bang bang*', '*bang bang*'))

    def test_concordancia_antes_de_marca_e_nome_composto(self):
        g = self._g(('Hugo', 'Hugo'), ('Shield', 'Escudo'))
        for t in g:
            t['genero'] = 'm'
        self.assertEqual(Q.concordancia("da Hugo's Solutions", g), [])
        self.assertEqual(Q.concordancia('a perda da $Escudo$', g), ['da Escudo'])
        self.assertTrue(Q.tamanho('This sentence is long enough to count', 'Curta'))
        self.assertFalse(Q.tamanho('Short', 'Uma frase muito mais longa que o EN'))
        self.assertTrue(Q.repeticao('Run', 'corra corra corra corra corra corra'))
        self.assertFalse(Q.repeticao('WHY WHY WHY WHY WHY', 'POR QUÊ POR QUÊ POR QUÊ POR QUÊ POR QUÊ'))
        self.assertTrue(Q.ingles('Hello there friend', 'Hello there friend'))
        self.assertFalse(Q.ingles('Lucia', 'Lucia'))


class MemoriaTraducao(unittest.TestCase):
    def test_exato_manter_modelo(self):
        m = Memoria([('Get 10 coins', 'Ganhe 10 moedas'), ('Hello', 'Olá'), ('Hello', 'Oi'), ('Hello', 'Olá')],
                    manter=lambda en: en.strip('!. ') == '', variaveis=re.compile(r'\d+'))
        self.assertEqual(m.sugerir('Hello'), ('exato', 'Olá'))       # a mais votada
        self.assertEqual(m.sugerir('...'), ('manter', '...'))
        self.assertEqual(m.sugerir('Get 25 coins'), ('modelo', 'Ganhe 25 moedas'))
        self.assertEqual(m.sugerir('Something new'), (None, None))

    def test_modelo_mesma_ordem(self):
        pares = [('Gain 5% for 1 turn', 'Ganha 5% por 1 turno'), ('Take 2 of 3', 'De 3, pegue 2'), ('Take 1 of 1', 'De 1, pegue 1')]
        m = Memoria(pares, variaveis=re.compile(r'\d+'), mesma_ordem=True)
        self.assertEqual(m.sugerir('Gain 8% for 2 turn'), ('modelo', 'Ganha 8% por 2 turno'))
        self.assertEqual(m.sugerir('Take 4 of 9'), (None, None))   # a tradução inverte os números

    def test_modelo_nao_troca_digito_de_cor(self):
        pares = [('Clear <#6AA5E2>[X]</> with <#6AA5E2>5</> stacks', 'Conclua <#6AA5E2>[X]</> com <#6AA5E2>5</> acúmulos')]
        m = Memoria(pares, variaveis=re.compile(r'(?<![#\w])\d+(?!\w)'), mesma_ordem=True)
        self.assertEqual(m.sugerir('Clear <#6AA5E2>[X]</> with <#6AA5E2>2</> stacks'),
                         ('modelo', 'Conclua <#6AA5E2>[X]</> com <#6AA5E2>2</> acúmulos'))

    def test_sem_variaveis_nao_usa_modelo(self):
        m = Memoria([('Get 10 coins', 'Ganhe 10 moedas')])
        self.assertEqual(m.sugerir('Get 25 coins'), (None, None))


class JogoDeTeste(L.Jogo):
    """Jogo de mentira no formato do CZN: arquivo > chave = [EN, PT, quem]."""
    NOME = 'Jogo de Teste'
    CAMPOS = ('chave',)
    IGNORAR = ('legado/',)
    ORDEM = ('interface/',)

    def __init__(self, raiz):
        self.RAIZ = raiz

    def formatar(self, dados):
        return '{\n' + ',\n'.join(f'  {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}'
                                  for k, v in dados.items()) + '\n}\n'

    def gravar(self, arq, dados):
        p = os.path.join(self.TEXTOS, arq)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write(self.formatar(dados))

    def celulas(self, arq, dados=None):
        return [dict(arq=arq, chave=k, en=v[0], pt=v[1], quem=v[2]) for k, v in (dados or self.ler(arq)).items()]

    def valor(self, dados, x):
        return dados.get(x['chave'])


class Lotes(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.jogo = JogoDeTeste(self.tmp)
        self.jogo.gravar('historia/cap1.json', {
            'a': ['Hello there.', None, 'Lucia'],
            'b': ['Yes?', None, 'Lee'],
            'c': ['Thanks.', 'Valeu.', 'Lucia'],
        })
        self.jogo.gravar('interface/menu.json', {'ok': ['Confirm', None, ''], 'x': ['<b>', None, '']})
        self.jogo.gravar('legado/velho.json', {'z': ['Old', None, '']})
        with open(self.jogo.GLOSSARIO, 'w', encoding='utf-8') as f:
            json.dump([], f)
        # fora de um repositório git: conferir_branch não faz nada
        self.git = mock.patch.object(L, '_git', return_value=None)
        self.git.start()

    def tearDown(self):
        self.git.stop()
        shutil.rmtree(self.tmp)

    def _rodar(self, f, *a, **k):
        out = io.StringIO()
        with redirect_stdout(out):
            f(*a, **k)
        return out.getvalue()

    def test_ordem_e_ignorados(self):
        self.assertEqual(self.jogo.arquivos(), ['interface/menu.json', 'historia/cap1.json'])
        saida = self._rodar(L.resumo, self.jogo)
        self.assertIn('(ignorados 1)', saida)
        self.assertIn('total: traduzidos 1 | pendentes 4', saida)

    def test_novo_importar(self):
        saida = self._rodar(L.novo, self.jogo, 10, 'historia/')
        self.assertIn('# lote L0001', saida)
        self.assertIn('2|Lee|Yes?  «antes: Hello there.»', saida)     # fala curta mostra a anterior
        with open(os.path.join(self.jogo.LOTES, 'L0001_pt.json'), 'w', encoding='utf-8') as f:
            json.dump({'1': 'Olá.', '2': 'Sim?'}, f, ensure_ascii=False)
        saida = self._rodar(L.importar, self.jogo, 'L0001')
        self.assertIn("'gravados': 2", saida)
        self.assertEqual(self.jogo.ler('historia/cap1.json')['a'][1], 'Olá.')
        self.assertFalse(os.listdir(self.jogo.LOTES))

    def test_repetidos_no_lote(self):
        self.jogo.gravar('historia/cap2.json', {
            'a': ['Thank you.', None, 'Lucia'],
            'b': ['Thank you.', None, 'Lee'],      # outro quem fala: listado à parte (concordância)
            'c': ['Thank you.', None, 'Lucia'],    # repete "a"
            'd': ['Thank you.', None, 'Lucia'],    # repete "a", mas o tradutor dá um PT próprio
        })
        saida = self._rodar(L.novo, self.jogo, 10, 'historia/cap2')
        self.assertIn('1|Lucia|Thank you.  (×3)', saida)
        self.assertIn('2|Lee|Thank you.', saida)
        self.assertNotIn('3|', saida)
        self.assertIn('2 repetido(s) no lote', saida)
        with open(os.path.join(self.jogo.LOTES, 'L0001.json'), encoding='utf-8') as f:
            self.assertEqual(json.load(f)['3']['igual'], '1')
        with open(os.path.join(self.jogo.LOTES, 'L0001_pt.json'), 'w', encoding='utf-8') as f:
            json.dump({'1': 'Obrigada.', '2': 'Obrigado.', '4': 'Valeu.'}, f, ensure_ascii=False)
        self.assertEqual(len(L.itens_com_pt(self.jogo, 'L0001')), 4)    # o QA do lote também vê as cópias
        self.assertIn("'gravados': 4", self._rodar(L.importar, self.jogo, 'L0001'))
        dados = self.jogo.ler('historia/cap2.json')
        self.assertEqual([dados[k][1] for k in 'abcd'], ['Obrigada.', 'Obrigado.', 'Obrigada.', 'Valeu.'])

    def test_revisar_repetidos(self):
        self.jogo.gravar('historia/cap4.json', {
            'a': ['Thank you.', 'Obrigado errado.', 'Lucia'],
            'b': ['Thank you.', 'Obrigado errado.', 'Lucia'],   # repete "a": recebe a correção dele
            'c': ['Thank you.', 'Outro PT.', 'Lucia'],          # repete "a", mas o tradutor dá um PT próprio
            'd': ['Thank you.', 'Valeu.', 'Lee'],               # outro quem fala: listado à parte, fica como está
        })
        saida = self._rodar(L.revisar, self.jogo, 10, 'historia/cap4', busca='Thank')
        self.assertIn('1|Lucia|Thank you.  (×3)', saida)
        self.assertNotIn('\n2|', saida)
        self.assertIn('2 para revisar; 2 repetido(s)', saida)
        with open(os.path.join(self.jogo.LOTES, 'L0001_pt.json'), 'w', encoding='utf-8') as f:
            json.dump({'1': 'Obrigada.', '3': 'Grata.'}, f, ensure_ascii=False)
        self._rodar(L.importar, self.jogo, 'L0001')
        dados = self.jogo.ler('historia/cap4.json')
        self.assertEqual([dados[k][1] for k in 'abcd'], ['Obrigada.', 'Obrigada.', 'Grata.', 'Valeu.'])

    def test_revisar_regras(self):
        self.jogo.gravar('historia/cap5.json', {
            'a': ['Fill the Dodge Gauge.', 'Encha o Medidor de Esquiva.', 'Lucia'],
            'b': ['A pressure meter.', 'Encha o Medidor de Esquiva.', 'Lucia'],   # o EN não casa: fica como está
            'c': ['Dodge Gauge', None, 'Lucia'],                                  # pendente: fora da revisão
        })
        os.makedirs(self.jogo.LOTES, exist_ok=True)
        p = os.path.join(self.jogo.LOTES, 'regras.json')
        with open(p, 'w', encoding='utf-8') as f:
            json.dump([['Dodge Gauge', r'\bo Medidor (de Esquiva)', r'a Barra \1']], f)
        saida = self._rodar(L.revisar, self.jogo, 10, 'historia/cap5', regras=p)
        self.assertIn('1 texto(s) já corrigidos', saida)
        self.assertIn("'gravados': 1", self._rodar(L.importar, self.jogo, 'L0001'))
        dados = self.jogo.ler('historia/cap5.json')
        self.assertEqual([dados[k][1] for k in 'abc'],
                         ['Encha a Barra de Esquiva.', 'Encha o Medidor de Esquiva.', None])
        self.assertIn('nada para revisar', self._rodar(L.revisar, self.jogo, 10, 'historia/cap5', regras=p))
        with open(p, 'w', encoding='utf-8') as f:
            json.dump([['', 'Barra', r'\3']], f)    # grupo que não existe
        with self.assertRaises(SystemExit):
            self._rodar(L.revisar, self.jogo, 10, regras=p)

    def test_so_pontuacao(self):
        self.jogo.gravar('historia/cap3.json', {
            'a': ['...', None, 'Lucia'],
            'b': ['Wait!', None, 'Lucia'],
            'c': ['...', None, 'Lee'],
            'd': ['!?', None, 'Lee'],
        })
        saida = self._rodar(L.novo, self.jogo, 10, 'historia/cap3')
        self.assertIn('2|Lucia|Wait!', saida)    # só a fala com palavras vai para o tradutor
        self.assertNotIn('1|', saida)
        self.assertIn("'pontuacao': 3", saida)
        # ids trocados: a fala de "Wait!" foi parar no "..." -> o lote é recusado, nada é gravado
        with open(os.path.join(self.jogo.LOTES, 'L0001_pt.json'), 'w', encoding='utf-8') as f:
            json.dump({'1': 'Espere!', '2': '...'}, f, ensure_ascii=False)
        with self.assertRaises(SystemExit):
            self._rodar(L.importar, self.jogo, 'L0001')
        self.assertIsNone(self.jogo.ler('historia/cap3.json')['a'][1])
        with open(os.path.join(self.jogo.LOTES, 'L0001_pt.json'), 'w', encoding='utf-8') as f:
            json.dump({'2': 'Espere!'}, f, ensure_ascii=False)
        self._rodar(L.importar, self.jogo, 'L0001')
        dados = self.jogo.ler('historia/cap3.json')
        self.assertEqual([dados[k][1] for k in 'abcd'], ['...', 'Espere!', '...', '!?'])
        self.assertFalse(L.so_pontuacao('') or L.so_pontuacao('Hm...') or L.so_pontuacao('  '))
        self.assertTrue(L.so_pontuacao('……') and L.so_pontuacao('—'))

    def test_memoria_resolve_marcas(self):
        self._rodar(L.novo, self.jogo, 10, 'interface/')
        with open(os.path.join(self.jogo.LOTES, 'L0001.json'), encoding='utf-8') as f:
            lote = json.load(f)
        # sem regra de "manter" no jogo de teste, nada é resolvido sozinho
        self.assertTrue(all(x['pt'] is None for x in lote.values()))

    def test_importar_recusa_acento_corrompido(self):
        self._rodar(L.novo, self.jogo, 1, 'historia/')
        with open(os.path.join(self.jogo.LOTES, 'L0001_pt.json'), 'w', encoding='utf-8') as f:
            json.dump({'1': 'Ol? voc?'}, f)
        with self.assertRaises(SystemExit):
            self._rodar(L.importar, self.jogo, 'L0001')
        self.assertIsNone(self.jogo.ler('historia/cap1.json')['a'][1])

    def test_importar_nao_grava_se_o_en_mudou(self):
        self._rodar(L.novo, self.jogo, 1, 'historia/')
        dados = self.jogo.ler('historia/cap1.json')
        dados['a'][0] = 'Hello again.'
        self.jogo.gravar('historia/cap1.json', dados)
        with open(os.path.join(self.jogo.LOTES, 'L0001_pt.json'), 'w', encoding='utf-8') as f:
            json.dump({'1': 'Olá.'}, f, ensure_ascii=False)
        self.assertIn('EN mudou', self._rodar(L.importar, self.jogo, 'L0001'))

    def test_revisar_por_busca_e_ver(self):
        saida = self._rodar(L.revisar, self.jogo, 5, '', busca='Valeu')
        self.assertIn('PT: Valeu.', saida)
        saida = self._rodar(L.ver, self.jogo, 'historia/', 'pendentes')
        self.assertIn('historia/cap1.json|a (Lucia)|Hello there.|(pendente)', saida)
        self.assertIn('# 2 texto(s)', saida)
        self.assertIn('# 1 texto(s)', self._rodar(L.ver, self.jogo, 'ok'))   # chave exata

    def test_formatar(self):
        p = os.path.join(self.jogo.TEXTOS, 'interface', 'menu.json')
        with open(p, 'w', encoding='utf-8') as f:
            json.dump({'ok': ['Confirm', None, '']}, f, indent=4)
        self.assertEqual(L.fora_do_formato(self.jogo), ['interface/menu.json'])
        self._rodar(L.formatar, self.jogo)
        self.assertEqual(L.fora_do_formato(self.jogo), [])

    def test_trava_da_main(self):
        respostas = {('rev-parse', '--abbrev-ref', 'HEAD'): 'main'}
        with mock.patch.object(L, '_git', side_effect=lambda raiz, *a: respostas.get(a)), \
                mock.patch.dict(os.environ, {'TRADUCOES_PERMITIR_MAIN': ''}):
            with self.assertRaises(SystemExit):
                L.conferir_branch(self.jogo, 'importar')
        with mock.patch.object(L, '_git', side_effect=lambda raiz, *a: respostas.get(a)), \
                mock.patch.dict(os.environ, {'TRADUCOES_PERMITIR_MAIN': '1'}):
            L.conferir_branch(self.jogo, 'importar')   # quem mantém o projeto libera

    def test_aviso_de_branch_atrasado(self):
        respostas = {('rev-parse', '--abbrev-ref', 'HEAD'): 'traducao/x', ('rev-parse', '--verify', '-q', 'origin/main'): 'abc',
                     ('rev-list', '--count', 'HEAD..origin/main'): '3'}
        err = io.StringIO()
        with mock.patch.object(L, '_git', side_effect=lambda raiz, *a: respostas.get(a)), \
                mock.patch.object(sys, 'stderr', err):
            L.conferir_branch(self.jogo, 'novo')
        self.assertIn('3 commit(s) atrás', err.getvalue())


if __name__ == '__main__':
    unittest.main()
