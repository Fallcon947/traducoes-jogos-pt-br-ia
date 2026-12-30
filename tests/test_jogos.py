"""Testes das peças de cada jogo que não dependem do jogo instalado.

Rode da raiz do repositório:  python -m unittest discover -s tests
"""
import importlib
import os
import struct
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _modulo(jogo, nome):
    """Importa extrator/<nome>.py de um jogo (os dois jogos têm módulos com o mesmo nome)."""
    pasta = os.path.join(RAIZ, jogo, 'extrator')
    for n in ('textos', 'lotes', 'qa', 'memoria', 'config_jogo', nome):
        sys.modules.pop(n, None)
    sys.path.insert(0, pasta)
    try:
        return importlib.import_module(nome)
    finally:
        sys.path.remove(pasta)


class TabelaBinariaPGR(unittest.TestCase):
    def setUp(self):
        self.TB = _modulo('PGR', 'tabela_binaria')

    def test_leb128_e_negativos(self):
        L = self.TB.Leitor(bytes([0x05, 0xE5, 0x8E, 0x26, 0xFF, 0xFF, 0xFF, 0xFF, 0x0F]))
        self.assertEqual(L.int(), 5)
        self.assertEqual(L.int(), 624485)
        self.assertEqual(L.int(), -1)          # 0xFFFFFFFF como i32

    def test_string_terminada_em_zero_e_i32(self):
        L = self.TB.Leitor('Olá'.encode() + b'\x00' + struct.pack('<i', -7) + b'\x01')
        self.assertEqual(L.str(pool=False), 'Olá')
        self.assertEqual(L.i32(), -7)
        self.assertTrue(L.bool())

    def test_float(self):
        self.assertEqual(self.TB.Leitor(bytes([0x00])).float(), 0.0)
        self.assertEqual(self.TB.Leitor(bytes([0x90, 0x4E])).float(), 1.0)   # 10000 / 10000


class FormatoTextosPGR(unittest.TestCase):
    def test_formatar_poe_informacao_antes_das_colunas(self):
        T = _modulo('PGR', 'textos')
        s = T.formatar({'c': {'1': {'Text': ['Hi', 'Oi'], '_quem': 'Lee'}}})
        self.assertEqual(s, '{\n  "c": {\n    "1": {"_quem": "Lee", "Text": ["Hi", "Oi"]}\n  }\n}\n')


class CenaNovaPGR(unittest.TestCase):
    """Cenas no formato novo (client/movie/drama): lista de textos + parte binária que aponta pela posição."""
    def setUp(self):
        self.T = _modulo('PGR', 'textos')
        textos = ['HD00001BA', 'Assets/Product/Texture/x.png', 'Hello there.', 'Lucia']
        self.buf = struct.pack('<HH', 14, len(textos)) + b''.join(t.encode() + b'\0' for t in textos) + \
            struct.pack('<5I', 2, 99, 1, 2, 3)

    def test_ler_e_tabela(self):
        self.assertEqual(self.T.ler_drama(self.buf)[2], 'Hello there.')
        cab, lin = ['Id', 'Text'], [[str(i), s] for i, s in enumerate(self.T.ler_drama(self.buf))]
        alvo = [l[1] for l in lin if self.T.celula_alvo('x' + self.T.DRAMA + 'y.bytes', cab, l, 'Text', l[1])]
        self.assertNotIn('Assets/Product/Texture/x.png', alvo)
        self.assertIn('Hello there.', alvo)

    def test_gravar_mantem_a_parte_binaria(self):
        novo = self.T.gravar_drama(self.buf, lambda i, v: 'Olá, ação.' if i == 2 else None)
        self.assertEqual(self.T.ler_drama(novo)[2], 'Olá, ação.')
        self.assertEqual(novo[-20:], self.buf[-20:])
        self.assertEqual(self.T.gravar_drama(self.buf, lambda i, v: None), self.buf)

    def test_quem_fala(self):
        # nós: cabeçalho (tipo, número, próximo, 4 bytes) e corpo; textos apontados pela posição + 1
        textos = ['Lucia', 'Hello there.', 'The wind blows.', '(Nod)', 'Which way?']
        buf = struct.pack('<HH', 14, len(textos)) + b''.join(t.encode() + b'\0' for t in textos) + \
            struct.pack('<HHHI', 307, 0, 1, 0) + struct.pack('<HHI', 1, 2, 100024457) + \
            struct.pack('<HHHI', 307, 1, 2, 0) + struct.pack('<HHI', 0, 3, 0) + \
            struct.pack('<HHHI', 303, 2, 3, 0) + struct.pack('<BHB', 1, 4, 0) + \
            struct.pack('<HHHI', 803, 3, 4, 0) + struct.pack('<H', 5) + b'\0' * 14
        q = self.T.quem_drama(buf)
        self.assertEqual(q[0], {'_tipo': 'nome'})
        self.assertEqual(q[1], {'_quem': 'Lucia', '_tipo': '301'})
        self.assertEqual(q[2], {'_quem': '', '_tipo': '301'})
        self.assertEqual(q[3], {'_tipo': '302'})
        self.assertEqual(q[4], {'_tipo': '302'})


