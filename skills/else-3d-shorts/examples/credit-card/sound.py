# Music bed and sound effects for the credit card Short. Usage: python sound.py <outdir>
import numpy as np, sys
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR=48000; DUR=40.0; N=int(SR*DUR); rng=np.random.default_rng(22)
f_=lambda b,x,k:sosfilt(butter(2,b,k,fs=SR,output='sos'),x)
lp=lambda x,f:f_(f,x,'low'); hp=lambda x,f:f_(f,x,'high'); bp=lambda x,a,b:f_([a,b],x,'band')
T=lambda d:np.arange(int(SR*d))/SR
noise=lambda d:rng.standard_normal(int(SR*d))
def exp(d,tau,att=.002): t=T(d); return np.minimum(1,t/att)*np.exp(-t/tau)
def room(d=1.2,tau=.28,br=5200):
    n=lp(rng.standard_normal((2,int(SR*d))),br)*np.exp(-np.arange(int(SR*d))/SR/tau); return n/np.sqrt((n**2).sum(1,keepdims=True))
class Bus:
    def __init__(s): s.d=np.zeros((2,N+SR*4)); s.w=np.zeros((2,N+SR*4))
    def add(s,x,t,g=1,pan=0,wet=.15):
        i=int(t*SR)
        if i<0: x=x[-i:]; i=0
        n=min(len(x),s.d.shape[1]-i); L=np.cos((pan+1)*np.pi/4)*1.41; R=np.sin((pan+1)*np.pi/4)*1.41
        for c,q in((0,L),(1,R)): s.d[c,i:i+n]+=x[:n]*g*q; s.w[c,i:i+n]+=x[:n]*g*q*wet
    def out(s,ir): return (s.d+np.stack([fftconvolve(s.w[c],ir[c])[:s.w.shape[1]] for c in(0,1)]))[:,:N]
sfx=Bus()
def modal(fr,ta,am,d=1.2,att=.001):
    t=T(d); return sum(a*np.sin(2*np.pi*f*t+i)*np.exp(-t/q) for i,(f,q,a) in enumerate(zip(fr,ta,am)))*np.minimum(1,t/att)
def beep(p=1.0):      # contactless terminal: soft click, two clean tones
    x=np.zeros(int(SR*.6)); 
    for t0,f in((0,1318*p),(.085,1760*p)):
        t=T(.4); y=(np.sin(2*np.pi*f*t)+.18*np.sin(4*np.pi*f*t))*np.minimum(1,t/.004)*np.exp(-t/.11); i=int(t0*SR); x[i:i+len(y)]+=y
    c=bp(noise(.02),1500,6000)*exp(.02,.004); x[:len(c)]+=.5*c; return x
def buzz():
    x=np.zeros(int(SR*.6))
    for t0 in(0,.17):
        t=T(.14); y=lp(np.sign(np.sin(2*np.pi*196*t))+.7*np.sign(np.sin(2*np.pi*207*t)),1800)*np.minimum(1,t/.006)*np.minimum(1,(.14-t)/.02); i=int(t0*SR); x[i:i+len(y)]+=y
    return x*.6
def whoosh(d=.42,lo=300,hi=3800):
    t=T(d); k=np.sin(np.pi*t/d)**2; n=noise(d); out=np.zeros_like(n); B=12
    for i in range(B):
        fc=lo*(hi/lo)**(i/(B-1)); w=np.exp(-((np.log(fc/lo)/np.log(hi/lo))-np.sin(np.pi*t/d)*.85)**2/.03); out+=bp(n,fc*.8,fc*1.25)*w
    return out*k
def thud(f=70,d=.5,tau=.12): t=T(d); return np.sin(2*np.pi*(f*t+f*.05*(1-np.exp(-t/.03))*1.2))*exp(d,tau)+.35*lp(noise(d),500)*exp(d,.03)
def wood(): return modal([310,620,1180,2050],[.05,.035,.02,.01],[1,.6,.4,.25],.4)+.8*bp(noise(.4),700,3500)*exp(.4,.008)+.6*thud(110,.4,.05)[:int(SR*.4)]
def clink(): return modal([2380,3920,5610,7450],[.22,.14,.08,.05],[1,.55,.35,.2],.9)+.2*hp(noise(.9),4000)*exp(.9,.004)
def coin(p): return modal([3100*p,4870*p,6900*p,8900*p],[.10,.08,.05,.03],[1,.7,.5,.3],.4)+.25*hp(noise(.4),5000)*exp(.4,.003)
def tick(p=1): return bp(noise(.03),1800*p,5200*p)*exp(.03,.004)+.3*np.sin(2*np.pi*2400*p*T(.03))*exp(.03,.005)
def paper(d=.18): 
    n=noise(d); g=np.abs(lp(noise(d),90)); return bp(n,1800,9000)*g/g.max()*np.sin(np.pi*T(d)/d)
