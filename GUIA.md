# Guia do Overthinking Drive

Canal: @overthinkingdrive (YouTube) e @overthinkingdrivestudio (TikTok, Zernio accountId 6b33febf66930096dadc77c5). Tudo que e publicado e em ingles, em minusculas, sem emoji no titulo.

## Regras do dono (King Bale)
- Filmagem REAL de estrada (Pexels, licenca comercial). Nada de estrada em 3D.
- Ceu neon igual ao Mylesxiety: azul-violeta em cima, roxo no meio, rosa no horizonte. Mas a rua, os carros, a estrada e o painel tem que aparecer bem claros.
- Camera lenta natural, como um carro a 40 km/h (na pratica: metade da velocidade em clipe de 60 qps; 1,5x mais lento em clipe de 30 qps).
- Musica no ElevenMusic Pro. Nunca Suno.
- Nunca escrever que foi feito com IA; o selo oficial das plataformas fica ligado. Nada falso (nao dizer "no AI").
- Capa: um quadro limpo do video, sem texto.

## Como fazer
- cenas/neon.py: cor de cada clipe (1 rodovia, 2 Las Vegas, 3 estrada com capo, 4 Florida). cenas/run.py: camera lenta e emenda.
  Las Vegas: run.py 2 225 2285 1. Estrada com capo: run.py 3 0 1004 3 saida 2.
- Musicas: 6 de 5 minutos, instrumentais, sem bateria nem sinos. cenas/musicas.py corta as pausas, iguala o volume (-18 LUFS) e fecha o ciclo.
- videos/NN: loop.mp4 (ate 95 MB), musica.opus, capa.jpg, video.json (sem "id"). montar.py repete ate 3 horas.
- publicar.txt: `NN AAAA-MM-DDTHH:MM`, push na main, ler ENVIADO e ESTREIA no log e gravar o "id" no video.json.
- TikTok: tiktok-loop.mp4 (recorte em pe), tiktok.txt com `NN`, push, esperar PRONTO; depois create_post no Zernio com a URL da release, externalId overthinking-drive-NN e as mesmas platformOptions do post overthinking-drive-01. Limite do TikTok: 60 minutos.