class MemoriaPGR(unittest.TestCase):
    def test_manter_simbolos_rotulos_em_chines_e_nomes(self):
        M = _modulo('PGR', 'memoria')
        self.assertTrue(M.manter_original('{0}/{1}'))
        self.assertTrue(M.manter_original('relink2.0 战斗系统 1'))   # rótulo interno em chinês
        self.assertTrue(M.manter_original('Lucia', nomes={'Lucia'}))
        self.assertFalse(M.manter_original('Go to the movies with Lucia', nomes={'Lucia'}))
        self.assertFalse(M.manter_original('【kuroname】 refuses to leave'))


class PacotePGR(unittest.TestCase):
    def setUp(self):
        self.A = _modulo('PGR', 'aplicar')

    def test_copias_de_fabrica(self):
        """Só o bundle de document/ igual ao de resource/ usa a cópia de fábrica; diferente ou sem ela, não."""
        import tempfile
        A = self.A
        with tempfile.TemporaryDirectory() as jogo:
            def por(rel, dados):
                p = os.path.join(jogo, A.PREF + rel); os.makedirs(os.path.dirname(p), exist_ok=True)
                with open(p, 'wb') as f:
                    f.write(dados)
                return A.sha(dados)
            bases = {'document/matrix/' + n: por('document/matrix/' + n, d) for n, d in
                     (('igual.uab', b'a'), ('outro.uab', b'b'), ('so_doc.uab', b'c'))}
            por('resource/matrix/igual.uab', b'a'); por('resource/matrix/outro.uab', b'antigo')
            bases['resource/matrix/fab.uab'] = por('resource/matrix/fab.uab', b'd')
            self.assertEqual(A.copias_de_fabrica(jogo, bases, set()),
                             {'document/matrix/igual.uab': 'resource/matrix/igual.uab'})

    def test_no_indice_tira_as_sobras(self):
        rels = ['document/matrix/a.uab', 'resource/matrix/a.uab', 'resource/matrix/sobra.uab']
        indice = {'document/matrix/a.uab': '1', 'resource/matrix/a.uab': '2', 'document/matrix/sobra.uab': '3'}
        self.assertEqual(self.A.no_indice(rels, indice), rels[:2])
        with self.assertRaises(RuntimeError):
            self.A.no_indice(rels, {})

    def test_anteriores_guarda_o_que_mudou_e_o_que_saiu(self):
        prev = [{'path': 'x', 'patched_sha256': '0'}]
        antigos = {p: {'path': p, 'patched_sha256': h} for p, h in (('x', '0'), ('igual', '1'), ('mudou', '2'), ('saiu', '3'))}
        files = [{'path': 'igual', 'patched_sha256': '1'}, {'path': 'mudou', 'patched_sha256': '9'}]
        self.A.anotar_anteriores(prev, antigos, files)
        self.assertEqual([(p['path'], p['patched_sha256']) for p in prev], [('x', '0'), ('mudou', '2'), ('saiu', '3')])


class FormatoTextosCZN(unittest.TestCase):
    def test_uma_linha_por_texto(self):
        T = _modulo('ChaosZeroNightmare', 'textos')
        self.assertEqual(T.formatar({'k': ['Hi', None, 'Lee']}), '{\n  "k": ["Hi", null, "Lee"]\n}\n')


