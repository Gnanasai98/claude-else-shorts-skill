"""Builds the organic meshes (hand holding a card, supercar) from signed distance fields -> meshes.json (base64)."""
import numpy as np, json, base64, sys
from skimage.measure import marching_cubes
def grid(lo,hi,h):
    ax=[np.arange(l,u+h,h,dtype=np.float32) for l,u in zip(lo,hi)]
    return np.stack(np.meshgrid(*ax,indexing='ij'),-1)
def cap(p,a,b,ra,rb):
    a=np.array(a,np.float32);b=np.array(b,np.float32);ab=b-a
    t=np.clip(((p-a)@ab)/(ab@ab),0,1)
    return np.linalg.norm(p-a-t[...,None]*ab,axis=-1)-(ra+(rb-ra)*t)
def smin(a,b,k):
    h=np.maximum(k-np.abs(a-b),0)/k
    return np.minimum(a,b)-h*h*h*k/6
def smax(a,b,k): return -smin(-a,-b,k)
def ell(p,c,r):
    q=(p-np.array(c,np.float32))/np.array(r,np.float32)
    k=np.linalg.norm(q,axis=-1); k2=np.linalg.norm(q/np.array(r,np.float32),axis=-1)+1e-9
    return k*(k-1)/k2
def export(f,lo,hi,h,color):
    g=grid(lo,hi,h); d=f(g)
    v,t,_,_=marching_cubes(d,0,spacing=(h,)*3); v=(v+np.array(lo)).astype(np.float32)
    e=h*.6; n=np.stack([f(v+np.eye(3,dtype=np.float32)[i]*e)-f(v-np.eye(3,dtype=np.float32)[i]*e) for i in range(3)],-1)
    n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    c=np.clip(color(v,n),0,1)
    lo_=v.min(0);sc=(v.max(0)-lo_)
    # orientation check
    a,b,cc=v[t[:,0]],v[t[:,1]],v[t[:,2]]
    if (np.cross(b-a,cc-a)*n[t[:,0]]).sum()<0: t=t[:,::-1]
    B=lambda x:base64.b64encode(np.ascontiguousarray(x).tobytes()).decode()
    print(len(v),len(t))
    return dict(lo=lo_.tolist(),sc=sc.tolist(),p=B(np.round((v-lo_)/sc*65535).astype(np.uint16)),n=B(np.round(n*127).astype(np.int8)),c=B(np.round(c*255).astype(np.uint8)),i=B(t.astype(np.uint32)))
# ---------------- hand: card lies in XY plane, z toward viewer
F=[ # MCP, PIP, DIP, tip, radius
 [(.52,.06,-.24),(.20,.27,-.29),(.0,.33,-.20),(-.13,.33,-.115),.103],
 [(.57,-.15,-.29),(.22,.05,-.41),(-.03,.07,-.32),(-.17,.06,-.19),.108],
 [(.57,-.37,-.29),(.22,-.20,-.43),(-.02,-.19,-.35),(-.15,-.19,-.23),.102],
 [(.52,-.58,-.24),(.22,-.45,-.36),(.04,-.44,-.30),(-.07,-.43,-.20),.088]]
W=(.62,-1.38,-.10)
TH=[(.50,-.98,.02),(.30,-.50,.13),(.12,-.08,.185),(.02,.21,.115)]
def finger(p,f):
    a,b,c,d,r=f
    x=smin(cap(p,a,b,r*1.12,r*1.02),cap(p,b,c,r*1.04,r*.95),.05)
    return smin(x,cap(p,c,d,r*.95,r*.86),.05)
def nail(p):
    a=np.array(TH[2]);b=np.array(TH[3]);ax=(b-a)/np.linalg.norm(b-a)
    up=np.array([0,0,1.])-ax*ax[2];up/=np.linalg.norm(up);sd=np.cross(ax,up)
    q=p-(b-ax*.0+up*.062); q=np.stack([q@sd,q@ax,q@up],-1).astype(np.float32)
    return ell(q,(0,0,0),(.066,.086,.042))
def hand(p):
    fs=[finger(p,f) for f in F]
    x=fs[0]
    for f in fs[1:]: x=smin(x,f,.028)
    palm=cap(p,W,F[0][0],.20,.135)
    for f,ra,rb in ((F[1],.20,.14),(F[2],.20,.135),(F[3],.19,.12)): palm=smin(palm,cap(p,W,f[0],ra,rb),.09)
    palm=smin(palm,cap(p,W,(.95,-2.5,-.18),.205,.25),.12)
    x=smin(x,palm,.09)
    t=smin(cap(p,(.60,-1.18,-.04),TH[0],.18,.185),cap(p,TH[0],TH[1],.185,.135),.1)
    t=smin(t,cap(p,TH[1],TH[2],.132,.118),.06); t=smin(t,cap(p,TH[2],TH[3],.118,.098),.05)
    x=smin(x,t,.10)
    n=nail(p)
    x=np.where(np.abs(n)<.018, x+ .005*(1-np.abs(n)/.018), x)   # groove round the nail
    return np.minimum(x, n)
