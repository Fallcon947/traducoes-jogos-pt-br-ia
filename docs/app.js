// Página do projeto (GitHub Pages). Lê tudo da branch main ao abrir, sem passo de build:
//   README.md da raiz      -> lista de jogos (tabela "Jogos": nome, plataforma, pasta e % traduzida)
//   catalogo.json          -> versões publicadas de cada tradução (a pasta sai do nome do ZIP, <Pasta>-v<versão>.zip)
//   <Pasta>/ROADMAP.md     -> progresso por área e etapas (blocos gerados por "lotes.py estado")
//   <Pasta>/README.md      -> mudanças de cada versão (seção "Mudanças")
//   API de releases        -> launcher mais novo (tag v<versão>) para o botão de download
// Para testar com os arquivos locais: sirva a raiz do repositório e abra docs/index.html?base=/
'use strict';

const REPO = 'Fallcon947/traducoes-jogos-pt-br-ia';
const BASE = new URLSearchParams(location.search).get('base') || `https://raw.githubusercontent.com/${REPO}/main/`;
const GITHUB = `https://github.com/${REPO}`;

const esc = s => s.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

// Markdown de uma linha: `código`, **negrito**, [texto](link). Links relativos apontam para o arquivo no GitHub.
function inline(md, pasta = '') {
  let h = esc(md.replace(/<!--.*?-->/g, ''));
  h = h.replace(/`([^`]+)`/g, '<code>$1</code>');
  h = h.replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>');
  h = h.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (m, t, url) => {
    if (!/^[a-z]+:/.test(url)) url = `${GITHUB}/blob/main/${pasta ? pasta + '/' : ''}${url.replace(/&amp;/g, '&')}`;
    return `<a href="${url}">${t}</a>`;
  });
  return h;
}

const data = iso => { const [a, m, d] = iso.split('-'); return `${d}/${m}/${a}`; };
const numero = s => parseFloat(String(s).replace(/\./g, '').replace(',', '.')) || 0;
const mb = b => (b / 1048576).toLocaleString('pt-BR', { maximumFractionDigits: b < 10485760 ? 1 : 0 }) + ' MB';

async function texto(caminho) {
  const r = await fetch(BASE + caminho, { cache: 'no-cache' });
  if (!r.ok) throw new Error(`${caminho}: ${r.status}`);
  return r.text();
}

// Linhas da tabela "Jogos" do README da raiz: | Nome (Plataforma) | versão | 86,8% <!-- progresso:PGR --> | links |
function lerJogos(readme) {
  const jogos = [];
  for (const linha of readme.split('\n')) {
    const m = linha.match(/^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([\d,]+%)\s*<!-- progresso:([^ ]+) -->/);
    if (!m) continue;
    const nome = m[1].match(/^(.*?)\s*\(([^)]+)\)$/);
    jogos.push({ nome: nome ? nome[1] : m[1], plataforma: nome ? nome[2] : '', resumo: m[2], pct: m[3], pasta: m[4] });
  }
  return jogos;
}

function lerRoadmap(md) {
  const r = { areas: [], etapas: [] };
  const bloco = md.split('<!-- estado:inicio')[1]?.split('<!-- estado:fim -->')[0] || '';
  for (const l of bloco.split('\n')) {
    const c = l.split('|').map(x => x.trim());
    if (c.length > 6 && /\d%$/.test(c[2])) r.areas.push({ area: c[1], pct: c[2], textos: c[3], pend: c[4] });
  }
  const tarefas = md.split(/^# Tarefas completáveis/m)[1]?.split('<!-- mapa:inicio')[0] || '';
  for (const sec of tarefas.split(/^## /m).slice(1)) {
    const m = sec.match(/^(\d+)\.\s+(.*)/);
    if (!m) continue;
    const [titulo, ...resto] = m[2].split(' — ');
    const marcas = [...sec.matchAll(/<!-- etapa:([^>]*?)-->(.*?)<!-- \/etapa -->/g)].map(x => ({ prefixos: x[1].trim(), texto: x[2] }));
    r.etapas.push({ n: m[1], titulo, estado: resto.join(' — '), geral: marcas[0], partes: marcas.slice(1) });
  }
  return r;
}

function lerMudancas(md) {
  const sec = md.split(/^## Mudanças/m)[1]?.split(/^## /m)[0] || '';
  return sec.split('\n').filter(l => l.startsWith('- ')).map(l => l.slice(2));
}

// "**Progresso:** 25,5% (…)" -> % para a barrinha
const pctDe = t => (t.match(/(\d+(?:,\d+)?)%/) || [0, '0'])[1].replace(',', '.') * 1;

function barraEtapa(texto) {
  const p = pctDe(texto);
  return `<div class="mini${p < 100 ? ' parcial' : ''}"><i style="width:${p}%"></i></div>`;
}

// Ícone do jogo (<Pasta>/icone.png); sem ele, as iniciais do nome.
function icone(j, classe) {
  const iniciais = esc(j.nome.split(/\s+/).filter(p => /^[A-Z0-9]/i.test(p)).slice(0, 2).map(p => p[0]).join('').toUpperCase());
  return `<span class="${classe}"><img src="${BASE}${j.pasta}/icone.png" alt="" onerror="this.replaceWith(Object.assign(document.createElement('b'),{textContent:'${iniciais}'}))"></span>`;
}

// Card da tela inicial: ícone, nome, % atual e data da última atualização. Abre o detalhe (#<Pasta>).
function card(j) {
  const v = j.versoes[0];
  return `<a class="card" href="#${encodeURIComponent(j.pasta)}">
    ${icone(j, 'card-icone')}
    <span class="card-nome">${esc(j.nome)}<small>${esc(j.plataforma)}</small></span>
    <span class="card-pct">${esc(j.pct)}<small>traduzido</small></span>
    <span class="card-data">${v ? `Atualizada em ${data(v.atualizado_em)}` : 'Ainda sem versão publicada'}</span>
  </a>`;
}

function detalhe(j) {
  const { versoes, roadmap, mudancas } = j;
  const v = versoes[0];
  const pct = numero(j.pct);
  const etiquetas = v ? [`Tradução v${v.traducao}`, `Jogo ${v.jogo}`, `Atualizada em ${data(v.atualizado_em)}`] : [j.resumo];
  const etapas = roadmap.etapas.map(e => {
    const sub = e.partes.map(p => `<div class="sub"><code>${esc(p.prefixos)}</code>: ${inline(p.texto.replace('**Progresso:** ', ''))}</div>`).join('');
    const prog = e.geral ? `<div class="prog">${inline(e.geral.texto.replace('**Progresso:** ', ''))}</div>${barraEtapa(e.geral.texto)}` : '';
    return `<li><div class="titulo">${e.n}. ${inline(e.titulo, j.pasta)}</div>` +
      (e.estado ? `<div class="estado">${inline(e.estado)}</div>` : '') + prog + sub + '</li>';
  }).join('');
  const areas = roadmap.areas.map(a => `<tr><td>${esc(a.area)}</td><td class="num">${esc(a.pct)}</td>` +
    `<td class="num">${esc(a.textos)}</td><td class="num">${esc(a.pend)}</td></tr>`).join('');
  const historico = versoes.map(x => `<li><b>v${esc(x.traducao)}</b> · ${data(x.atualizado_em)} · jogo ${esc(x.jogo)}</li>`).join('');
  const lista = itens => `<ul class="mudancas">${itens.map(m => `<li>${inline(m, j.pasta)}</li>`).join('')}</ul>`;
  return `<a class="voltar" href="#">← Todos os jogos</a>
  <article class="jogo">
    <div class="jogo-topo">
      ${icone(j, 'detalhe-icone')}
      <div class="jogo-titulo"><h2>${esc(j.nome)}</h2><span class="plataforma">${esc(j.plataforma)}</span></div>
      <span class="pct">${esc(j.pct)}</span>
    </div>
    <div class="barra" role="progressbar" aria-valuenow="${pct}" aria-valuemin="0" aria-valuemax="100" aria-label="Traduzido"><i style="width:${pct}%"></i></div>
    <div class="versao">${etiquetas.map(t => `<span class="etiqueta">${esc(t)}</span>`).join('')}</div>
    ${v ? `<p class="conteudo">${esc(v.conteudo)}</p>` : ''}
    ${mudancas.length ? `<details open><summary>Novidades</summary>${lista(mudancas.slice(0, 3))}
      ${mudancas.length > 3 ? `<details><summary>Versões anteriores</summary>${lista(mudancas.slice(3))}</details>` : ''}</details>` : ''}
    ${etapas ? `<details open><summary>Etapas da tradução</summary><ul class="etapas">${etapas}</ul></details>` : ''}
    ${areas ? `<details><summary>Progresso por área</summary><div class="tabela"><table><thead><tr><th>Área</th><th class="num">%</th><th class="num">Traduzidos / total</th><th class="num">Pendentes</th></tr></thead><tbody>${areas}</tbody></table></div></details>` : ''}
    ${historico ? `<details><summary>Versões publicadas</summary><ul class="mudancas">${historico}</ul></details>` : ''}
    <div class="links"><a href="${GITHUB}/blob/main/${j.pasta}/README.md">Leia-me</a>
      <a href="${GITHUB}/blob/main/${j.pasta}/ROADMAP.md">Roadmap</a>
      <a href="${GITHUB}/blob/main/${j.pasta}/ROADMAP.md#mapa-por-arquivo">O que falta, arquivo por arquivo</a></div>
  </article>`;
}

let JOGOS = null;

// Sem "#<Pasta>" no endereço: os cards. Com ele: só o detalhe daquele jogo (o botão Voltar do navegador volta aos cards).
function mostrar() {
  const lista = document.getElementById('lista');
  const det = document.getElementById('detalhe');
  if (!JOGOS) return;
  const pasta = decodeURIComponent(location.hash.slice(1));
  const j = JOGOS.find(x => x.pasta === pasta);
  if (j) {
    det.innerHTML = detalhe(j);
    lista.hidden = true;
    det.hidden = false;
    document.title = `${j.nome} — Traduções PT-BR`;
    det.scrollIntoView({ block: 'start' });
  } else {
    const vindoDoDetalhe = !det.hidden;
    lista.hidden = false;
    det.hidden = true;
    if (vindoDoDetalhe) document.getElementById('jogos').scrollIntoView({ block: 'center' });
    det.innerHTML = '';
    document.title = 'Traduções PT-BR — jogos traduzidos para o português do Brasil';
  }
}

async function carregarJogos() {
  const alvo = document.getElementById('jogos');
  try {
    const [readme, catalogo] = await Promise.all([texto('README.md'), texto('catalogo.json').then(JSON.parse)]);
    const porPasta = {};
    for (const entradas of Object.values(catalogo.jogos || {})) {
      for (const e of entradas) {
        const pasta = (e.url || '').split('/').pop().replace(/-v[\d.]+\.zip$/, '');
        (porPasta[pasta] ||= []).push(e);
      }
    }
    JOGOS = await Promise.all(lerJogos(readme).map(async j => {
      const [roadmap, mudancas] = await Promise.all([
        texto(`${j.pasta}/ROADMAP.md`).then(lerRoadmap).catch(() => ({ areas: [], etapas: [] })),
        texto(`${j.pasta}/README.md`).then(lerMudancas).catch(() => []),
      ]);
      const versoes = (porPasta[j.pasta] || []).sort((a, b) => b.atualizado_em.localeCompare(a.atualizado_em) || numero(b.traducao) - numero(a.traducao));
      return { ...j, versoes, roadmap, mudancas };
    }));
    JOGOS.sort((a, b) => a.nome.localeCompare(b.nome, 'pt-BR'));
    alvo.innerHTML = JOGOS.map(card).join('') || '<p class="fraco">Nenhum jogo encontrado.</p>';
    document.getElementById('atualizado').textContent = `Dados lidos do repositório em ${new Date().toLocaleString('pt-BR')}`;
    mostrar();
  } catch (e) {
    alvo.innerHTML = `<p class="erro">Não foi possível carregar o progresso agora (${esc(e.message)}). Veja no <a href="${GITHUB}">GitHub</a>.</p>`;
  }
}

window.addEventListener('hashchange', mostrar);

async function carregarLauncher() {
  const botao = document.getElementById('baixar');
  const info = document.getElementById('baixar-info');
  try {
    const r = await fetch(`https://api.github.com/repos/${REPO}/releases?per_page=50`);
    if (!r.ok) throw new Error(r.status);
    const rel = (await r.json()).find(x => /^v\d/.test(x.tag_name) && !x.draft && !x.prerelease);
    const zip = rel && rel.assets.find(a => a.name.endsWith('.zip'));
    if (!zip) throw new Error('sem release');
    botao.href = zip.browser_download_url;
    botao.textContent = `Baixar o launcher ${rel.tag_name}`;
    info.textContent = `Windows · ${zip.name} · ${mb(zip.size)} · ${data(rel.published_at.slice(0, 10))}`;
  } catch (e) {
    info.textContent = 'Windows · a página de releases tem a versão mais nova';
  }
}

carregarLauncher();
carregarJogos();
