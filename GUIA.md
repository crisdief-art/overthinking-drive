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
- FILA (o dono pediu em 29/12/2026 dias de CHUVA e dias de NEVE andando de carro; variar o clima). Arquivos em https://videos.pexels.com/video-files/...
  03 (10/1) NEVE na floresta: 37930363/16094911_1920_1080_50fps.mp4 (50 qps, 64 s), clima.py chave s4. Testado, ficou lindo. Opcional para alongar: 11005883/11005883-hd_1920_1080_30fps.mp4 (s2) e 11006033/11006033-hd_1920_1080_30fps.mp4 (s3, evitar inicio e fim).
  04 (17/1) CHUVA: 1407842/1407842-hd_1920_1080_30fps.mp4 (26 s, clima.py chave r3, estrada reta com gotas e limpador). Curto e um pouco desfocado: procurar antes um melhor (vidIQ find_broll, 1 credito por busca). 9101557/9101557-hd_1920_1080_24fps.mp4 (r2) e bonito, mas o carro esta PARADO: so como apoio. 5378927 (r4) ficou borrado: nao usar.
  05 (24/1) motorista com volante e painel no bosque: 15341182/15341182-uhd_2732_1152_24fps.mp4 (neon.py clipe 7, 24 qps, 81 s; tirar a franja laranja das arvores).
  06 (31/1) estrada com capo: 32509204 (neon.py clipe 3; corrigir a ponta da estrada que fica rosa na subida, perto de 30 s).
  07 (7/2) Florida a noite: 15270404/... (neon.py clipe 4). Depois: clipes novos, alternando neve, chuva, por do sol, cidade e painel.
- cenas/clima.py: cor neon para ceu branco (neve e chuva); o degrade multiplica a luz, entao galhos e gotas ficam nitidos. Para camera lenta, usar run.py com grade trocado por clima.
- Musica de cada video combinando com o clima (neve: gelada e delicada; chuva: abafada e quente), sem inventar que o som da chuva esta gravado se nao estiver.
- Clipe curto: juntar duas estradas do mesmo clima com fusao de 1,5 s (video 02 = clipe 1 + clipe 5, run.py com XF=0 e xfade no ffmpeg). Laco de pelo menos 40 s.
- Clarear bem o chao em todo clipe. Capa: borrar placa de carro.
- cenas/musicas-02.py: exemplo do ciclo de musicas; tratamento em cada wav: highpass 28, lowpass 9500, acompressor, dynaudnorm, loudnorm I=-18.
- tiktok-loop.mp4: no maximo 3900 kb/s de video. O arquivo de 59 min tem que ficar abaixo de 2 GB (limite do GitHub).

## Link de inscricao (29/12/2026)
O publicar.py ja poe o link de inscricao na 1a linha da descricao dos videos longos (inscricao.py). Nao escrever o link no video.json. O botao sobre os videos vale para o canal todo.

## Segunda referencia: she's gone, @shesgon3 (pedido do dono em 29/12/2026, junto com o Mylesxiety)
Conferido em 29/12/2026 pelas capas, titulos, descricoes e numeros (os videos nao foram assistidos): 332 mil inscritos, 95 milhoes de views. Mais vistos: "you need to sleep." (20,8 mi, rua com chuva e neblina), "it's okay, go to sleep" (6,7 mi) e "it's late, go to sleep." (6,4 mi), os dois em estrada com neve.
- O que aproveitar na imagem: rua ou estrada a noite, quase vazia, com NEVE, chuva ou neblina; postes acesos em fila sumindo ao longe, com halo; uma cor so dominando (azul profundo ou roxo); sem gente e sem texto.
- Ao escolher clipe novo no Pexels, dar preferencia a esse cenario. Alternar com o ceu neon do Mylesxiety. Continua valendo: filmagem real, carro andando devagar, rua e carros bem visiveis (nao escurecer o chao como ele faz).
- Titulos: frase curta e carinhosa, em minusculas, falando com quem nao consegue dormir. Criar as nossas, ligadas a estrada e a pensar demais; nao repetir as dele.
- Musica: ambient lento e melancolico, com muito reverb, sem batida.
- Nao copiar imagens, musicas, titulos nem descricoes dele. Nao escrever "no AI" nem "no ads".