def pop(p=1): t=T(.12); return np.sin(2*np.pi*(420*p*t+900*p*t*t*2))*exp(.12,.03,.003)
def brick(): return .8*thud(120,.3,.045)+.5*bp(noise(.3),400,2200)*exp(.3,.02)
def riser(d): t=T(d); n=noise(d); return (hp(n,1200)*.5*(t/d)**2.5+np.sin(2*np.pi*(180*t+300*t*t/d))*.25*(t/d)**2)
def boom(): t=T(1.4); return np.sin(2*np.pi*(38*t+18*(1-np.exp(-t/.08))*.3))*np.exp(-t/.4)*np.minimum(1,t/.003)+.4*lp(noise(1.4),900)*exp(1.4,.05)
# --- cues on the film clock
for c in(2.72,4.04,5.55,9.05,13.04,16.74,20.80,22.16,28.52,29.82,32.72,36.22,39.02): sfx.add(whoosh(),c-.21,.75,rng.uniform(-.4,.4),.25)
for i,t in enumerate((.62,1.16,1.72)): sfx.add(beep(1+.06*i),t,.50,.1); sfx.add(thud(150,.2,.03),t-.04,.4)
for t,p in((3.44,1),(4.92,1.06),(7.50,1.12)): sfx.add(beep(p),t,.6); sfx.add(thud(95,.3,.07),t,.6)
def count(a,b,n,g=.35):
    for i in range(n): k=i/(n-1); sfx.add(tick(.8+.5*k),a+(b-a)*(1-(1-k)**.6),g*(.6+.4*rng.random()),rng.uniform(-.3,.3),.05)
count(4.16,4.76,14);count(5.70,6.90,26);sfx.add(boom(),6.90,.9);sfx.add(clink(),6.90,.35,wet=.5)
sfx.add(pop(),8.31,.6); sfx.add(clink(),8.6,.4,wet=.4)
sfx.add(wood(),10.07,1.3,.4,.6);sfx.add(boom(),10.07,.5)
sfx.add(clink(),11.35,.8,-.2,.35);sfx.add(thud(90,.4,.08),11.33,1)
sfx.add(buzz(),13.46,.9)
for i in range(24): sfx.add(paper(.10+.05*rng.random()),14.19+(i/23)**.8*1.75,.55,rng.uniform(-.6,.6),.12)
sfx.add(thud(90,.3,.06),15.96,.8)
for i in range(46): sfx.add(coin(rng.uniform(.8,1.25)),16.84+rng.random()**1.2*1.75,.13+.12*rng.random(),rng.uniform(-.8,.8),.2)
sfx.add(pop(1),19.16,.8,-.3);sfx.add(pop(1.3),20.04,.8,.3)
for t in(19.10,19.98):
    q=T(.22);sfx.add(np.sin(2*np.pi*165*q)*np.sign(np.sin(2*np.pi*28*q))*np.sin(np.pi*q/.22)*.4,t,.6)
def neon(t0):
    for a,d in((0,.05),(.11,.04),(.2,.10),(.36,.5)):
        q=T(d);h=lp(np.sign(np.sin(2*np.pi*120*q)),2600)*.3+hp(noise(d),3000)*.12*np.exp(-q/.02);sfx.add(h*np.minimum(1,(d-q)/.02)*np.minimum(1,q/.002),t0+a,.55,wet=.2)
neon(21.35);neon(28.62)
sfx.add(whoosh(.5,200,1500),23.6,.5)
for t0 in(25.02,25.98):
    for i in range(6): sfx.add(tick(.7+.06*i),t0+i*.055,.75,-.4 if t0<25.5 else .4)
