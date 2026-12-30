"""Abre o app no Chrome sem janela, simula as teclas do controle e falha se algo sair errado."""
import json, os, re, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
JS = r'''<script>
var falhas=[];function k(c){var x=new Event('keydown');x.keyCode=c;document.dispatchEvent(x)}
function ok(b,m){if(!b)falhas.push(m)}
function salvo(){return JSON.parse(localStorage.crosshair)}
try{
ok(e.forma=='Cruz'&&e.tam==12,'padrao');
k(48);ok(!e.on&&$('m').innerHTML=='','0 desliga');k(48);ok(e.on,'0 liga');
k(39);ok(e.perfil==2&&!aberto,'seta sem menu troca o perfil');k(37);ok(e.perfil==1,'volta ao perfil 1');k(37);ok(e.perfil==4,'da a volta');k(39);ok(e.perfil==1,'da a volta para a frente');k(406);ok(e.perfil==4,'azul');k(403);ok(e.perfil==1,'vermelho');k(13);ok(aberto,'OK abre o menu');
OP.forEach(function(o){if(o[0]!='hdmi'&&o[0]!='perfil')for(var j=0;j<=o[2].length;j++){k(39);ok(!/NaN|undefined/.test($('m').innerHTML),o[0]+j)}if(o[0]!='hdmi'&&o[0]!='perfil')k(37);k(40)});
ok(sel==OP.length,'ultima linha');k(13);ok(e.forma=='Cruz'&&e.esp==2&&e.x===0&&e.on,'restaura padrao');
k(40);ok(sel==0,'volta ao topo');
k(50);ok(e.hdmi==2&&/hdmi:2/.test($('v').innerHTML),'hdmi 2');k(49);ok(salvo().hdmi==1,'salva hdmi');
k(461);ok(!aberto,'Voltar fecha o menu');
muda('x',40);muda('y',-60);ok(/translate\(40,60\)/.test($('m').innerHTML),'posicao');ok(salvo().perfis[0].y==-60,'salva posicao');
muda('cor','#ff0000');k(404);ok(e.perfil==2&&e.y===0&&e.cor=='#00ff00','perfil 2 independente');
muda('forma','X');k(405);ok(e.forma=='Cruz','perfil 3 independente');
muda('tam',30);k(13);sel=OP.length;k(13);ok(e.perfil==3&&e.tam==12,'restaura so o atual');k(461);
inicia();ok(e.perfil==3,'reabre no ultimo perfil');k(403);ok(e.y==-60&&e.cor=='#ff0000','perfil 1 mantido');k(404);ok(e.forma=='X','perfil 2 mantido');
localStorage.crosshair='{"on":true,"forma":"Círculo + ponto","cor":"#ff0000","tam":16,"hdmi":2}';inicia();
ok(e.perfil==1&&e.hdmi==2&&e.tam==16,'migra da 1.2');k(406);ok(e.forma=='Círculo + ponto'&&e.tam==16,'migra para todos');
localStorage.crosshair='{"perfil":3,"perfis":[{"tam":20},{"tam":22},{"tam":24}]}';inicia();
ok(e.perfil==3&&e.tam==24,'mantem os perfis da 1.3');k(406);ok(e.tam==12,'perfil 4 novo no padrao');muda('tam',30);inicia();ok(e.perfil==4&&e.tam==30,'salva o perfil 4');k(405);ok(e.tam==24,'perfil 3 da 1.3 mantido');
k(405);ok(!e.on&&e.perfil==3&&$('m').innerHTML=='','amarelo de novo desliga');k(405);ok(e.on&&e.perfil==3,'amarelo religa');
k(405);k(404);ok(e.on&&e.perfil==2,'outra cor liga o seu perfil');k(13);ok($('bt').children.length==4&&$('bt').children[1].className=='a','botao aceso');
k(404);ok(aberto&&!$('bt').querySelector('.a'),'botao apagado');k(461);
localStorage.crosshair='lixo';inicia();ok(e.tam==12,'dado invalido');
}catch(x){falhas.push('excecao: '+x.message)}
document.body.setAttribute('data-r','FALHAS='+falhas.length+' '+falhas.join(', '));
</script></body>'''

app = json.load(open(AQUI + "/app/appinfo.json", encoding="utf-8"))
pkg = json.load(open(AQUI + "/package.json", encoding="utf-8"))
if app["version"] != pkg["version"]:
    sys.exit(f"versoes diferentes: appinfo {app['version']} x package {pkg['version']}")
html = open(AQUI + "/app/index.html", encoding="utf-8").read()
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
    with open(d + "/t.html", "w", encoding="utf-8") as f:
        f.write(html.replace("</body>", JS))
    dom = subprocess.run([CHROME, "--headless=new", "--disable-gpu", f"--user-data-dir={d}/perfil", "--dump-dom", f"file://{d}/t.html"],
                         capture_output=True, text=True, timeout=40).stdout
r = re.search(r'data-r="(FALHAS=\d+[^"]*)"', dom)
print(r[1] if r else "o teste nao rodou")
sys.exit(0 if r and r[1].startswith("FALHAS=0") else 1)
