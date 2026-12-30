# Confere se o ambiente subiu direito. Abrir este arquivo estraga a surpresa do lab.
import http.cookiejar
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

env = dict(l.split("=", 1) for l in Path(__file__).with_name("biblioteca.env").read_text().split())
falhas = total = 0


def abrir(url, dados=None):
    nav = urllib.request.build_opener(urllib.request.ProxyHandler({}),
        urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    corpo = urllib.parse.urlencode(dados).encode() if dados else None
    try:
        with nav.open(url, corpo, timeout=5) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()
    except OSError:
        return 0, ""


def conferir(certo):
    global falhas, total
    total += 1
    falhas += not certo
    print(f"teste {total}: {'ok' if certo else 'FALHOU'}")


for porta, vulneravel in ((5010, True), (5011, False)):
    site = f"http://127.0.0.1:{porta}"
    entrar = lambda u, s: abrir(site + "/login", {"usuario": u, "senha": s})
    conferir(abrir(site + "/")[0] == 200)
    conferir(entrar("joao", "errada")[0] == 401)
    s, t = entrar("joao", env["SENHA_JOAO"])
    conferir(s == 200 and "atendente" in t and "Multas" not in t)
    s, t = entrar("marta", env["SENHA_MARTA"])
    conferir(s == 200 and "Multas" in t)
    conferir(entrar("marta'", "x")[0] == (500 if vulneravel else 401))
    s, t = entrar("marta' --", "x")
    conferir(s == 200 and "Multas" in t if vulneravel else s == 401)
print(f"RESULTADO: {total - falhas} de {total}")
