#!/usr/bin/env python3
"""
PCP Enfestos v2.15.1
Changelog:
  v2.15.1 - "Exemplo Charth" nao apaga mais o cadastro de cores (o exemplo so
            mostra as cores dele na tela, sem salvar no cadastro).
  v2.15.0 - MOTOR EXATO + ALOCADOR DE MENOR COMPRA + CONFIABILIDADE.
            (1) Plano de 1 referencia com motor exato (folhas exatas por cor,
            todos os mapas): menos enfestos e menos desvio onde o motor antigo
            errava (ex.: 3 -> 2 enfestos); opcoes "menos enfestos", "1 enfesto a
            mais" (se reduzir o desvio) e "mapas mais cheios" (para aprovar),
            com selo de otimo provado; busca dividida entre os nucleos. O motor
            antigo segue como reserva (config "motor_single": "classico").
            (2) Multi-ref: avisos honestos, folhas exatas, desempate por desvio.
            (3) Alocacao de rolos procura a menor compra (busca exata com poucos
            mapas, busca local com muitos); "alocacao_exata": false desliga.
            (4) Confiabilidade: plano desatualizado nao vai para a alocacao,
            exportar certo, aviso de linhas do PDF e de bibliotecas faltando,
            download com qualquer nome, Continuar e Limpar corrigidos, release
            so publica com a suite de testes verde.
  v2.14.0 - Alocacao de rolos: (1) Ponta FISICA -- a coluna Ponta passa a ser
            nominal - usado (a folga de incerteza segue limitando o
            planejamento contra o comp_seguro, mas nao e mais descontada da
            sobra reportada); (2) a alocacao prefere abrir MENOS rolos
            (desempate por numero de rolos + refinamento que tenta cobrir a
            demanda com os k maiores rolos); (3) a tabela de sobras lista
            APENAS os rolos utilizados -- os demais viram o contador
            "rolos nao utilizados" (por cor e no resumo geral), inclusive
            rolos de cores fora do plano (com alerta); (4) default da folga
            de incerteza baixou de 3% para 1% (campo editavel na tela de
            alocacao; digitar 0 agora vale 0, nao volta ao default).
  v2.13.1 - Parser do Estoque Total (ROLOS) cobre TODAS as variantes reais do
            relatorio: (1) cabecalho de grupo SEM codigo numerico de artigo
            ("SPINATO RIGATO LUREX - AZUL NEVOA"); (2) relatorio filtrado sem
            NENHUM cabecalho de grupo -- a cor passa a ser extraida da propria
            linha do rolo (MATERIAL_NOME "ARTIGO - COR" embutido), que agora e
            o caminho primario, com guarda contra nomes quebrados de linha;
            (3) rolos com saldo 0 nao viram registro mas CONTAM no totalizador
            "N rolos" do PDF (antes disparavam falso aviso de contagem).
            Caso real que motivou: ESTOQUE SPINATO RIGATO LUREX lia 0 de 45
            rolos; agora le 33 com saldo + 12 zerados, contagem batendo.
  v2.13.0 - VERSOES/RESTAURACAO + PLANO PORTATIL + ESTOQUE DE ROLOS + LOTE.
            (1) Snapshot permanente de CADA versao que roda na maquina
            (dados/_versoes/vX.Y.Z.zip) e restauracao pela secao "Versoes" da
            UI: da para voltar a qualquer versao anterior, para sempre; apos
            restaurar, o auto-update fica pausado ate ser reativado (senao a
            proxima abertura desfaria a restauracao); update manual continua
            funcionando. (2) Plano de corte portatil (.plano.json, formato
            ADICIONAL -- as planilhas .xlsx nao mudaram): salvar, listar,
            carregar e importar um plano calculado em outro dia so para alocar
            rolos, sem recalcular (rotas /salvar_plano, /planos_salvos,
            /carregar_plano, /importar_plano; salvo tambem automaticamente ao
            exportar a planilha). (3) Importacao de rolos do ERP pela UI, com
            os DOIS formatos de PDF do Vexta (Reserva de Tecidos e Estoque
            Total/ROLOS, deteccao automatica pelo conteudo); parser da Reserva
            reescrito para o layout real (artigos alfanumericos ou sem codigo,
            cores com codigo numerico, tabela cruzando pagina); metadados de
            cada rolo (nº, lote, LARGURA, cor do fornecedor) preservados ate o
            resultado na UI, no Excel e no relatorio de impressao; vinculo de
            equivalencia cor-fornecedor -> cor comercial na propria tela
            (fica salvo em dados/mapa_cores.json). (4) Botao "Considerar
            Lote" na alocacao: tenta atender cada cor com UM lote; se nao der,
            usa o menor numero de lotes (busca exata por tamanho de combinacao
            com poda + fallback greedy); desempate por menos larguras
            distintas e menor sobra; alertas quando mistura lote ou largura.
  v2.12.0 - VELOCIDADE + AGRUPAMENTO DE VERDADE + ALOCACAO EXPLICADA.
            (1) Paralelismo real: solves rodam em PROCESSOS workers
            (engine/paralelo.py) com prioridade de CPU elevada; a UI dispara
            individuais e grupos em ondas paralelas (multi-ref de 6 refs:
            ~1h -> minutos). (2) Solver single-ref para assim que o primeiro
            nivel completo tem opcoes suficientes (era ~140s/ref perdidos
            varrendo o nivel seguinte inteiro a toa). (3) Multi-ref v2:
            piso de capacidade (prova matematica descarta niveis/grupos
            impossiveis em ms), pool de composicoes CONJUNTAS (vetores de
            pecas x splits pela grade), combinacoes com repeticao, folhas
            exatas por propagacao de intervalos e BUSCA LOCAL guiada por
            violacao (multiref_local.py) -- acha agrupamentos que o pool
            estatico nunca continha (caso real: 3 pares "sem solucao" na
            v2.11 combinam com 4 enfestos, provado por solver exato).
            (4) Alocador de rolos v3: atribuicao por mochila (DP) por rolo
            reduz a compra recomendada (caso real: 1.453,8m -> 1.203,6m);
            KPI de reaproveitamento honesto (so conta sobra que nao servia
            mais ao mapa anterior); bloco "resumo_compra" por cor e total
            (necessario vs disponivel util vs falta liquida vs fragmentacao)
            na UI e no Excel -- a compra agora vem com a conta explicada.
  v2.11.0 - Frentes A-F + F-1, e Frente C REFORMULADA. A: download duplicado corrigido,
            resultado some ao mudar parametro, todos os params no Excel. B: rolos em celulas
            (Tab/colar), % nas tolerancias especiais. C -- ALOCADOR "ENFESTO POR ENFESTO":
            por cor, corta o mapa mais longo primeiro e reaproveita a ponta que sobra como
            CAMADA INTEIRA de um enfesto mais curto (so camada inteira, sem emenda, margem
            1x/enfesto, greedy). Saida por enfesto + fontes (ponta reaproveitada marcada),
            resumo por rolo, KPI "tecido economizado"; re-entrada do comprimento real do
            Audaces; relatorio de alocacao para impressao. Substitui o "corte separado"
            antigo (engine/reaproveitamento.py removido). D: pesos de eficiencia placebo
            removidos; desempate por desvio relativo. E: multi-aba segura (progresso por
            job_id + fila). F: logs rotativos, escrita atomica, validacao de entrada, https
            no auto-update. F-1: estado global do solver removido (historicos/resume via params).
  v2.10.1 - FIX CRITICO do auto-update: o PCP_Enfestos.vbs chamava main.py direto,
            pulando o launcher.py (onde mora o auto-update) -> a fabrica nunca
            atualizava sozinha. Agora o VBS chama launcher.py. Esta versao precisa
            chegar a fabrica UMA vez manualmente (recopiar a pasta / re-rodar INSTALAR
            ou editar a linha do VBS); dai em diante as atualizacoes fluem sozinhas.
  v2.10.0 - Multi-ref MUITO mais rapido (branch-and-bound): calcula individuais
            primeiro e limita a busca de cada grupo combinado a n_mapas < baseline
            (combinar so vale se reduzir enfestos). Caso real: 30min -> ~3min, mesma
            solucao otima. Export "todas as partes" num unico .zip (/exportar_particao)
            -- antes o navegador descartava downloads simultaneos e so 1 parte baixava.
            Alocacao de rolos agora abre apos calculo multi-ref e agrega TODOS os grupos
            (comp_camada_m explicito por mapa para enfestos combinados).
  v2.9.0 - Multi-ref: corrigido crash do solver combinado (total_pecas somava dict_values).
           Cache persistente de resultados (recalculo identico instantaneo) + aprendizado
           de tempos (ETA realista, melhora com o uso). Tetos de tempo adaptativos por
           complexidade (mantem 240xn como teto so ate aprender). Rota GET /aprendizado.
           Alocacao de rolos: parse unico de comprimentos (corrige deficit inflado) e
           reset que fecha o painel (fix no frontend interface.html).
  v2.8.0 - Alocador de rolos (FFD adaptado, margem por sub-enfesto, ponta como estoque).
           Import do controle de rolos do ERP Vexta (PDF) com mapeamento de cor.
           Auto-update via GitHub Releases.
  v2.7.0 - Multi-ref: testa TODOS os agrupamentos possíveis (pares, trios, todos juntos).
           Avalia todos os particionamentos e exibe a combinação ótima com tabela comparativa.
           Timeout individual max=180s; agrupamento = min(360, t×n_refs).
  v2.6.1 - Multi-ref: cada ref recebe timeout completo; combinado usa timeout/3.
  v2.6.0 - Zombie fix (netstat+taskkill). Cor salva sem prefixo REF| (split|[-1]).
  v2.4.0 - Solver: premissa principal = menos enfestos. hi=0 via check_viavel.
  v2.3.1 - Solver corrigido. Persistência de parâmetros e cores. Progresso real.
  v2.3.0 - Shutdown via botão, VBS robusto
  v2.1.0 - Múltiplas refs, upload, cores salvas
  v2.0.0 - Interface HTML, solver otimizado
"""

