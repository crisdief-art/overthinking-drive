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

## Ritmo combinado (29/12/2026)
- 1 video de 3 horas por semana: domingo 13:00 (Brasilia), YouTube e TikTok (ate 60 min) no mesmo horario. Video 02 = 3/1/2027.
- 3 Shorts por semana (terca, quinta e sabado, 20:00): robo shorts.py, sozinho. Usa tiktok-loop.mp4 e musica.opus dos videos que ja estao no ar.
- Fila de filmagens (Pexels, https://videos.pexels.com/video-files/...): 03 = estrada com capo, 32509204 (clipe 3; corrigir a ponta da estrada que fica rosa na subida, perto de 30 s); 04 = motorista com volante e painel no bosque, 15341182/15341182-uhd_2732_1152_24fps.mp4 (clipe 7 do neon.py, 24 qps, 81 s; tirar a franja laranja das arvores); 05 = Florida a noite, 15270404 (clipe 4). Depois, achar clipes novos (vidIQ find_broll, 1 credito por busca).
- Clipe curto: juntar duas estradas do mesmo clima com fusao de 1,5 s (video 02 = clipe 1 + clipe 5, run.py com XF=0 e xfade no ffmpeg). Laco de pelo menos 40 s.
- Clarear bem o chao em todo clipe. Capa: borrar placa de carro.
- cenas/musicas-02.py: exemplo do ciclo de musicas; tratamento em cada wav: highpass 28, lowpass 9500, acompressor, dynaudnorm, loudnorm I=-18.
- tiktok-loop.mp4: no maximo 3900 kb/s de video. O arquivo de 59 min tem que ficar abaixo de 2 GB (limite do GitHub).
