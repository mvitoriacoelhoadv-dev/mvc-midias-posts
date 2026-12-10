# Ferramentas de edição — MVC (Instagram)
Programas usados pela rotina diária. Pasta de trabalho temporária: /tmp/mvc (criar com `mkdir -p /tmp/mvc`).

- `modelos_post/post_branco.py SAIDA "FRASE" "VIRADA"` — estático fundo branco (gera _mv.jpg e _mvc.jpg)
- `mudo/reels_mudo.py TAKE.mov INICIO SAIDA.mp4 "b1|b2" "g1|g2" "b3|b4" "g3|g4"` — vídeo mudo (use `TRILHA=arquivo.wav` antes do comando)
- `react/react_texto.py CFG.py` — React tela dividida (CFG: SRC, OUTV, TXT, GANCHO, HEAD, CAPFIX, PLAN, DRA, NEWS_VF, FONTE, TRILHA)
- `musica/gerar_trilha.py ESTILO SEED DURACAO SAIDA.wav` — trilha própria, nunca repetir (registrar em musica/usadas.csv)
- `transcrever.py in.wav out.txt` — transcrição com tempos (precisa `pip install faster-whisper`; wav mono 16 kHz)
- `historico_variacao.csv` — registro de take/estrutura/música por post

## Material bruto (Google Drive — baixar com drive.usercontent.google.com/download?id=ID&export=download&confirm=t)
- Dra. para React: IMG_9249.mov — 1l6asdtug6PZ4o-Kwmgm4ByAU87b95MIp
- Takes vídeo mudo: IMG_2322 1OVR6KcLyzVcfzbVRnD4TUJPX1jrud0Jl · IMG_2323 1eIq_o-s1U0hcVY1q2mGK0xeDcU0gaXlL · IMG_2325 1fTJX8uUNPM0o7XLSlaYQqPa2u5y8AYjp · IMG_2329 1KMGHpkfNhgcpXpVbqIv9ZhCW2qs_g62w · IMG_2331 1GGa1bgAvCEfASn60O2bm3447vfhXUCPW · IMG_2332 1OVwLNY9PMpYnbBug4iVd7Mm0qKTM5ewc
