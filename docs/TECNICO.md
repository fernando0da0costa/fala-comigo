# Guia técnico

HTML, CSS e JavaScript puros. Sem build, sem servidor próprio, sem dependências de JavaScript.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `index.html` | Tela, estilos e toda a lógica |
| `simbolos.js` | `PASTAS`, `PERGUNTAS`, `FRASES` e `DESENHOS` (SVG) |
| `voz.js` | Posição de cada fala dentro do áudio: `[início, duração]` |
| `voz-audio.js` | Voz gravada de reserva (MP3 em base64), carregada só quando necessária |
| `fala-comigo.html` | Versão de arquivo único, com tudo embutido |
| `gerar-arquivo-unico.py` | Refaz o `fala-comigo.html` depois de uma mudança |

Nada usa `fetch`, porque o navegador bloqueia isso quando a página é aberta direto do disco.

## Acrescentar uma figura

Em `simbolos.js`:

```js
PASTAS.Comer        // acrescente { id: "kiwi", t: "Kiwi" } no fim
FRASES.quero.kiwi   // "Eu quero kiwi" (opcional)
DESENHOS.kiwi       // "<svg ...>...</svg>"
```

Coloque sempre no fim da pasta, para as outras não mudarem de lugar. O `id` não pode se repetir. `FRASES` tem três grupos: `sentir` para a pasta Sentir, `dor` para Dor e `quero` para as demais. Falas, Frases, Bichos e Emojis dizem só o nome da figura.

## Favoritos e frases próprias

```js
S.fav      // ["banana", "m1798..."]  ids na ordem em que foram marcados
S.minhas   // [{ id, t: "Vovó", f: "Quero ligar para a vovó", d: "vova", foto?, som? }]
```

`t` é o nome no cartão, `f` é o que a página fala e `d` é o `id` do desenho. A pasta `Frases` do código aparece na tela com o nome **Dizer**; o `id` antigo foi mantido para não perder dados salvos. `FIXAS` define as pastas à vista, e as outras ficam em **Mais**.

## Voz

```
diz(partes)
  voz do navegador em pt-BR existe?  -> speechSynthesis
  não existe ou não respondeu?       -> trecho de voz-audio.js
```

- Só entram vozes `pt-BR`. As de `pt-PT` são ignoradas.
- `TONS` define altura e velocidade por emoção.
- Texto livre fora de `voz.js` só é lido com a voz do navegador.
- Palavra toda em maiúsculas é convertida para minúsculas, senão algumas vozes soletram.

## Dados e privacidade

Tudo fica no `localStorage`, na chave `falacomigo.v1`: conversa (últimas 100 mensagens), fotos, sons e ajustes. A página não envia esses dados a nenhum servidor do projeto. Duas ressalvas:

- a fonte Nunito é baixada do Google Fonts;
- algumas vozes do navegador, como as do Google no Chrome, podem processar o texto pela internet.

Limpar os dados do navegador apaga tudo, e não há cópia de segurança. O limite costuma ser de cerca de 5 MB.

## Teclado

`TECLADOS` guarda as três telas (`qwerty`, `abc`, `acentos`), todas com 10, 9 e 8 teclas mais Apagar. Para mudar a ordem, mantenha 27 caracteres. `S.teclado` é o que abre primeiro e `ordem` é o que está na tela.

## Campo de texto

O campo fica em `#meio`, junto do chat, para o teclado não mudar de lugar quando o texto cresce. `#txt` é um `<textarea>` com `inputmode="none"`: o teclado do celular não abre, e o menu de colar e selecionar continua sendo o do sistema. `poeTexto()` insere na posição do cursor e `palavra()` devolve a palavra onde ele está. Em navegadores antigos, sem suporte a `inputmode`, o teclado do celular pode abrir.

## Aplicativo instalável

- `app.webmanifest` tem o nome, as cores e os ícones de `icones/`.
- `sw.js` guarda os arquivos no aparelho e serve sempre a mesma versão completa, para não misturar arquivos novos e antigos.
- **Depois de qualquer mudança, rode `python3 gerar-arquivo-unico.py`.** Ele troca `VERSAO` no `sw.js`. Sem isso, quem já abriu o site continua vendo a versão antiga.
- Se ninguém tocou na tela ainda, a versão nova entra na hora. Se já está em uso, o aviso fica no sininho do topo, sem interromper.
- Um arquivo novo que precise funcionar sem internet deve entrar na lista `ARQUIVOS`.

## Limites conhecidos

- Navegadores embutidos em aplicativos podem não ter leitura em voz alta.
- A voz gravada pode soar estranha em letras e palavras soltas.
- O site só funciona sem internet depois de aberto uma vez com internet. A voz sem internet depende de o aparelho ter a voz em português baixada; se não tiver, entra a gravada.
- No `fala-comigo.html` baixado, a fonte muda para uma do aparelho.
- Cada lugar guarda os próprios dados: figuras criadas no arquivo baixado não aparecem no endereço da internet.
- No iPhone, abrir um arquivo HTML baixado pode mostrar só uma prévia sem funcionar. Nesse caso, use o endereço da internet.
