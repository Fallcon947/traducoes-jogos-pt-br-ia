"""Utilitários para abrir bundles do PGR (cabeçalho Kuro + UnityFS + UnityCN)."""
import importlib.util
import os

import UnityPy


def _ambiente():
    """common/ambiente.py (lê o .env da raiz do repositório)."""
    caminho = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'common', 'ambiente.py')
    spec = importlib.util.spec_from_file_location('common_ambiente', caminho)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# Chave UnityCN do cliente (>= 3.4). Não fica no repositório: vem de PGR_CHAVE_UNITYCN (.env).
CHAVE_UNITYCN = _ambiente().valor('PGR_CHAVE_UNITYCN')
UnityPy.set_assetbundle_decrypt_key(CHAVE_UNITYCN)

BUNDLES_ALVO = {
    'document/matrix/5503bea57ac0c089.uab': 'história (client/movie/movies)',
    'document/matrix/07b0625a2f70e795.uab': 'interface (client/text)',
    'document/matrix/02f838de0589d267.uab': 'interface (share/text)',
}


def abrir(raw):
    """Ambiente UnityPy de um bundle do PGR (bytes completos, com o prefixo Kuro)."""
    env = UnityPy.load(raw[raw.index(b'UnityFS\0'):])
    env.path = ''   # não procura dependências no disco (sem isso, o UnityPy varre a pasta atual a cada bundle)
    return env


def arquivo_de(obj):
    """SerializedFile de um objeto: PPtr (env.container) usa .assetsfile; ObjectReader (env.objects), .assets_file."""
    return getattr(obj, 'assets_file', None) or obj.assetsfile


def textassets(env):
    """Itera (caminho_container, objeto, bytes_crus)."""
    for cpath, obj in env.container.items():
        if obj.type.name == 'TextAsset':
            ta = obj.read()
            yield cpath, obj, ta, ta.m_Script.encode('utf-8', 'surrogateescape')
