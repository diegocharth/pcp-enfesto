"""Bug de 16/12/2026: o botao "Exemplo Charth" zerava o cadastro de cores e o
proximo salvamento (incluir/remover cor) gravava so as 6 cores do exemplo por
cima do cadastro real. Agora o exemplo so acrescenta as cores dele na tela, sem
salvar, e o cadastro real continua intacto."""
import pytest

from tests.test_etapa6_tela import _js, _node, shutil  # noqa: F401  (reusa o node)

pytestmark = pytest.mark.skipif(shutil.which("node") is None, reason="node nao instalado")

FUNCS = ["_cadastroParaSalvar", "carregarExemplo", "addCorCadastro",
         "removerCorCadastro", "salvarCores"]

BASE = r'''
var _els = {};
var document = {getElementById: function(id){
  if (!_els[id]) _els[id] = {id: id, textContent: '', innerHTML: '', value: '', checked: false, style: {display: 'block'}};
  return _els[id]; }};
var setTimeout = function(f){ f(); };
var salvos = [];
var fetch = async function(url, op){ salvos.push({url: url, body: JSON.parse(op.body)}); return {}; };
var cores = ['AZUL'], cadastroCores = ['AZUL', 'ROSA', 'BLUES'], refs = [], pid = 1, tamanhos = [];
var _coresSoExemplo = [];
function renderTams(){} function renderTol(){} function renderCoresGrid(){} function renderCoresGerenciar(){}
function renderPanel(){} function syncCoresToRefs(){}
function addRef(nome){ refs.push({id: pid++, nome: nome, grade: {}}); }
'''


def _rodar(acoes):
    return _node(BASE + _js(FUNCS) + r'''
(async function(){
''' + acoes + r'''
  await new Promise(function(r){ r(); });
  console.log(JSON.stringify({cad: cadastroCores, cores: cores, so: _coresSoExemplo,
    salvo: salvos.length ? salvos[salvos.length - 1].body.cores : null, n: salvos.length}));
})();''')


def test_exemplo_nao_apaga_cadastro_nem_salva_cores_do_exemplo():
    r = _rodar("carregarExemplo(); document.getElementById('nova-cor').value='verde'; await addCorCadastro();")
    # cadastro real preservado; BLUES ja era do cadastro, entao nao vira "so exemplo"
    for c in ["AZUL", "ROSA", "BLUES", "VERDE"]:
        assert c in r["cad"]
    assert sorted(r["so"]) == ["JAZZ", "PRETO", "SAMBA", "VALSA", "VANILLA"]
    # o que vai para o arquivo: cadastro real + a cor nova, sem as do exemplo
    assert sorted(r["salvo"]) == ["AZUL", "BLUES", "ROSA", "VERDE"]
    # na tela, so as cores do exemplo (e a nova) ficam ativas
    assert "AZUL" not in r["cores"] and "SAMBA" in r["cores"]


def test_remover_cor_depois_do_exemplo_mantem_o_resto():
    r = _rodar("carregarExemplo(); removerCorCadastro('ROSA'); removerCorCadastro('JAZZ');")
    assert sorted(r["salvo"]) == ["AZUL", "BLUES"]
    assert "JAZZ" not in r["so"]


def test_incluir_cor_do_exemplo_torna_ela_permanente():
    r = _rodar("carregarExemplo(); document.getElementById('nova-cor').value='samba'; await addCorCadastro();")
    assert "SAMBA" not in r["so"]
    assert sorted(r["salvo"]) == ["AZUL", "BLUES", "ROSA", "SAMBA"]


def test_exemplo_duas_vezes_nao_duplica():
    r = _rodar("carregarExemplo(); carregarExemplo();")
    assert r["cad"].count("SAMBA") == 1 and r["so"].count("SAMBA") == 1
    assert r["n"] == 0  # carregar o exemplo nao salva nada
