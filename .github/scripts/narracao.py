"""Narração grátis com Piper TTS (MIT, voz pt_BR faber). Lê narracao/pedidos.txt: nome|texto. Gera narracao/<nome>.mp3 se ainda não existir."""
import subprocess, os
for linha in open('narracao/pedidos.txt', encoding='utf-8'):
    linha = linha.strip()
    if not linha or linha.startswith('#') or '|' not in linha: continue
    nome, texto = [x.strip() for x in linha.split('|', 1)]
    mp3 = f'narracao/{nome}.mp3'
    if os.path.exists(mp3): continue
    wav = f'/tmp/{nome}.wav'
    subprocess.run(['piper', '--model', 'voz/pt_BR-faber-medium.onnx', '--output_file', wav], input=texto.encode(), check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-af', 'loudnorm=I=-16:TP=-1.5', '-b:a', '128k', mp3], check=True)
    print('ok', mp3)