## Serie "late night streets" (pedido do dono em 29/12/2026: o estilo do she's gone dentro do nosso canal)
- 2 videos de 3 horas por semana, QUARTA e SEXTA as 20:00 (Brasilia), no YouTube E no TikTok (aprovado por ele em 29/12/2026: versao em pe, ate 60 min, mesmo horario). Alem do video de domingo, que continua igual.
- TikTok da serie: tiktok.txt com `sNN`, push, esperar PRONTO, agendar no Zernio com externalId overthinking-drive-sNN e as mesmas platformOptions do post overthinking-drive-02.
- Pastas videos/s01, s02, s03... (o "s" separa da numeracao do domingo). Com "s", publicar.py ja poe na playlist propria "late night streets" (cria sozinho na primeira vez). publicar.txt: `s01 AAAA-MM-DDT20:00`.
- Cor: cenas/noite.py (uma cor so: azul, violeta ou roxo; alternar entre os videos). Camera lenta 1.5. Rua e carros visiveis. Cerca de 10 min de processamento por minuto de clipe: rodar em segundo plano. Laco de pelo menos 40 s (camera parada: 30 s bastam), ate 95 MB. loops = o que der 3 horas (10800 / duracao do laco, para cima).
- Sempre fazer tambem tiktok-loop.mp4 (recorte em pe, sem audio, ate 3900 kb/s): o TikTok e os Shorts usam.
- Capa: quadro limpo com poste aceso e rua, sem texto. Borrar placa de carro LEGIVEL tambem no video, nao so na capa.
- Titulo: frase curta em minusculas para quem nao consegue dormir, nossa (nao repetir as do she's gone nem as ja usadas). Descricao e tags como nos videos 01 e 02, com "late night streets", "snow at night", "sleep music", "ambient music".
- Musica: 6 faixas de 5 min no ElevenMusic (1 credito cada, downloads ilimitados no Pro): ambient muito lento e melancolico, pads quentes e abafados, muito reverb, som de fita, sem batida, sem sinos, sem voz. Nao citar artistas no pedido. Mesmo tratamento do musicas-02.py.
- FILA (https://videos.pexels.com/video-files/...):
  s01 NEVE, carro andando: loop.mp4, tiktok-loop.mp4 e capa.jpg PRONTOS em videos/s01 (violeta, clipe 35396592/14997957_1920_1080_24fps.mp4, trecho 10 a 67 s). Faltam musica.opus e video.json (loops 129).
  s02 NEVOA, cruzamento com postes e farois: 30339954/13005397_1920_1080_24fps.mp4 (azul, 18 s).
  s03 NEVE, estrada atras de um carro: 35180062/14904049_1920_1080_30fps.mp4 (roxo, 40 s; conferir placa do carro da frente).
  s04 NEVE, rua antiga com trilhos: 6527129/6527129-hd_1920_1080_25fps.mp4 (azul, 71 s).
  s05 CHUVA forte, rua de casas: 14602184/14602184-hd_1920_1080_30fps.mp4 (violeta, 34 s; BORRAR as placas dos dois carros parados).
  Depois: clipes novos com vidIQ find_broll (1 credito por busca), sempre rua vazia a noite com neve, nevoa ou chuva. Manter 3 na fila.
- Titulos mostrados a ele na previa (usar, salvo se ele pedir outro): s01 "you made it through today. sleep now"; s02 "let the fog keep your thoughts tonight"; s03 "the road is quiet. you can be too"; s04 "everyone's asleep. your turn"; s05 "let it rain. close your eyes".

## Painel da Range Rover Sport L320 (amostra enviada em 29/12/2026, AINDA NAO APROVADA: nao usar em video ate ele aprovar)
- Pedido dele: alternar os dois interiores (2006 a 2009 e 2010 a 2013), sempre com painel digital e tela vertical, a estrada real no para-brisa.
- cenas/painel-l320: painel06.npz (painel pronto, violeta, espelhado para volante a esquerda), junta.py (`junta.py painel06.npz LOOP.mp4 INICIO QUADROS SAIDA.mp4`, tudo = INICIO 0 e todos os quadros), monta06.py (como foi feito).
- Foto de base: "2006 Range Rover Sport HST", The Car Spy, CC BY 2.0, commons.wikimedia.org/wiki/File:2006_Range_Rover_Sport_HST_-_Flickr_-_The_Car_Spy_(16).jpg. O credito com a licenca e "modified" e OBRIGATORIO na descricao de todo video que usar o painel. Sem logotipo da marca (ja apagado).
- A estreia (s01) sai SEM painel, como ele aprovou.
