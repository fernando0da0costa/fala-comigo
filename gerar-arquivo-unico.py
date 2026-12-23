"""Junta index.html e os .js em fala-comigo.html. Uso: python3 gerar-arquivo-unico.py"""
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
print("fala-comigo.html atualizado")