def handcol(v,n):
    base=np.array([.72,.44,.29]); c=np.tile(base,(len(v),1))
    def tint(center,r,col,a):
        w=np.exp(-((v-np.array(center))**2).sum(1)/(r*r))[:,None]*a
        c[:]=c*(1-w)+np.array(col)*w
    for f in F: tint(f[3],.13,(.86,.50,.38),.7); tint(f[1],.10,(.60,.33,.22),.45); tint(f[0],.13,(.64,.36,.24),.35)
    tint(TH[3],.16,(.86,.50,.38),.55); tint(TH[2],.10,(.60,.33,.22),.45); tint(TH[1],.13,(.66,.38,.26),.3)
    c[nail(v)<.004]=(.90,.60,.50)
    return c
# ---------------- supercar: x forward, y up, z side. length ~4.5
def interp(x,xs,ys):
    from scipy.interpolate import PchipInterpolator
    return PchipInterpolator(xs,ys,extrapolate=True)(np.clip(x,xs[0],xs[-1])).astype(np.float32)
HX=[-2.25,-1.9,-1.3,-.6,.3,1.1,1.7,2.1,2.3];HY=[.92,.98,.95,.90,.84,.78,.66,.50,.40]
WX=[-2.25,-1.8,-1.2,-.3,.4,1.2,1.8,2.15,2.3];WY=[.82,.95,1.0,.93,.92,.98,.93,.78,.62]
CX=[-1.75,-1.2,-.6,-.1,.35,.8,1.15];CY=[.86,1.04,1.19,1.22,1.14,.94,.74]
WH=[(1.38,.36),(-1.32,.38)]
def car(p):
    x,y,z=p[...,0],p[...,1],np.abs(p[...,2])
    # belt line pinch: body widest at y=.55
    w=interp(x,WX,WY)-.16*np.clip(y-.58,0,1)**1.0-.25*np.clip(.36-y,0,1)
    w=w-.05*np.exp(-((y-.50)/.09)**2)*np.exp(-((x+.05)/.8)**2)       # side scallop
    top=interp(x,HX,HY)+.055*np.exp(-((z-.80)/.16)**2)*(np.exp(-((x-1.38)/.5)**2)+1.1*np.exp(-((x+1.32)/.55)**2)) # fenders
    d=smax((y-top)*.95,(z-w)*.95,.16); d=smax(d,.17-y,.06); d=smax(d,np.abs(x+0.0)-2.28,.12)
    for wx,r in WH: d=smax(d,-np.maximum(np.hypot(x-wx,y-.36)-r-.055,.62-z),.03)
    # front intakes
    d=smax(d,-ell(np.stack([x,y,z],-1),(2.28,.33,.45),(.30,.085,.26)),.03)
    # side intake
    d=smax(d,-ell(np.stack([x,y,z],-1),(-.62,.60,1.0),(.42,.13,.16)),.04)
    return d
def cabin(p):
    x,y,z=p[...,0],p[...,1],np.abs(p[...,2])
    w=interp(x,[-1.75,-1,-.2,.6,1.15],[.42,.70,.74,.70,.52])-.42*np.clip(y-.80,0,1)
    d=smax((y-interp(x,CX,CY))*.9,(z-w)*.92,.10); d=smax(d,.6-y,.02); return smax(d,np.abs(x+.3)-1.46,.05)
white=lambda v,n:np.ones((len(v),3))
def carcol(v,n):
    c=np.ones((len(v),3)); z=np.abs(v[:,2])
    dark=(ell(v,(2.28,.33,.45),(.33,.10,.29))<0)|(ell(v,(-.62,.60,1.0),(.44,.145,.18))<0)|(v[:,1]<.225)
    for wx,r in WH: dark|=(np.hypot(v[:,0]-wx,v[:,1]-.36)<r+.05)&(z<np.interp(v[:,0],WX,WY)-.03)
    c[dark]=.02; return c
out={'hand':export(hand,(-.45,-2.5,-.75),(1.35,.45,.5),.0175,handcol),
     'car':export(car,(-2.45,.05,-1.15),(2.45,1.15,1.15),.021,carcol),
     'cabin':export(cabin,(-1.95,.5,-.9),(1.35,1.35,.9),.03,white)}
json.dump(out,open('meshes.json','w')); print(len(open('meshes.json').read())//1024,'KB')