import json, os, sys, threading, webbrowser, base64, time, signal, subprocess
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer, ThreadingHTTPServer
from urllib.parse import urlparse

BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

VERSION      = "2.15.1"
CORES_FILE        = os.path.join(BASE_DIR, "dados", "cores_salvas.json")
PARAMS_FILE       = os.path.join(BASE_DIR, "dados", "parametros_salvos.json")
PID_FILE          = os.path.join(BASE_DIR, "dados", "servidor.pid")
MAPA_CORES_FILE   = os.path.join(BASE_DIR, "dados", "mapa_cores.json")
HISTORICO_FILE    = os.path.join(BASE_DIR, "dados", "historico_solucoes.json")
CACHE_FILE        = os.path.join(BASE_DIR, "dados", "cache_planos.json")
TEMPOS_FILE       = os.path.join(BASE_DIR, "dados", "tempos_aprendidos.json")

import logging
from logging.handlers import RotatingFileHandler

def _setup_logger():
    lg = logging.getLogger("pcp")
    if lg.handlers:
        return lg
    lg.setLevel(logging.INFO)
    # v2.12: os workers do pool (spawn) reimportam este modulo (__mp_main__).
    # Eles NAO podem abrir o pcp.log — 12 handles no mesmo arquivo quebram a
    # rotacao do RotatingFileHandler no Windows e o servidor perde os logs.
    import multiprocessing as _mp0
    if _mp0.parent_process() is not None:
        lg.addHandler(logging.NullHandler())
        return lg
    log_dir = os.path.join(BASE_DIR, "dados", "logs")
    os.makedirs(log_dir, exist_ok=True)
    h = RotatingFileHandler(os.path.join(log_dir, "pcp.log"),
                            maxBytes=1_000_000, backupCount=3, encoding="utf-8")
    h.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    lg.addHandler(h)
    return lg

_log = _setup_logger()

# Importações lazy para evitar erro de startup
def _importar():
    global resolver, calcular_limites_grade, exportar_xlsx, parse_arquivo, extrair_grade_de_imagem
    global resolver_multiref, exportar_multiref_xlsx
    global alocar_rolos_fn, exportar_alocacao_xlsx
    global obter_fonte_rolos, aplicar_mapa_cores, resolver_cor_fn, adicionar_mapeamento_fn
    global carregar_mapa_cores, salvar_mapa_cores_fn
    global checar_atualizacao_fn, sinalizar_update_fn
    global CachePlanos, assinatura_calc
    global paralelo, MOTOR_EXATO_ID, MOTOR_MULTIREF_ID
    from engine import paralelo
    from engine.solver_exato        import MOTOR_ID as MOTOR_EXATO_ID
    from engine.solver              import resolver
    from engine.cache_planos        import CachePlanos, assinatura as assinatura_calc
    from engine.tolerancia          import calcular_limites_grade
    from exportar.export_xlsx       import exportar as exportar_xlsx
    from exportar.export_xlsx       import exportar_multiref as exportar_multiref_xlsx
    from exportar.export_xlsx       import exportar_alocacao as exportar_alocacao_xlsx
    from exportar.upload_parser     import parse_arquivo
    from exportar.upload_parser_img import extrair_grade_de_imagem
    from engine.solver_multiref     import resolver_multiref
    from engine.solver_multiref     import MOTOR_ID as MOTOR_MULTIREF_ID
    from engine.alocador_rolos      import alocar_rolos as alocar_rolos_fn
    from engine.import_rolos.registry   import obter_fonte as obter_fonte_rolos
    global aplicar_mapa_registros_fn
    from engine.import_rolos.mapa_cores import (
        aplicar_mapa  as aplicar_mapa_cores,
        aplicar_mapa_registros as aplicar_mapa_registros_fn,
        resolver_cor  as resolver_cor_fn,
        adicionar_mapeamento as adicionar_mapeamento_fn,
        carregar_mapa as carregar_mapa_cores,
        salvar_mapa   as salvar_mapa_cores_fn,
    )
    from updater import checar_atualizacao as checar_atualizacao_fn
    from updater import sinalizar_update_pendente as sinalizar_update_fn
    global versoes_mod, planos_mod
    import versoes as versoes_mod
    from engine import planos as planos_mod

_importar()

# Cache persistente de resultados + tempos aprendidos (ETA realista).
# Recalculo identico -> instantaneo; previsao de tempo melhora com o uso.
_CACHE = CachePlanos(CACHE_FILE, TEMPOS_FILE)


def _bucket_single(grade, motor=None):
    """Chave de complexidade para aprender o tempo de um calculo de 1 referencia.
    Leva a revisao do motor (o classico fica sem sufixo): tempos de um motor
    nao servem de teto para outro."""
    return f"indiv:{len(grade)}c" + (f":{motor}" if motor else "")


