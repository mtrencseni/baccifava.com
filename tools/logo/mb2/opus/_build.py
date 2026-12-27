from _lib import *
import math
def at(l,y): (x0,y0,x1,y1)=l;return x0+(y-y0)*(x1-x0)/(y1-y0)
def inter(a,b):
    sa=(a[2]-a[0])/(a[3]-a[1]);sb=(b[2]-b[0])/(b[3]-b[1])
    y=((b[0]-sb*b[1])-(a[0]-sa*a[1]))/(sa-sb);return (at(a,y),y)
def foot(L,R,H,sl,sr,b,t,cup=.7):
    xl,xr=at(L,H),at(R,H)
    return [('L',(at(R,H-b),H-b)),
      ('C',(at(R,H-b*.42),H-b*.42),(xr+sr*.38,H-t-.35),(xr+sr,H-t)),('L',(xr+sr,H)),
      ('C',(xr,H-cup),(xl,H-cup),(xl-sl,H)),('L',(xl-sl,H-t)),
      ('C',(xl-sl*.38,H-t-.35),(at(L,H-b*.42),H-b*.42),(at(L,H-b),H-b))]
def M(H,x0,xa,xv,xb,x3,thin,thick,vy=None,top=0,s=(6,5,5,6),b=9,t=1.7,ap=(1.5,1.5),cut=None,cup=.7):
    """x0 left foot, xa apex 1 (left edge), xv vertex, xb apex 2 (right edge), x3 right foot (right edge)"""
    vy=vy or H
    hw=lambda dx,dy,w: w*math.hypot(dx,dy)/abs(dy)
    L1l=(xa,top,x0,H);L1r=(xa+thin,top,x0+thin,H)
    dt=hw(xv-xa,vy-top,thick);dn=hw(xb-xv,vy-top,thin)
    D1r=(xa+ap[0],top,xv+dt/2,vy);D1l=(D1r[0]-dt,top,D1r[2]-dt,vy)
    e=xv-dt/2+(cut or 0)
    D2r=(xb-ap[1]+dn,top,e,vy);D2l=(xb-ap[1],top,e-dn,vy)
    L2r=(xb,top,x3,H);L2l=(xb-thick,top,x3-thick,H)
    c=[('M',(xa,top)),('L',(at(D1r,top),top)),('L',inter(D1r,D2l)),('L',(at(D2l,top),top)),('L',(xb,top))]
    c+=foot(L2l,L2r,H,s[2],s[3],b,t,cup)
    c+=[('L',inter(L2l,D2r))]
    c+=[('L',(e,vy)),('L',(xv-dt/2,vy))] if cut else [('L',(e,vy))]
    c+=[('L',inter(D1l,L1r))]+foot(L1l,L1r,H,s[0],s[1],b,t,cup)
    return pos(c)
def B(x,H,st,Wu,Wl,thin,thu,thl,sl=6,stl=None,b=9,t=1.7,w=.47,tail=1):
    """x left edge of stem; Wu/Wl right extremes of the bowls from x"""
    stl=sl if stl is None else stl; yw=w*H;wt=thin
    k=.56;ym=yw/2;yl=(yw+H)/2
    ux=x+Wu;lx=x+Wl;us=x+st+(Wu-st)*.30;ls=x+st+(Wl-st)*.32
    nx=x+st+(Wu-st)*.62
    o=[('M',(x-stl,0)),('L',(us,0)),
       ('C',(us+(ux-us)*k*1.05,0),(ux,ym-ym*k),(ux,ym)),
       ('C',(ux,ym+ym*.5),(nx+(ux-nx)*.55,yw-wt*.55),(nx,yw)),
       ('C',(nx+(lx-nx)*.62,yw+wt*.35),(lx,yl-(H-yl)*.56),(lx,yl+H*.012)),
       ('C',(lx,yl+(H-yl)*.62),(ls+(lx-ls)*.6,H),(ls,H)),
       ('L',(x-sl,H)),('L',(x-sl,H-t)),
       ('C',(x-sl*.38,H-t-.35),(x,H-b*.42),(x,H-b))]
    if stl>0: o+=[('L',(x,b)),('C',(x,b*.42),(x-stl*.38,t+.35),(x-stl,t))]
    else: o+=[('L',(x,0))]
    xs=x+st;iu=ux-thu;il=lx-thl
    ut,ub=thin,yw-wt*.5;um=(ut+ub)/2-.3
    lt,lb=yw+wt*.5,H-thin;lm=(lt+lb)/2
    cu=xs+(iu-xs)*.28;cl=xs+(il-xs)*.26
    ci=[('M',(xs,ut)),('L',(cu,ut)),('C',(cu+(iu-cu)*.6,ut),(iu,um-(um-ut)*.6),(iu,um)),
        ('C',(iu,um+(ub-um)*.6),(cu+(iu-cu)*.55,ub),(cu,ub)),('L',(xs,ub))]
    r=2.5*tail
    cj=[('M',(xs,lt)),('L',(cl,lt)),('C',(cl+(il-cl)*.62,lt),(il,lm-(lm-lt)*.55),(il,lm)),
        ('C',(il,lm+(lb-lm)*.62),(cl+(il-cl)*.6,lb),(cl,lb)),
        ('C',(xs+r*.5,lb),(xs,lb-r*.4),(xs,lb-r*1.5))]
    return [pos(o),neg(ci),neg(cj)]