class XXH64CZN(unittest.TestCase):
    def setUp(self):
        os.environ.setdefault('CZN_CHAVE_XOR', '00' * 256)   # o teste não decifra nada
        self.S = _modulo('ChaosZeroNightmare', 'ssra')

    def test_vetores_conhecidos(self):
        self.assertEqual(self.S.xxh64(b''), 0xEF46DB3751D8E999)
        self.assertEqual(self.S.xxh64(b'a'), 0xD24EC4F1A98C6E5B)
        self.assertEqual(self.S.xxh64(b'abc'), 0x44BC2CF5AD770999)

    def test_entrada_longa_usa_os_quatro_acumuladores(self):
        d = bytes(range(256)) * 4
        self.assertEqual(self.S.xxh64(d), self.S.xxh64(bytearray(d)))
        self.assertNotEqual(self.S.xxh64(d), self.S.xxh64(d, seed=1))


class QAJogos(unittest.TestCase):
    """As regras próprias de cada jogo no qa.py (sem ler textos/)."""

    def test_pgr_tags_e_comandante(self):
        Q = _modulo('PGR', 'qa')
        Q._G = []
        self.assertIn('tags', Q.verificar('Hit {0} times', 'Acerte vezes'))
        self.assertEqual(Q.verificar('<phonetic=Ka>Ka</phonetic>', '<phonetic=Cá>Ka</phonetic>'), [])
        self.assertIn('comandante:(a)', Q.verificar('Thanks', 'Obrigado(a)'))
        self.assertIn('comandante:cansado',
                      Q.verificar('The Commandant looks tired', 'O Comandante parece cansado'))

    def test_pgr_glossario_pelo_sentido(self):
        Q = _modulo('PGR', 'qa')
        Q._G = Q.JOGO.carregar_glossario()

        def g(en, pt):
            return [p for p in Q.verificar(en, pt) if p.startswith('glossario')]
        self.assertEqual(g('Return Support', 'Apoio ao Retorno'), [])
        self.assertEqual(g('Heaven Breaker', 'Quebra-Céus'), [])
        self.assertEqual(g('Construct 8 buildings', 'Construa 8 edifícios'), [])
        self.assertEqual(g('The Punishing Virus is here', 'O vírus está aqui'), [])
        # na classe do personagem, só a tradução do glossário
        self.assertEqual(g('Attacker/Support', 'Atacante/Apoio'), ['glossario:Support'])
        self.assertEqual(g('Breaker Omniframes', 'Omniframes Quebradores'), ['glossario:Breaker'])
        # a palavra certa em outro sentido não esconde o erro
        self.assertEqual(g('A Construct', 'Um Construto'), ['glossario:Construct'])
        self.assertEqual(g('The Construct smiles', 'Ele sorri'), ['glossario?:Construct'])
        self.assertIn('variante:Construct', Q.verificar('The Construct smiles', 'O Construct sorri'))

    def test_pgr_ordem_comandante_e_tamanho(self):
        Q = _modulo('PGR', 'qa')
        Q._G = []
        self.assertIn('ordem:Kurono soldados', Q.verificar('Two Kurono soldiers', 'Dois Kurono soldados'))
        self.assertIn('ordem:Cerberus Comandante', Q.verificar('The Cerberus Commandant', 'O Cerberus Comandante'))
        self.assertEqual(Q.verificar('Two Kurono soldiers', 'Dois soldados da Kurono'), [])
        self.assertEqual(Q.verificar("The Commandant's signal is blocked", 'O sinal do Comandante está bloqueado'), [])
        self.assertEqual(Q.verificar('Commandant Simon was rescued', 'O comandante Simon foi resgatado'), [])
        self.assertIn('comandante:enviado', Q.verificar('Commandant was sent', 'O Comandante foi enviado'))
        self.assertEqual(Q.verificar('Which book are you looking for?', 'Que livro?'), [])
        self.assertIn('tamanho', Q.verificar('Which book are you looking for?', 'Livro?'))

    def test_czn_quebra_de_linha(self):
        B = _modulo('ChaosZeroNightmare', 'quebra')

        def medir(t):
            return len(B._TAG.sub('', t))
        self.assertEqual(B.quebrar('<o>Dia 24.</> A área caiu.<br><br>Fim', medir, 12), '<o>Dia 24.</> A<br>área caiu.<br><br>Fim')
        self.assertEqual(B.quebrar('cabe aqui', medir, 9), 'cabe aqui')
        self.assertEqual(B.quebrar('<font a=1>palavracomprida</> x', medir, 5), '<font a=1>palavracomprida</><br>x')
        lista = [dict(grupo='a@desc@', quebra='letra', largura=10, fonte=1), dict(grupo='b@desc@', quebra='palavra')]
        mapa = {'b@desc@1': ('x', 'um texto bem comprido')}
        self.assertEqual(B.aplicar(mapa, None, lista), (mapa, 0))      # grupo "palavra" não lê a fonte nem muda
        for t in B.telas():
            self.assertIn(t['quebra'], ('letra', 'palavra'))
            self.assertTrue(t['quebra'] == 'palavra' or t['largura'] / t['fonte'] > 5)

    def test_czn_marcas_cifrao_longo(self):
        Q = _modulo('ChaosZeroNightmare', 'qa')
        Q._G = []
        self.assertIn('marcas', Q.verificar('Deal #dmg# damage', 'Causa dano'))
        self.assertIn('cifrao', Q.verificar('$use$ a card', '$use$ uma carta'))
        self.assertIn('cifrao', Q.verificar('1 $Morale#1$', '1 de $Morale#1$'))
        self.assertEqual(Q.verificar('$Draw Pile$: $use$ a card', '$Pilha de Compra$: $usa$ uma carta'), [])
        self.assertIn('marcas', Q.verificar('Gain 1 $Morale$', 'Ganha 1 de Moral'))
        self.assertIn('longo', Q.verificar('OK', 'Confirmar agora mesmo', dict(arq='interface/ui.json')))
        self.assertNotIn('longo', Q.verificar('OK', 'Confirmar agora mesmo', dict(arq='historia/x.json')))
        self.assertIn('genero', Q.verificar('Thanks', 'Obrigado(a)'))