def _bucket_grupo(n_refs, n_cores):
    """Chave de complexidade para aprender o tempo de um calculo combinado."""
    return f"grupo:{n_refs}r:{n_cores}c:{MOTOR_MULTIREF_ID}"


def _sufixos_tempos(cfg):
    """Sufixos que a tela soma as chaves de tempo aprendido (ver _bucket_*)."""
    exato = str(cfg.get("motor_single", "exato")).strip().lower() != "classico"
    return {"sufixo_indiv": f":{MOTOR_EXATO_ID}" if exato else "",
            "sufixo_grupo": f":{MOTOR_MULTIREF_ID}"}


def _content_disposition(nome):
    """Cabecalho de download que aceita qualquer nome de arquivo. O http.server
    so envia cabecalhos em latin-1: travessao ou emoji no nome da referencia
    quebravam o download. Vai um nome ASCII de reserva em filename e o nome
    real em UTF-8 em filename* (RFC 6266), que os navegadores preferem."""
    import unicodedata
    from urllib.parse import quote
    reserva = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode("ascii")
    reserva = reserva.replace('"', "").replace("\\", "") or "arquivo"
    return f"attachment; filename=\"{reserva}\"; filename*=UTF-8''{quote(nome)}"


def _libs_faltando():
    """Bibliotecas do requirements.txt que nao estao instaladas nesta maquina.
    Sem elas o sistema perde recurso (numpy: busca local do multi-ref;
    pdfplumber: importar rolos do PDF; openpyxl: exportar Excel) -- a tela
    avisa em vez de perder em silencio. O auto-update nao instala bibliotecas."""
    import importlib.util
    return [n for n in ("numpy", "pdfplumber", "openpyxl")
            if importlib.util.find_spec(n) is None]


def _ensure_dados():
    os.makedirs(os.path.join(BASE_DIR, "dados"), exist_ok=True)
    os.makedirs(os.path.join(BASE_DIR, "dados", "resultados"), exist_ok=True)

def carregar_config():
    with open(os.path.join(BASE_DIR, "config.json"), encoding="utf-8") as f:
        return json.load(f)

def carregar_cores_salvas():
    if os.path.exists(CORES_FILE):
        with open(CORES_FILE, encoding="utf-8") as f:
            return json.load(f)
    return []

def _salvar_json_atomico(caminho, data):
    """Escreve JSON de forma atomica (.tmp + os.replace) para evitar corrupcao
    se o processo morrer no meio da escrita."""
    tmp = caminho + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, caminho)

def _num(p, key, default, tipo=float):
    """Coerce p[key] para tipo; em entrada invalida/ausente, devolve default
    (evita 500 cru por texto no campo)."""
    try:
        return tipo(p.get(key, default))
    except (TypeError, ValueError):
        return default

def salvar_cores_arquivo(cores):
    _ensure_dados()
    _salvar_json_atomico(CORES_FILE, sorted(set(c.upper() for c in cores if c)))

def carregar_params_salvos():
    if os.path.exists(PARAMS_FILE):
        with open(PARAMS_FILE, encoding="utf-8") as f:
            return json.load(f)
    return {}

def salvar_params(params):
    _ensure_dados()
    _salvar_json_atomico(PARAMS_FILE, params)

def gravar_pid():
    _ensure_dados()
    with open(PID_FILE, "w") as f:
        f.write(str(os.getpid()))


# ── Aprendizado histórico ──────────────────────────────────────────────────

def _fingerprint_grade(grade_total: dict, tamanhos: list) -> str:
    """Identifica uma grade pela distribuição proporcional de tamanhos (±5%)."""
    total = sum(grade_total.get(t, 0) for t in tamanhos)
    if total == 0:
        return "vazio"
    partes = []
    for t in tamanhos:
        pct = round(grade_total.get(t, 0) / total * 20) * 5  # arredonda para múltiplo de 5%
        if pct > 0:
            partes.append(f"{t}={pct}")
    return ",".join(partes)

def carregar_historico(fingerprint: str) -> list:
    """Retorna os mapas históricos da melhor solução para esta grade."""
    if not os.path.exists(HISTORICO_FILE):
        return []
    try:
        with open(HISTORICO_FILE, encoding="utf-8") as f:
            historico = json.load(f)
        entrada = historico.get(fingerprint)
        if not entrada:
            return []
        return entrada.get("mapas", [])
    except Exception:
        return []

def salvar_historico(fingerprint: str, mapas_vencedores: list, desvio: int):
    """Salva ou atualiza a melhor solução para esta grade no histórico."""
    _ensure_dados()
    historico = {}
    if os.path.exists(HISTORICO_FILE):
        try:
            with open(HISTORICO_FILE, encoding="utf-8") as f:
                historico = json.load(f)
        except Exception:
            historico = {}

    entrada_atual = historico.get(fingerprint, {})
    desvio_atual = entrada_atual.get("desvio", 9999)

    # Só atualiza se esta solução for melhor (menor desvio)
    if desvio < desvio_atual:
        historico[fingerprint] = {
            "mapas": mapas_vencedores,
            "desvio": desvio,
            "n_mapas": len(mapas_vencedores),
        }
        _salvar_json_atomico(HISTORICO_FILE, historico)

# ──────────────────────────────────────────────────────────────────────────

def remover_pid():
    try: os.remove(PID_FILE)
    except: pass


# Progresso por job: cada aba (page load) tem seu JOB_ID; mensagens nao se misturam.
_progressos = {}                 # job_id -> list[str]
_progresso_lock = threading.Lock()
_PROGRESSO_MAX_JOBS = 50          # teto p/ nao crescer sem limite (GC simples)

# v2.12: os solves rodam em PROCESSOS workers (engine/paralelo.py) — o GIL
# impedia paralelismo real com threads e o antigo _calc_lock serializava tudo
# (multi-ref de 6 refs = 41 jobs em fila unica = ~1h). Agora varios jobs rodam
# ao mesmo tempo com prioridade de CPU elevada nos workers. O que precisa de
# protecao entre threads do servidor sao as ESCRITAS compartilhadas (params,
# cores, cache, historico) -> _io_lock.
_io_lock = threading.Lock()

def _reset_job(job_id):
    with _progresso_lock:
        _progressos[job_id] = []
        if len(_progressos) > _PROGRESSO_MAX_JOBS:
            for k in list(_progressos.keys())[:-_PROGRESSO_MAX_JOBS]:
                _progressos.pop(k, None)

def _add_progresso(job_id, msg):
    with _progresso_lock:
        _progressos.setdefault(job_id, []).append(msg)