def pen(segs,a=4.2,bn=1.05,ang=-35,n=3):
    """outline of a stroke drawn with an elliptical broad nib"""
    th=math.radians(ang);ca,sa=math.cos(th),math.sin(th)
    def sup(nx,ny):
        u=(nx*ca+ny*sa)*a;v=(-nx*sa+ny*ca)*bn;m=math.hypot(u,v)
        u,v=u/m*a,v/m*bn;return (u*ca-v*sa,u*sa+v*ca)
    def ev(g,t):
        u=1-t;p0,p1,p2,p3=g
        p=[u**3*p0[k]+3*u*u*t*p1[k]+3*u*t*t*p2[k]+t**3*p3[k] for k in (0,1)]
        e=min(max(t,1e-3),1-1e-3);u=1-e
        d=[3*u*u*(p1[k]-p0[k])+6*u*e*(p2[k]-p1[k])+3*e*e*(p3[k]-p2[k]) for k in (0,1)]
        m=math.hypot(*d);return p,(d[0]/m,d[1]/m)
    def off(g,t,s):
        p,T=ev(g,t);o=sup(-T[1]*s,T[0]*s);return (p[0]+o[0],p[1]+o[1]),T
    def side(s):
        out=[]
        for g in segs:
            for i in range(n):
                t0,t1=i/n,(i+1)/n
                P,T0=off(g,t0,s);Q,T1=off(g,t1,s);Z,_=off(g,(t0+t1)/2,s)
                D=math.dist(P,Q);det=-T0[0]*T1[1]+T1[0]*T0[1]
                rx=(Z[0]-(P[0]+Q[0])/2)*8/3;ry=(Z[1]-(P[1]+Q[1])/2)*8/3
                al=be=D/3
                if abs(det)>.08:
                    A=(-rx*T1[1]+T1[0]*ry)/det;Q2=(T0[0]*ry-T0[1]*rx)/det
                    if .05*D<A<D and .05*D<Q2<D: al,be=A,Q2
                out.append((P,(P[0]+al*T0[0],P[1]+al*T0[1]),(Q[0]-be*T1[0],Q[1]-be*T1[1]),Q))
        return out
    def cap(g,t,sgn):
        p,T=ev(g,t);T=(T[0]*sgn,T[1]*sgn);o=sup(-T[1],T[0])
        s0=((o[0]*ca+o[1]*sa)/a,(-o[0]*sa+o[1]*ca)/bn)
        Z=lambda u,v:(p[0]+u*a*ca-v*bn*sa,p[1]+u*a*sa+v*bn*ca)
        td=(-s0[1],s0[0]);w=Z(*td)
        if (w[0]-p[0])*T[0]+(w[1]-p[1])*T[1]<0: td=(-td[0],-td[1])
        k=.5523
        pt=lambda i,j:Z(s0[0]*i+td[0]*j,s0[1]*i+td[1]*j)
        return [('C',pt(1,k),pt(k,1),pt(0,1)),('C',pt(-k,1),pt(-1,k),pt(-1,0))]
    A=side(1);Bd=side(-1)
    c=[('M',A[0][0])]+[('C',)+g[1:] for g in A]+cap(segs[-1],1,1)
    c+=[('C',g[2],g[1],g[0]) for g in reversed(Bd)]+cap(segs[0],0,-1)
    return pos(c)
