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
k(39);ok(e.forma=='Cruz','seta sem menu');k(13);ok(aberto,'OK abre o menu');
OP.forEach(function(o){if(o[0]!='hdmi')for(var j=0;j<=o[2].length;j++){k(39);ok(!/NaN|undefined/.test($('m').innerHTML),o[0]+j)}k(37);k(40)});
ok(sel==OP.length,'ultima linha');k(13);ok(e.forma=='Cruz'&&e.esp==2&&e.x===0&&e.on,'restaura padrao');
k(40);ok(sel==0,'volta ao topo');
k(50);ok(e.hdmi==2&&/hdmi:2/.test($('v').innerHTML),'hdmi 2');k(49);ok(salvo().hdmi==1,'salva hdmi');
k(461);ok(!aberto,'Voltar fecha o menu');
muda('x',40);muda('y',-60);ok(/translate\(40,60\)/.test($('m').innerHTML),'posicao');ok(salvo().y==-60,'salva posicao');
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