def _drain_job(job_id):
    with _progresso_lock:
        msgs = _progressos.get(job_id, [])
        _progressos[job_id] = []
        return msgs


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def _send(self, code, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, html):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(html)))
        # Nunca cachear a pagina: apos o auto-update, o navegador precisa buscar
        # o interface.html novo (senao a fabrica ve o front antigo ate limpar cache).
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        self.end_headers()
        self.wfile.write(html)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET,POST,OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        path = urlparse(self.path).path
        if path in ("/", "/index.html"):
            with open(os.path.join(BASE_DIR, "interface.html"), "rb") as f:
                html = f.read()
            # Injeta a versao real no header ({{VERSION}}) para nunca desatualizar:
            # o header ja nasce correto na primeira renderizacao, sem depender do
            # fetch /versao (que continua como redundancia no window.onload).
            html = html.replace(b"{{VERSION}}", VERSION.encode("utf-8"))
            self._send_html(html)
        elif path == "/versao":
            self._send(200, {"versao": VERSION})
        elif path == "/cores":
            self._send(200, {"cores": carregar_cores_salvas()})
        elif path == "/params":
            self._send(200, carregar_params_salvos())
        elif path == "/config_pub":
            cfg = carregar_config()
            self._send(200, {"tem_api_key": bool(cfg.get("anthropic_api_key","").strip()),
                             "faltando": _libs_faltando()})
        elif path == "/progresso":
            from urllib.parse import parse_qs
            job = (parse_qs(urlparse(self.path).query).get("job") or [""])[0]
            self._send(200, {"msgs": _drain_job(job) if job else []})
        elif path == "/encerrar":
            self._send(200, {"ok": True})
            threading.Thread(target=_encerrar_servidor, daemon=True).start()
        elif path == "/mapa_cores":
            self._send(200, {"mapa": carregar_mapa_cores(MAPA_CORES_FILE)})
        elif path == "/checar_update":
            self._checar_update()
        elif path == "/versao_completa":
            self._send(200, {"versao": VERSION, "versao_local": VERSION})
        elif path == "/baixar":
            self._baixar_arquivo()
        elif path == "/aprendizado":
            # Tempos medianos aprendidos por classe de problema (para a ETA realista).
            # Sob _io_lock: registrar_tempo pode inserir chaves em paralelo (v2.12).
            with _io_lock:
                est = _CACHE.estimativas()
            self._send(200, {"tempos": est, **_sufixos_tempos(carregar_config())})
        elif path == "/paralelo":
            # Quantos solves simultaneos o backend suporta (p/ a UI dosar os fetches).
            self._send(200, {"workers": paralelo.n_workers()})
        elif path == "/versoes":
            # Snapshots locais + estado do auto-update (secao Versoes da UI).
            self._send(200, {
                "atual"               : VERSION,
                "pausado"             : versoes_mod.update_pausado(),
                "restauracao_pendente": versoes_mod.restauracao_pendente(),
                "versoes"             : versoes_mod.listar_versoes(),
            })
        elif path == "/planos_salvos":
            pasta = os.path.join(BASE_DIR, "dados", "resultados")
            self._send(200, {"planos": planos_mod.listar_planos(pasta)})
        else:
            self.send_response(404); self.end_headers()

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body   = self.rfile.read(length)
        path   = urlparse(self.path).path
        try:
            if   path == "/calcular":           self._calcular(json.loads(body))
            elif path == "/calcular_grupo":     self._calcular_grupo(json.loads(body))
            elif path == "/exportar":           self._exportar(json.loads(body))
            elif path == "/exportar_multiref":  self._exportar_multiref(json.loads(body))
            elif path == "/exportar_particao":  self._exportar_particao(json.loads(body))
            elif path == "/salvar_cores":       self._salvar_cores(json.loads(body))
            elif path == "/salvar_params":      self._salvar_params(json.loads(body))
            elif path == "/upload":             self._upload(json.loads(body))
            elif path == "/upload_imagem":      self._upload_imagem(json.loads(body))
            elif path == "/alocar_rolos":       self._alocar_rolos(json.loads(body))
            elif path == "/exportar_alocacao":  self._exportar_alocacao(json.loads(body))
            elif path == "/importar_rolos":     self._importar_rolos(json.loads(body))
            elif path == "/salvar_mapa_cor":    self._salvar_mapa_cor(json.loads(body))
            elif path == "/sinalizar_update":   self._sinalizar_update(json.loads(body))
            elif path == "/restaurar_versao":   self._restaurar_versao(json.loads(body))
            elif path == "/cancelar_restauracao": self._cancelar_restauracao()
            elif path == "/reativar_update":    self._reativar_update()
            elif path == "/salvar_plano":       self._salvar_plano(json.loads(body))
            elif path == "/carregar_plano":     self._carregar_plano(json.loads(body))
            elif path == "/importar_plano":     self._importar_plano(json.loads(body))
            else: self._send(404, {"erro": "Rota nao encontrada"})
        except Exception as e:
            import traceback
            _log.error("Erro em %s: %s\n%s", path, e, traceback.format_exc())
            self._send(500, {"erro": "Erro interno no servidor. Detalhes no log (dados/logs/pcp.log).",
                             "status": "erro"})

    def _calcular(self, p):
        cfg = carregar_config()
        cfg["consumo_peca_m"]              = _num(p, "consumo", 1.0645, float)
        cfg["mesa_comprimento_m"]          = _num(p, "mesa", 10.0, float)
        cfg["limite_folhas_padrao"]        = _num(p, "max_folhas", 70, int)
        cfg["num_opcoes_saida"]            = _num(p, "num_opcoes", 2, int)
        cfg["desvio_absoluto_padrao"]      = _num(p, "tol_abs", 4, int)
        cfg["desvio_percentual_padrao"]    = _num(p, "tol_pct", 20, int)
        cfg["criterio_combinacao"]         = p.get("criterio", "MIN")

        tamanhos   = p.get("tamanhos", ["PP","P","M","G"])
        grade      = {cor: {t: int(v) for t,v in tms.items()}
                      for cor, tms in p.get("grade", {}).items()}
        regras      = p.get("regras_especiais", {})
        referencia  = p.get("referencia", "REF")
        timeout     = _num(p, "timeout", 120, int)
        min_n_mapas = _num(p, "min_n_mapas", 1, int)
        skip_combos = _num(p, "skip_combos", 0, int)
        job_id      = p.get("job_id", "default")
        _log.info("calcular ref=%s job=%s", referencia, job_id)

        # Salvar parâmetros usados para próxima sessão.
        # timeout: persiste o valor DIGITADO na UI (timeout_ui), nao o orcamento
        # efetivo desta chamada -- no modo multi-ref cada ref roda com um timeout
        # estrangulado (tI), que nao deve virar o padrao salvo. Sem timeout_ui
        # (single-ref), o proprio timeout ja e o valor da UI.
        with _io_lock:
            salvar_params({
                "consumo": p.get("consumo", 1.0645),
                "mesa": p.get("mesa", 10.0),
                "max_folhas": p.get("max_folhas", 70),
                "num_opcoes": p.get("num_opcoes", 2),
                "tol_abs": p.get("tol_abs", 4),
                "tol_pct": p.get("tol_pct", 20),
                "criterio": p.get("criterio", "MIN"),
                "timeout": _num(p, "timeout_ui", timeout, int),
                "tamanhos": tamanhos,
                "regras_especiais": regras,
            })

            # Salvar cores usadas (extrair só a cor, sem prefixo "Ref|Cor")
            cores_brutas = list(grade.keys())
            cores_limpas = list({c.split("|")[-1] for c in cores_brutas})
            # Cores que so estao na tela por causa do "Exemplo Charth" nao
            # entram no cadastro (a tela manda a lista em cores_nao_salvar).
            nao_salvar = p.get("cores_nao_salvar")
            if isinstance(nao_salvar, list):
                ignorar = {str(c).upper() for c in nao_salvar if c}
                cores_limpas = [c for c in cores_limpas if c.upper() not in ignorar]
            cores_usadas = cores_limpas + carregar_cores_salvas()
            salvar_cores_arquivo(cores_usadas)

        limites  = calcular_limites_grade(grade, tamanhos, cfg, regras)

        # ── Cache: recalculo identico e instantaneo ──────────────────────────
        # Assinatura = definicao do problema (sem timeout, que so muda o orcamento
        # de busca). So usa cache em calculo fresco (nao em retomada via "Continuar").
        usa_cache = (min_n_mapas == 1 and skip_combos == 0)
        # Motor do single-ref: "exato" (padrao) ou "classico" (config.json ->
        # "motor_single"). O exato entra na assinatura do cache para que planos
        # calculados pelo motor antigo nao sejam devolvidos no lugar dos novos.
        usa_exato = str(cfg.get("motor_single", "exato")).strip().lower() != "classico"
        _sig_payload = {
            "tipo": "single", "grade": grade, "consumo": cfg["consumo_peca_m"],
            "mesa": cfg["mesa_comprimento_m"], "max_folhas": cfg["limite_folhas_padrao"],
            "num_opcoes": cfg["num_opcoes_saida"], "tol_abs": cfg["desvio_absoluto_padrao"],
            "tol_pct": cfg["desvio_percentual_padrao"], "criterio": cfg["criterio_combinacao"],
            "tamanhos": tamanhos, "regras": regras,
        }
        if usa_exato:
            # O resultado do motor exato depende do tempo (prova, opcao de +1
            # enfesto): mais tempo pode melhorar, entao o timeout faz parte da chave.
            _sig_payload["motor"] = MOTOR_EXATO_ID
            _sig_payload["timeout"] = timeout
        sig = assinatura_calc(_sig_payload)
        if usa_cache:
            hit = _CACHE.obter(sig)
            if hit is not None:
                self._send(200, {**hit, "referencia": referencia, "cache": True,
                                 "log": ["Cache: resultado identico reaproveitado (instantaneo)."]})
                return

        # Calcular grade total e fingerprint para o histórico
        grade_total = {t: sum(grade[c].get(t, 0) for c in grade) for t in tamanhos}
        fp = _fingerprint_grade(grade_total, tamanhos)

        historicos = carregar_historico(fp)

        _reset_job(job_id)

        logs     = []
        def cb(msg):
            logs.append(msg)
            _add_progresso(job_id, msg)

        # v2.12: solve num processo worker (paralelismo real + prioridade de CPU;
        # o GIL impedia paralelismo com threads). Varios calculos podem rodar ao
        # mesmo tempo — um por worker do pool.
        _t0 = time.time()
        _kw_solve = dict(
            grade=grade, tamanhos=tamanhos, limites=limites, config=cfg,
            timeout_s=timeout, min_n_mapas=min_n_mapas, skip_combos=skip_combos,
            historicos=historicos)
        _caiu_no_classico = False
        if usa_exato:
            try:
                solucoes, _resume = paralelo.executar_solve("exato", _kw_solve, cb)
            except Exception as e:
                # O operador nunca fica sem plano: qualquer falha do motor novo
                # cai no motor classico (e o resultado nao e cacheado como exato).
                import traceback
                _log.error("Motor exato falhou em /calcular (%s); usando o classico.\n%s",
                           e, traceback.format_exc())
                cb("Motor exato indisponivel neste calculo; usando o motor classico.")
                _caiu_no_classico = True
                solucoes, _resume = paralelo.executar_solve("single", _kw_solve, cb)
        else:
            solucoes, _resume = paralelo.executar_solve("single", _kw_solve, cb)
        r_niveis = _resume.get('niveis_esgotados', [])
        r_prox   = _resume.get('proximo_n', 1)
        r_skip   = _resume.get('skip_combos', 0)
        # cortado = o prazo total interrompeu a busca: o resultado depende do tempo
        # (inconclusivo); nao entra no cache nem no tempo aprendido.
        _cortado = bool(_resume.get('cortado')) or r_skip > 0
        _elapsed = time.time() - _t0
        # Aprende o tempo real SO de buscas que terminaram (r_skip==0 = nao cortada
        # por timeout). Tempo de busca cortada enviesaria a mediana para baixo e o
        # teto adaptativo passaria a cortar buscas boas antes da hora.
        if usa_cache and r_skip == 0:
            with _io_lock:
                _CACHE.registrar_tempo(_bucket_single(grade, _resume.get("motor")), _elapsed)

        if not solucoes:
            self._send(200, {
                "erro": ("Tempo esgotado sem solução: resultado inconclusivo. Tente aumentar o timeout."
                         if _cortado else
                         "Nenhuma solução encontrada. Tente aumentar tolerância ou timeout."),
                "status": "tempo" if _cortado else "nao_achou",
                "niveis_esgotados": r_niveis,
                "proximo_n": r_prox,
                "skip_combos": r_skip,
                "log": logs,
            })
            return

        # Salvar melhor solução no histórico (aprendizado)
        melhor = solucoes[0]
        try:
            mapas_vencedores = melhor.get("mapas") or []
            # mapas pode ser lista de dicts ou lista de dicts com valores int
            desvio_melhor    = int(melhor.get("resumo", {}).get("desvio_total", 9999))
            if mapas_vencedores:
                with _io_lock:
                    salvar_historico(fp, mapas_vencedores, desvio_melhor)
        except Exception:
            pass  # nunca bloquear o resultado por falha no histórico

        def ser(o):
            if isinstance(o, dict): return {k: ser(v) for k,v in o.items()}
            if isinstance(o, list): return [ser(x) for x in o]
            if hasattr(o, "tolist"): return o.tolist()
            return o

        resp = {
            "solucoes"  : ser(solucoes),
            "tamanhos"  : tamanhos,
            "grade"     : grade,
            "limites"   : {c: {t: list(l) for t,l in ts.items()} for c,ts in limites.items()},
            "config"    : cfg,
            "versao"    : VERSION,
            "regras_especiais": regras,
            "motor"     : _resume.get("motor", "classico"),
            "status"    : "ok",
            "cortado"   : _cortado,
        }
        # Guarda no cache apenas se a busca foi completa (r_skip==0 = nao cortada
        # por timeout no meio de um nivel). Resultado parcial nunca e cacheado,
        # para que "Continuar" com mais tempo possa melhora-lo.
        if usa_cache and r_skip == 0 and not _caiu_no_classico:
            with _io_lock:
                _CACHE.guardar(sig, resp, _elapsed)
        self._send(200, {**resp, "referencia": referencia, "log": logs, "tempo_s": round(_elapsed, 2)})

    def _exportar(self, p):
        cfg      = p.get("config", carregar_config())
        solucoes = p.get("solucoes", [])
        grade    = p.get("grade", {})
        tamanhos = p.get("tamanhos", [])
        ref      = p.get("referencia", "REF")
        lims_raw = p.get("limites", {})
        limites  = {c: {t: tuple(l) for t,l in ts.items()} for c,ts in lims_raw.items()}
        consumo  = float(cfg.get("consumo_peca_m", 1.0645))
        for s in solucoes: s["consumo"] = consumo
        pasta   = os.path.join(BASE_DIR, "dados", "resultados")
        cfg["versao"]                = VERSION
        cfg["timeout"]               = p.get("timeout")
        cfg["tempo_processamento_s"] = p.get("tempo_s")
        cfg["regras_especiais"]      = p.get("regras_especiais", cfg.get("regras_especiais"))
        caminho = exportar_xlsx(solucoes, grade, tamanhos, limites, cfg, ref, pasta)
        self._send(200, {"caminho": caminho, "nome": os.path.basename(caminho)})

    def _salvar_cores(self, p):
        with _io_lock:
            salvar_cores_arquivo(p.get("cores", []))
        self._send(200, {"ok": True})

    def _salvar_params(self, p):
        # Salva apenas parâmetros da UI (não grade)
        with _io_lock:
            params_atuais = carregar_params_salvos()
            params_atuais.update(p)
            salvar_params(params_atuais)
        self._send(200, {"ok": True})

    def _upload(self, p):
        nome     = p.get("nome", "arquivo.xlsx")
        conteudo = base64.b64decode(p.get("dados", ""))
        self._send(200, parse_arquivo(nome, conteudo))

    def _upload_imagem(self, p):
        cfg     = carregar_config()
        api_key = cfg.get("anthropic_api_key", "").strip()
        b64data = p.get("dados", "")
        mime    = p.get("mime", "image/jpeg")
        self._send(200, extrair_grade_de_imagem(b64data, mime, api_key))

    def _calcular_grupo(self, p):
        """Solver multi-ref: cada ref tem sua própria composição no enfesto combinado."""
        cfg = carregar_config()
        cfg["mesa_comprimento_m"]          = _num(p, "mesa", 10.0, float)
        cfg["limite_folhas_padrao"]        = _num(p, "max_folhas", 70, int)
        cfg["num_opcoes_saida"]            = _num(p, "num_opcoes", 2, int)
        cfg["desvio_absoluto_padrao"]      = _num(p, "tol_abs", 4, int)
        cfg["desvio_percentual_padrao"]    = _num(p, "tol_pct", 20, int)
        cfg["criterio_combinacao"]         = p.get("criterio", "MIN")

        tamanhos    = p.get("tamanhos", ["PP","P","M","G"])
        timeout     = _num(p, "timeout", 120, int)
        n_mapas_max = _num(p, "n_mapas_max", 7, int)   # branch-and-bound: teto de enfestos
        refs_raw    = p.get("refs", [])
        referencia  = p.get("referencia", "Grupo")
        regras      = p.get("regras_especiais", {})
        job_id      = p.get("job_id", "default")
        _log.info("calcular_grupo ref=%s job=%s", referencia, job_id)

        # Calcula limites para cada ref com seu próprio consumo
        refs_data = []
        for r in refs_raw:
            consumo = _num(r, "consumo", 1.0645, float)
            grade   = {cor: {t: int(v) for t, v in tms.items()}
                       for cor, tms in r.get("grade", {}).items()}
            cfg_r = dict(cfg)
            cfg_r["consumo_peca_m"] = consumo
            limites = calcular_limites_grade(grade, tamanhos, cfg_r, regras)
            refs_data.append({
                "nome"   : r.get("nome", "Ref"),
                "grade"  : grade,
                "consumo": consumo,
                "limites": limites,
            })

        # Salvar cores usadas
        todas_cores = list({c for r in refs_data for c in r["grade"]})
        with _io_lock:
            salvar_cores_arquivo(todas_cores + carregar_cores_salvas())

        # ── Cache: agrupamento identico e instantaneo ───────────────────────
        sig = assinatura_calc({
            "tipo": "multiref",
            "refs": [{"grade": r["grade"], "consumo": r["consumo"]} for r in refs_data],
            "mesa": cfg["mesa_comprimento_m"], "max_folhas": cfg["limite_folhas_padrao"],
            "num_opcoes": cfg["num_opcoes_saida"], "tol_abs": cfg["desvio_absoluto_padrao"],
            "tol_pct": cfg["desvio_percentual_padrao"], "criterio": cfg["criterio_combinacao"],
            "tamanhos": tamanhos, "regras": regras, "n_mapas_max": n_mapas_max,
            "motor": MOTOR_MULTIREF_ID,
        })
        hit = _CACHE.obter(sig)
        if hit is not None:
            self._send(200, {**hit, "referencia": referencia, "cache": True,
                             "log": ["Cache: agrupamento identico reaproveitado (instantaneo)."]})
            return
        n_cores = sum(len(r["grade"]) for r in refs_data)

        _reset_job(job_id)

        logs = []
        def cb(msg):
            logs.append(msg)
            _add_progresso(job_id, msg)

        # v2.12: solve num processo worker (paralelismo real + prioridade de CPU).
        _t0 = time.time()
        solucoes, _resume_g = paralelo.executar_solve("multiref", dict(
            refs_data=refs_data, tamanhos=tamanhos, config=cfg,
            timeout_s=timeout, n_mapas_max=n_mapas_max), cb)
        # Sinal exato do solver: a busca convergiu ou foi cortada pelo timeout?
        # (mesma estrategia do single-ref, que usa r_skip==0 -- evita vies na ETA)
        _convergiu = _resume_g.get('convergiu', True)
        # Motivo exato da parada: "ok" | "impossivel" (prova) | "nao_achou"
        # (busca concluida) | "tempo" (orcamento esgotado: inconclusivo).
        _status = _resume_g.get('status') or ("ok" if solucoes else "nao_achou")
        _elapsed = time.time() - _t0
        # So aprende o tempo de busca que terminou por conta propria; a prova de
        # capacidade leva milissegundos e puxaria a mediana (e os tetos) para baixo.
        if _convergiu and _status != "impossivel":
            with _io_lock:
                _CACHE.registrar_tempo(_bucket_grupo(len(refs_data), n_cores), _elapsed)

        if not solucoes:
            _msg = {
                "impossivel": "Combinar este grupo com menos enfestos e impossivel "
                              "(provado sem busca: capacidade da mesa e das folhas).",
                "tempo": "Nenhuma combinacao encontrada dentro do tempo: resultado inconclusivo.",
            }.get(_status, "Nenhuma combinacao encontrada: a busca terminou sem achar.")
            self._send(200, {"erro": _msg, "status": _status, "tempo_s": round(_elapsed, 2)})
            return

        def ser(o):
            if isinstance(o, dict): return {k: ser(v) for k, v in o.items()}
            if isinstance(o, list): return [ser(x) for x in o]
            if hasattr(o, "tolist"): return o.tolist()
            return o

        resp = {
            "tipo"      : "multiref",
            "status"    : "ok",
            "convergiu" : bool(_convergiu),
            "solucoes"  : ser(solucoes),
            "tamanhos"  : tamanhos,
            "config"    : cfg,
            "regras_especiais": regras,
            "versao"    : VERSION,
        }
        # Cacheia apenas quando convergiu antes do teto de tempo. Se usou quase
        # todo o orcamento, a busca pode ter sido cortada -> nao congela parcial.
        if _convergiu:
            with _io_lock:
                _CACHE.guardar(sig, resp, _elapsed)
        self._send(200, {**resp, "referencia": referencia, "log": logs, "tempo_s": round(_elapsed, 2)})

    def _exportar_particao(self, p):
        """Exporta TODAS as partes do melhor agrupamento num unico .zip.

        Evita o problema do navegador descartar downloads simultaneos: gera uma
        planilha por grupo (single ou combinado) e empacota tudo em um zip so.
        """
        import zipfile
        grupos     = p.get("grupos", [])
        referencia = p.get("referencia", "plano_completo")
        pasta      = os.path.join(BASE_DIR, "dados", "resultados")
        os.makedirs(pasta, exist_ok=True)

        arquivos = []
        for g in grupos:
            data = g.get("data", {})
            cfg  = data.get("config", carregar_config())
            cfg["versao"]                = VERSION
            cfg["timeout"]               = data.get("timeout")
            cfg["tempo_processamento_s"] = data.get("tempo_s")
            cfg["regras_especiais"]      = data.get("regras_especiais", cfg.get("regras_especiais"))
            sols = data.get("solucoes", [])
            tams = data.get("tamanhos", [])
            ref  = data.get("referencia", referencia)
            if not sols:
                continue
            if g.get("tipo") == "multiref":
                arquivos.append(exportar_multiref_xlsx(sols, tams, ref, cfg, pasta))
            else:
                grade    = data.get("grade", {})
                lims_raw = data.get("limites", {})
                limites  = {c: {t: tuple(l) for t, l in ts.items()} for c, ts in lims_raw.items()}
                consumo  = float(cfg.get("consumo_peca_m", 1.0645))
                for s in sols:
                    s["consumo"] = consumo
                arquivos.append(exportar_xlsx(sols, grade, tams, limites, cfg, ref, pasta))

        if not arquivos:
            self._send(200, {"erro": "Nenhuma parte para exportar."})
            return

        # Uma unica parte -> devolve o proprio xlsx (sem zipar).
        if len(arquivos) == 1:
            self._send(200, {"caminho": arquivos[0], "nome": os.path.basename(arquivos[0])})
            return

        ts       = time.strftime("%Y%m%d_%H%M%S")
        zip_nome = f"plano_completo_{referencia.replace(' ', '_').replace('/', '-')[:40]}_{ts}.zip"
        zip_cam  = os.path.join(pasta, zip_nome)
        with zipfile.ZipFile(zip_cam, "w", zipfile.ZIP_DEFLATED) as z:
            for a in arquivos:
                z.write(a, os.path.basename(a))
        self._send(200, {"caminho": zip_cam, "nome": zip_nome})

    def _exportar_multiref(self, p):
        """Exporta resultado multi-ref combinado para Excel."""
        solucoes   = p.get("solucoes", [])
        tamanhos   = p.get("tamanhos", [])
        referencia = p.get("referencia", "Grupo")
        config     = p.get("config", carregar_config())
        pasta      = os.path.join(BASE_DIR, "dados", "resultados")
        config["versao"]                = VERSION
        config["timeout"]               = p.get("timeout")
        config["tempo_processamento_s"] = p.get("tempo_s")
        caminho    = exportar_multiref_xlsx(solucoes, tamanhos, referencia, config, pasta)
        self._send(200, {"caminho": caminho, "nome": os.path.basename(caminho)})


    def _alocar_rolos(self, p):
        """Aloca rolos de tecido para um plano de corte."""
        cfg    = carregar_config()
        # Parâmetros de alocação (podem vir do frontend ou usar defaults do config)
        cfg["margem_seguranca_enfesto_m"] = float(p.get("margem", cfg.get("margem_seguranca_enfesto_m", 0.10)))
        cfg["folga_incerteza_pct"]        = float(p.get("folga_pct", cfg.get("folga_incerteza_pct", 0.01)))
        cfg["folga_incerteza_m"]          = float(p.get("folga_m",   cfg.get("folga_incerteza_m", 0.0)))
        cfg["ponta_minima_util_m"]        = float(p.get("ponta_min", cfg.get("ponta_minima_util_m", 0.5)))
        cfg["considerar_lote"]            = bool(p.get("considerar_lote", False))

        plano = p.get("plano", {})
        rolos = p.get("rolos", {})

        if not plano.get("mapas") or not plano.get("camadas"):
            self._send(400, {"erro": "Plano invalido: faltam campos 'mapas' ou 'camadas'."})
            return
        if not rolos:
            self._send(400, {"erro": "Nenhum rolo informado. Preencha os rolos por cor."})
            return

        resultado = alocar_rolos_fn(plano, rolos, cfg)
        self._send(200, resultado)

    def _baixar_arquivo(self):
        """Serve um arquivo de dados/resultados para download direto no browser."""
        from urllib.parse import parse_qs, urlparse as _up
        qs = parse_qs(_up(self.path).query)
        nome = (qs.get("arquivo") or [""])[0]
        # Segurança: só arquivos diretos em dados/resultados/ (sem path traversal)
        if not nome or "/" in nome or "\\" in nome or ".." in nome:
            self.send_response(400); self.end_headers(); return
        caminho = os.path.join(BASE_DIR, "dados", "resultados", nome)
        if not os.path.isfile(caminho):
            self.send_response(404); self.end_headers(); return
        with open(caminho, "rb") as f:
            data = f.read()
        ext = os.path.splitext(nome)[1].lower()
        ct = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" if ext == ".xlsx" else "application/octet-stream"
        self.send_response(200)
        self.send_header("Content-Type", ct)
        self.send_header("Content-Disposition", _content_disposition(nome))
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _exportar_alocacao(self, p):
        """Exporta resultado de alocacao de rolos para Excel."""
        resultado  = p.get("resultado", {})
        referencia = p.get("referencia", "REF")
        pasta      = os.path.join(BASE_DIR, "dados", "resultados")
        try:
            params  = {**(resultado.get("params") or {}), "versao": VERSION}
            caminho = exportar_alocacao_xlsx(resultado, referencia, pasta, params)
            self._send(200, {"caminho": caminho})
        except Exception as e:
            self._send(500, {"erro": str(e)})

    def _importar_rolos(self, p):
        """Le PDF do ERP, extrai rolos e aplica mapeamento de cores."""
        import tempfile
        nome_arquivo  = p.get("nome", "arquivo.pdf")
        conteudo_b64  = p.get("dados", "")
        tipo_fonte    = p.get("tipo", None)

        if not conteudo_b64:
            self._send(400, {"erro": "Nenhum arquivo recebido."})
            return

        # Salva temporariamente para o parser
        import base64
        conteudo = base64.b64decode(conteudo_b64)
        ext = os.path.splitext(nome_arquivo)[1].lower() or ".pdf"
        with tempfile.NamedTemporaryFile(suffix=ext, delete=False) as tmp:
            tmp.write(conteudo)
            tmp_path = tmp.name

        try:
            fonte = obter_fonte_rolos(tipo=tipo_fonte, caminho_arquivo=tmp_path)
            registros, linhas_nao_parseadas = fonte.extrair(tmp_path)
        except ImportError as e:
            self._send(500, {"erro": str(e)})
            return
        except Exception as e:
            import traceback
            _log.error("Erro em /importar_rolos: %s\n%s", e, traceback.format_exc())
            self._send(500, {"erro": "Erro ao importar rolos. Detalhes no log (dados/logs/pcp.log)."})
            return
        finally:
            try: os.unlink(tmp_path)
            except OSError: pass

        # v2.13: preserva metadados (nº do rolo, lote, largura, cor fornecedor)
        rolos_por_cor, nao_mapeados = aplicar_mapa_registros_fn(registros, MAPA_CORES_FILE)

        self._send(200, {
            "rolos_por_cor_comercial": rolos_por_cor,
            "nao_mapeados"           : nao_mapeados,
            "cores_nao_reconhecidas" : sorted(nao_mapeados.keys()),
            "linhas_nao_parseadas"   : linhas_nao_parseadas,
            "total_rolos"            : len(registros),
            "formato"                : fonte.nome_fonte(),
        })

    def _salvar_mapa_cor(self, p):
        """Grava associacao cor_fornecedor -> cor_comercial no mapa_cores.json."""
        cor_forn   = p.get("cor_fornecedor", "").strip()
        cor_com    = p.get("cor_comercial", "").strip()

        if not cor_forn or not cor_com:
            self._send(400, {"erro": "cor_fornecedor e cor_comercial sao obrigatorios."})
            return

        try:
            with _io_lock:
                novo = adicionar_mapeamento_fn(cor_forn, cor_com, MAPA_CORES_FILE)
            self._send(200, {"ok": True, "novo": novo})
        except ValueError as e:
            self._send(409, {"erro": str(e)})

    def _restaurar_versao(self, p):
        """Agenda a restauracao de uma versao anterior (aplicada pelo launcher
        na proxima abertura). Snapshots em dados/_versoes/."""
        versao = str(p.get("versao", "")).strip()
        if not versao:
            self._send(400, {"erro": "Campo 'versao' e obrigatorio."})
            return
        try:
            versoes_mod.sinalizar_restauracao(versao)
            self._send(200, {"ok": True, "mensagem":
                f"Versao {versao} sera restaurada na proxima abertura do sistema. "
                f"O auto-update ficara pausado ate ser reativado."})
        except ValueError as e:
            self._send(400, {"erro": str(e)})

    def _cancelar_restauracao(self):
        versoes_mod.cancelar_restauracao()
        self._send(200, {"ok": True})

    def _reativar_update(self):
        """Religa o auto-update apos uma restauracao manual de versao."""
        with _io_lock:
            versoes_mod.reativar_auto_update()
        self._send(200, {"ok": True, "mensagem": "Auto-update reativado."})

    def _salvar_plano(self, p):
        """Salva o plano de corte no formato portatil .plano.json (formato
        ADICIONAL -- as planilhas .xlsx continuam identicas)."""
        pasta = os.path.join(BASE_DIR, "dados", "resultados")
        try:
            caminho = planos_mod.salvar_plano(
                p.get("plano"), p.get("referencia", "REF"), pasta,
                versao_app=VERSION, origem=p.get("origem", ""))
            self._send(200, {"caminho": caminho, "nome": os.path.basename(caminho)})
        except ValueError as e:
            self._send(400, {"erro": str(e)})

    def _carregar_plano(self, p):
        """Carrega um plano portatil salvo em dados/resultados/."""
        pasta = os.path.join(BASE_DIR, "dados", "resultados")
        try:
            doc = planos_mod.carregar_plano(pasta, p.get("nome", ""))
            self._send(200, doc)
        except ValueError as e:
            self._send(400, {"erro": str(e)})

    def _importar_plano(self, p):
        """Importa um arquivo .plano.json enviado pela UI (base64)."""
        try:
            texto = base64.b64decode(p.get("dados", "")).decode("utf-8")
            doc = planos_mod.parsear_plano_json(texto)
            self._send(200, doc)
        except (ValueError, UnicodeDecodeError) as e:
            self._send(400, {"erro": f"Arquivo de plano invalido: {e}"})

    def _checar_update(self):
        """Consulta GitHub Releases e retorna info de update disponivel."""
        cfg  = carregar_config()
        repo = cfg.get("github_repo", "")
        canal = cfg.get("update_canal", "estavel")

        if not repo or repo == "SEU_USUARIO/pcp-enfestos":
            self._send(200, {
                "versao_atual"        : VERSION,
                "versao_mais_recente" : None,
                "ha_update"           : False,
                "notas"               : "",
                "erro"                : "github_repo nao configurado em config.json.",
            })
            return

        resultado = checar_atualizacao_fn(repo, canal=canal)
        self._send(200, resultado)

    def _sinalizar_update(self, p):
        """Sinaliza update para ser aplicado na proxima abertura."""
        asset_url   = p.get("asset_url", "")
        versao_nova = p.get("versao_nova", "")
        notas       = p.get("notas", "")

        if not asset_url or not versao_nova:
            self._send(400, {"erro": "asset_url e versao_nova sao obrigatorios."})
            return

        try:
            sinalizar_update_fn(asset_url, versao_nova, notas)
            self._send(200, {"ok": True, "mensagem": f"Update {versao_nova} sera aplicado na proxima abertura."})
        except Exception as e:
            self._send(500, {"erro": str(e)})


