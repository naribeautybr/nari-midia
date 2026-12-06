# Gera trilhas instrumentais com ACE-Step (Apache 2.0, uso comercial permitido).
# Linha de trilhas/pedidos.txt: nome|segundos|seed|tags de estilo
import os, subprocess, time, traceback
os.makedirs('trilhas/geradas', exist_ok=True)
pedidos=[l.strip() for l in open('trilhas/pedidos.txt') if l.strip() and not l.startswith('#')]
import torchaudio, soundfile as sf
def _save(path, src, sample_rate=44100, **kw):
    a=src.detach().cpu().float().numpy()
    sf.write(str(path), a.T if a.ndim==2 else a, int(sample_rate))
torchaudio.save=_save
from acestep.pipeline_ace_step import ACEStepPipeline
pipe=ACEStepPipeline(dtype='float32', torch_compile=False, cpu_offload=False)
log=open('trilhas/geradas/log.txt','a')
for p in pedidos:
    nome,seg,seed,tags=[x.strip() for x in p.split('|',3)]
    mp3=f'trilhas/geradas/{nome}.mp3'
    if os.path.exists(mp3): continue
    t=time.time()
    try:
        wav=f'/tmp/{nome}.wav'
        pipe(format='wav', audio_duration=float(seg), prompt=tags, lyrics='[instrumental]', infer_step=27,
             guidance_scale=15, scheduler_type='euler', cfg_type='apg', omega_scale=10, manual_seeds=[int(seed)],
             guidance_interval=0.5, guidance_interval_decay=0, min_guidance_scale=3, use_erg_tag=True,
             use_erg_lyric=False, use_erg_diffusion=True, oss_steps=None, save_path=wav)
        import glob
        src=wav if os.path.exists(wav) else sorted(glob.glob('/tmp/'+nome+'*'))[-1]
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',src,'-c:a','libmp3lame','-b:a','192k',mp3],check=True)
        log.write(f'{nome}: ok em {time.time()-t:.0f}s\n')
    except Exception:
        log.write(f'{nome}: ERRO\n{traceback.format_exc()}\n')
    log.flush()