class LegendasPGR(unittest.TestCase):
    def _rodar(self, arquivos, indice):
        import tempfile
        Q = _modulo('PGR', 'qa')
        with tempfile.TemporaryDirectory() as d:
            for nome, dados in arquivos.items():
                with open(os.path.join(d, nome), 'wb') as f:
                    f.write(dados.encode('utf-8'))
            return sorted((x['chave'], x['problema']) for x in Q.legendas(d, indice))

    def test_formato_certo_passa(self):
        ok = '# PGR PT-BR | Accept | VideoConfig 10010\n2.63\t5.13\tÉ você...\n7.16\t8.23\tSó existe...\n'
        self.assertEqual(self._rodar({'10010.tsv': ok}, {'10010.tsv': 'x'}), [])

    def test_defeitos(self):
        ruim = ('# PGR PT-BR | Accept | VideoConfig 10008\r\n'
                '5.0\t4.0\tFim antes do início\r\n'
                '3.0\t6.0\tFora de ordem\r\n'
                '7.0\t9.0\tVoc? chegou\r\n'
                '8.0\t10.0\tSobreposta\r\n'
                '11.0\t12.0\r\n')
        r = self._rodar({'10010.tsv': ruim}, {'99.tsv': 'x'})
        tipos = {p for _, p in r}
        for t in ('legenda:crlf', 'legenda:id', 'legenda:intervalo', 'legenda:ordem', 'legenda:acento',
                  'legenda:sobreposta', 'legenda:colunas', 'legenda:fora_do_indice', 'legenda:sem_arquivo'):
            self.assertIn(t, tipos)



class QACzn(unittest.TestCase):
    def test_codigos_nao_sao_texto(self):
        Q = _modulo('ChaosZeroNightmare', 'qa')
        self.assertEqual(Q.verificar('$Heal$ #result_damage_0#', '$Cura$ #result_damage_0#'), [])
        self.assertEqual(Q.verificar('<color_chaos>Seal</> Effect', 'Efeito de <color_chaos>Selo</>'), [])
        self.assertIn('glossario:Damage', Q.verificar('#result_ev_0# Damage', '#result_ev_0# de pancada'))


if __name__ == '__main__':
    unittest.main()