sfx.add(riser(.6),26.56,.55);sfx.add(boom(),27.16,1.1)
for i in range(22): sfx.add(coin(rng.uniform(.6,1)),27.16+rng.random()*.5,.12,rng.uniform(-.8,.8),.3)
sfx.add(buzz(),27.88,.95)
sfx.add(beep(1.12),29.2,.6)
for i in range(11): sfx.add(coin(1+.02*i),30.0+i*.19,.30,-.4+.08*i,.2)
for i in range(10): sfx.add(brick(),32.80+i*.055,.55,rng.uniform(-.5,.5),.08)
sfx.add(paper(.25),34.12,.7);sfx.add(pop(.8),34.14,.6);count(34.54,35.38,16);sfx.add(clink(),35.42,.35,wet=.4);sfx.add(boom(),35.42,.45)
sfx.add(paper(.5),36.24,1.0);sfx.add(thud(90,.3,.06),37.24,.7)
q=T(.42);sfx.add(bp(noise(.42),2200,6500)*(.6+.4*np.sin(2*np.pi*9*q))*np.sin(np.pi*q/.42),37.24,.45)
# --- music: 120 BPM muted-funk groove in A minor; loops cleanly at 40 s (20 bars)
mus=Bus(); B=.5; mid=lambda n:440*2**((n-69)/12)
def pluck(n,d=.35,b=1800):
    t=T(d);f=mid(n);y=sum(np.sin(2*np.pi*f*k*t+k)/k*np.exp(-t*(5+k*3.2)) for k in range(1,9));return lp(y,b)*np.minimum(1,t/.003)
def bass(n,d): t=T(d);f=mid(n);return lp(np.sin(2*np.pi*f*t)+.45*np.tanh(3*np.sin(2*np.pi*f*t)),520)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.03)*np.exp(-t/.5)
def kick(): t=T(.35);return np.sin(2*np.pi*(48*t+5.2*(1-np.exp(-t/.022))))*np.exp(-t/.11)
def snap(): x=np.zeros(int(SR*.2));
def clap():
    x=np.zeros(int(SR*.25))
    for o in(0,.011,.022): n=bp(noise(.2),900,4200)*exp(.2,.03 if o>.02 else .006); i=int(o*SR); x[i:i+len(n)]+=n
    return x
def hat(o=False): return hp(noise(.12 if o else .05),7500)*exp(.12 if o else .05,.04 if o else .011)
def pad(ns,d):
    t=T(d);y=sum(np.sin(2*np.pi*mid(n)*(1+dt)*t+rng.random()*6) for n in ns for dt in(-.0018,.0018));return lp(y,1400)*np.sin(np.pi*np.clip(t/d,0,1))**.5
prog=[(45,[57,60,64,67]),(41,[57,60,65,69]),(48,[55,60,64,67]),(43,[55,59,62,65])]
for bar in range(20):
    t0=bar*2.0;r,ch=prog[bar%4]
    quiet=bar in(5,10,11) ; lift=bar in(3,4,8,9,16,17); stop=bar==13
    mus.add(pad(ch,2.2),t0-.05,.055,wet=.5)
    for s in(range(16)):
        ts=t0+s*.125+(.018 if s%2 else 0)
        if stop and s>=8: continue
        if not quiet:
            if s in(0,6,10): mus.add(kick(),ts,.85,wet=.02)
            if s in(4,12): mus.add(clap(),ts,.30,wet=.3)
            if s%2==0 or lift: mus.add(hat(s==14),ts,.10+.05*(s%4==2),.3,.05)
        elif s in(0,8): mus.add(kick(),ts,.5)
        if s in(0,3,6,10,13): mus.add(bass(r-(12 if r>44 else 0)+(12 if s==13 else 0),.22),ts,.55 if not quiet else .3,wet=.03)
        if s in(2,5,8,11,14): mus.add(pluck(ch[(s+bar)%4]+12),ts,.17 if not quiet else .22,-.35 if s%4 else .35,.35)
        if lift and s in(0,4,7,12): mus.add(pluck(ch[(s//3)%4]+24,.6,3600),ts,.09,0,.6)
ir=room()
for name,b in(('sfx',sfx),('music',mus)):
    y=b.out(ir if name=='sfx' else room(1.6,.4,4200)); 
    if name=='sfx': y=np.tanh(y/np.abs(y).max()*2.2)
    y=y/np.abs(y).max()*.8
    k=int(.012*SR); y[:,-k:]*=np.linspace(1,0,k)
    wavfile.write(f'{sys.argv[1]}/{name}.wav',SR,(y.T*32767).astype(np.int16))