_servidor_ref = None

def _encerrar_servidor():
    time.sleep(0.5)
    remover_pid()
    try:
        paralelo.encerrar()  # derruba workers do pool (nao deixa processos orfaos)
    except Exception:
        pass
    if _servidor_ref:
        _servidor_ref.shutdown()
    os._exit(0)


def _servidor_respondendo(porta):
    """Retorna True se há um servidor HTTP ativo respondendo na porta."""
    try:
        urllib.request.urlopen(f"http://localhost:{porta}/versao", timeout=2)
        return True
    except Exception:
        return False

def _matar_zumbi_porta(porta):
    """Encerra processos zumbi que estão bloqueando a porta."""
    try:
        r = subprocess.run(["netstat", "-ano"], capture_output=True, text=True, timeout=5)
        for linha in r.stdout.splitlines():
            if f"127.0.0.1:{porta}" in linha and "LISTENING" in linha:
                partes = linha.split()
                pid = partes[-1]
                if pid.isdigit() and int(pid) != os.getpid():
                    subprocess.run(["taskkill", "/f", "/pid", pid],
                                   capture_output=True, timeout=3)
                    print(f"Processo zumbi {pid} encerrado.")
    except Exception:
        pass

def main():
    global _servidor_ref
    _ensure_dados()
    try:
        _faltam = _libs_faltando()
        if _faltam:
            _log.warning("Bibliotecas faltando: %s (rode INSTALAR.bat)", ", ".join(_faltam))
    except Exception:
        pass
    # Snapshot permanente da versao atual (dados/_versoes/): garante que toda
    # versao que rodou nesta maquina pode ser restaurada depois. Idempotente.
    try:
        versoes_mod.criar_snapshot(motivo="boot do servidor")
    except Exception:
        pass
    # Pool de calculo: prioridade dos workers via config ("prioridade_cpu":
    # "alta" -> HIGH; default acima do normal) e teto de workers opcional.
    try:
        cfg0 = carregar_config()
        paralelo.configurar(prioridade=cfg0.get("prioridade_cpu"),
                            max_workers=cfg0.get("max_processos_calculo"))
    except Exception:
        pass
    porta = 5050
    try:
        servidor = ThreadingHTTPServer(("localhost", porta), Handler)
    except OSError:
        if _servidor_respondendo(porta):
            # Servidor ativo — apenas abrir o browser
            webbrowser.open(f"http://localhost:{porta}")
        else:
            # Processo zumbi na porta — matar e tentar novamente
            _matar_zumbi_porta(porta)
            time.sleep(1)
            try:
                servidor = ThreadingHTTPServer(("localhost", porta), Handler)
            except OSError:
                # Ainda em uso — abrir browser e sair
                webbrowser.open(f"http://localhost:{porta}")
                sys.exit(0)
            gravar_pid()
            _servidor_ref = servidor
            print(f"PCP Enfestos v{VERSION} — http://localhost:{porta} (retomado apos zumbi)")
            try:
                servidor.serve_forever()
            except KeyboardInterrupt:
                pass
            finally:
                remover_pid()
            return
        sys.exit(0)
    gravar_pid()
    _servidor_ref = servidor
    print(f"PCP Enfestos v{VERSION} — http://localhost:{porta}")
    _log.info("Servidor iniciado v%s porta %s", VERSION, porta)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        remover_pid()

if __name__ == "__main__":
    main()