def path(*p):
    cur=p[0];o=[]
    for q in p[1:]:
        if isinstance(q[0],(int,float)):
            q=((cur[0]+(q[0]-cur[0])/3,cur[1]+(q[1]-cur[1])/3),(cur[0]+(q[0]-cur[0])*2/3,cur[1]+(q[1]-cur[1])*2/3),q)
        o.append((cur,)+tuple(q));cur=q[2]
    return o
def rect(x0,y0,x1,y1): return pos([('M',(x0,y0)),('L',(x1,y0)),('L',(x1,y1)),('L',(x0,y1))])
L={}
# 1 shared stem
m=M(64,0,6.5,31,63,63,4.7,8.4,top=0,s=(5.5,5,5.5,0),ap=(3,10.6),b=10,t=1.9)
L[1]=fit([m]+B(54.6,64,8.4,33.5,39.5,3.9,7.8,8.6,sl=5.5,stl=0,b=10,t=1.9),3)
# 2 interpunct
m=M(60,0,8.5,30,54,62,4.5,7.9,top=-1.2,s=(4.5,4.5,4.5,4.5),ap=(2.4,2.4),b=9,t=1.8)
dot=pos([('M',(64.6,24.5)),('C',(68.2,26),(72.2,26),(75.8,24.5)),('C',(73.2,27.9),(71.3,32),(70.2,37)),('C',(69.1,32),(67.2,27.9),(64.6,24.5))])
L[2]=fit([m,dot]+B(80,60,7.9,29.5,35,3.8,7.2,8,sl=4.5,b=9,t=1.8),2)
# 3 numeral
m=M(66,8,8,30.5,56,56,4.4,8.2,top=0,s=(4.5,4.5,4.5,4),ap=(4.6,8.4),b=10,t=0,cup=0)
L[3]=fit([m,rect(0,-3.8,106,.2),rect(0,65.8,106,69.8)]+B(66.5,66,8.2,28.5,34,3.6,7.6,8.4,sl=4.5,b=10,t=0),4)
# 4 swash
N=dict(a=4.0,bn=1.1,ang=-38)
L[4]=fit([pen(path((9,76.5),((15,73),(18.5,66),(21,59.5)),(29,37)),**N),
   pen(path((29,37),(38,72)),**N),pen(path((38,72),(56,37)),**N),
   pen(path((56,37),((54,48),(51,60),(51,68)),((51,75),(56,75.5),(61,70.5))),**N),
   pen(path((73,34),((71.5,48),(69.5,62),(67,77.5))),**N),
   pen(path((5,31),((13,20),(26,14),(44,19)),((58,23),(66,23.5),(77,23.5)),((93,23.5),(93,45),(73,51)),((99,49),(98,77),(72,78.5)),((54,79.5),(42,87),(20,86.5))),**N)],3)
# 5 nested
def ear(x0,x1,b,s,t,d):
    """outer serif on an apex; x0 = edge at top, x1 = edge at depth b, d = -1 left, 1 right"""
    return pos([('M',(x0+d*s,0)),('L',(x0-d*3,0)),('L',(x1-d*3,b)),('L',(x1,b)),('C',(x0+(x1-x0)*.42,b*.42),(x0+d*s*.38,t+.35),(x0+d*s,t))])
m=M(92,0,6.5,44.5,83,89.5,5.8,10.8,vy=47,top=0,s=(5.5,5.5,5.5,5.5),ap=(6,6),b=12,t=2.3)
e1=ear(6.5,6.5-6.5*11/92,11,5.5,2.3,-1);e2=ear(83,83+6.5*11/92,11,5.5,2.3,1)
L[5]=fit([m,e1,e2]+tr(B(0,40,6.8,22.5,26.5,3.3,6.2,6.8,sl=4,b=6,t=1.8),31.2,52),3)
if __name__=='__main__':
    fs=[]
    for i in sorted(L):
        fn='mb-%d.svg'%i
        with open(fn,'w') as h: h.write(svg(L[i],'MB'))
        fs.append(fn)
    sheet(fs,'_sheet.png')
