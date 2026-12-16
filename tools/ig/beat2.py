# Usage: python3 tools/ig/beat2.py <out.mp3> [semitones] [order of the 4 chords, e.g. 2310]  (own 0-credit beat, no third-party audio)
# Second original 0-credit beat (G10 Los Angeles): 128.6 BPM = 14 frames per beat at 30 fps, D minor, offbeat bass + plucked arp,
# cuts exactly on the beat: hook 4, quests 3x4, phone 5, ask 6, end 4 beats (14.47 s).
import numpy as np, subprocess, sys
SR=44100; DUR=15.0; N=int(SR*DUR); out=np.zeros((N,2))
beat=14/30; t0=0.0
cuts=[b*14/30 for b in (0,4,8,12,16,21,27)]
rng=np.random.default_rng(21)
ST=2**((int(sys.argv[2]) if len(sys.argv)>2 else 0)/12); ORD=sys.argv[3] if len(sys.argv)>3 else '0123'
def add(sig,at,pan=0.0,g=1.0):
    i=int(at*SR); n=min(len(sig),N-i)
    if n<=0: return
    out[i:i+n,0]+=sig[:n]*g*(1-pan); out[i:i+n,1]+=sig[:n]*g*(1+pan)
def env(n,a=0.002,d=0.2):
    t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-t/d)
def kick():
    n=int(.35*SR); t=np.arange(n)/SR; f=45+110*np.exp(-t*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)
def clap():
    n=int(.25*SR); return rng.standard_normal(n)*env(n,.001,.06)*0.5
def hat(o=False):
    n=int((.18 if o else .05)*SR); x=rng.standard_normal(n); x=np.diff(x,prepend=0)
    return x*env(n,.001,.06 if o else .015)*0.25
def saw(f,n):
    t=np.arange(n)/SR; return 2*((t*f)%1)-1
def bass(f,l):
    n=int(l*SR); x=saw(f,n)+0.5*np.sin(2*np.pi*f/2*np.arange(n)/SR)
    # simple lowpass
    y=np.zeros(n); a=0.08
    for i in range(1,n): y[i]=y[i-1]+a*(x[i]-y[i-1])
    return y*env(n,.005,.18)*0.6
def stab(fs,l):
    n=int(l*SR); x=sum(saw(f,n)+saw(f*1.005,n) for f in fs)/len(fs)
    y=np.zeros(n); a=0.25
    for i in range(1,n): y[i]=y[i-1]+a*(x[i]-y[i-1])
    return y*env(n,.003,.12)*0.28
def crash():
    n=int(1.2*SR); x=rng.standard_normal(n); x=np.diff(x,prepend=0)
    return x*env(n,.001,.35)*0.22
def riser(l):
    n=int(l*SR); x=rng.standard_normal(n); t=np.arange(n)/SR
    return x*(t/l)**2*0.15
A=55.0; notes={'D':36.71*2,'Bb':58.27,'F':43.65*2,'C':65.41}
prog=[['D','Bb','F','C'][int(k)] for k in ORD]*2
notes={k:v*ST for k,v in notes.items()}
chords={'D':[293.7,349.2,440],'Bb':[233.1,293.7,349.2],'F':[261.6,349.2,440],'C':[261.6,329.6,392]}
chords={k:[f*ST for f in v] for k,v in chords.items()}
nb=int(DUR/beat)+1
for b in range(nb):
    at=t0+b*beat
    if at>=DUR: break
    bar=b//4; ch=prog[bar%8]
    add(kick(),at,g=0.9)
    if b%4 in (1,3): add(clap(),at,g=0.8)
    add(hat(), at+beat/2, pan=0.3)
    if b%2==1: add(hat(True), at+beat*0.75, pan=-0.3, g=0.6)
    add(bass(notes[ch],beat*0.45), at+beat/2)
    add(bass(notes[ch]*2,beat*0.2), at+beat*0.75, g=0.5)
    for k in range(4): add(stab([chords[ch][(b*4+k)%3]*2],beat*0.3), at+k*beat/4, pan=0.35 if k%2 else -0.35, g=0.75)
    if b%4 in (0,2): add(stab(chords[ch],beat*0.6), at+beat*0.75, g=0.8)
for c in cuts: add(crash(),c,g=1.0); add(kick(),c,g=0.6)
add(riser(1.8), cuts[-1]-1.8)
out/=np.max(np.abs(out))*1.12
fade=np.ones(N); fl=int(0.6*SR); fade[-fl:]=np.linspace(1,0,fl); out*=fade[:,None]
pcm=(out*32767).astype('<i2').tobytes()
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','2','-i','-','-b:a','192k',sys.argv[1]],input=pcm,check=True)
print('ok')
