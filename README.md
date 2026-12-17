# hq-reader

HQ animada em HTML que apresenta o universo Marvel em 8 páginas, de Homem de Ferro (2008) a Vingadores: Doomsday (2026). Projeto pessoal, sem fins comerciais.

## Uso

Abrir `index.html` no navegador.

| Tecla | Ação |
| --- | --- |
| → / espaço / clique | próximo quadro |
| ← | quadro anterior |
| A | reprodução automática |
| F | tela cheia |

- `index.html#N` abre a página N com todos os quadros visíveis.
- `index.html?video` reproduz a HQ inteira sozinha, no ritmo de leitura do texto lateral.

## Conteúdo

- Capa, 8 páginas e um guia final com a ordem dos filmes.
- Cada quadro tem o recordatório da história e a faixa com o filme e o ano de referência.
- A coluna lateral explica cada quadro: quem é quem e por que importa.

## Imagens

As imagens em `img/` são artes de capa publicadas na Wikipédia em baixa resolução. `scripts/download_images.py` baixa o conjunto de novo:

```sh
python3 scripts/download_images.py
```

## Vídeo

`video/universo-marvel-4x.mp4` é a reprodução automática gravada em 1080p e acelerada 4 vezes.
