"""Rode depois de qualquer mudança: python3 gerar-arquivo-unico.py

1. Junta index.html e os .js em fala-comigo.html.
2. Escreve em sw.js a versão nova, para os aplicativos instalados se atualizarem.
"""
import hashlib
import re
from pathlib import Path

aqui = Path(__file__).parent
ler = lambda nome: (aqui / nome).read_text(encoding="utf-8")

pagina = ler("index.html")
for tag, arquivos in {"simbolos.js": ["simbolos.js"], "voz.js": ["voz.js", "voz-audio.js"]}.items():
    alvo = f'<script src="{tag}"></script>'
    if pagina.count(alvo) != 1:
        raise SystemExit(f"não achei {alvo} no index.html")
    pagina = pagina.replace(alvo, "<script>\n" + "".join(map(ler, arquivos)) + "</script>")
(aqui / "fala-comigo.html").write_text(pagina, encoding="utf-8")

soma = hashlib.sha256()
for nome in ["index.html", "simbolos.js", "voz.js", "voz-audio.js", "app.webmanifest"]:
    soma.update((aqui / nome).read_bytes())
novo, n = re.subn(r'const VERSAO = ".*?";', f'const VERSAO = "{soma.hexdigest()[:10]}";', ler("sw.js"))
if n != 1:
    raise SystemExit("não achei VERSAO no sw.js")
(aqui / "sw.js").write_text(novo, encoding="utf-8")
print("fala-comigo.html e sw.js atualizados")
