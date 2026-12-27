import math,zlib,struct,re
# contour: list of ('M',p) ('L',p) ('C',a,b,p); implicitly closed
def flat(c,n=24):
    out=[];cur=None
    for s in c:
        if s[0] in 'ML': out.append(s[1]);cur=s[1]
        else:
            a,b,p=s[1:]
            for i in range(1,n+1):
                t=i/n;u=1-t
                out.append(tuple(u**3*cur[k]+3*u*u*t*a[k]+3*u*t*t*b[k]+t**3*p[k] for k in (0,1)))
            cur=p
    return out
def area(c):
    f=flat(c);return sum(f[i-1][0]*f[i][1]-f[i][0]*f[i-1][1] for i in range(len(f)))/2
def rev(c):
    pts=[s[-1] for s in c];out=[('M',pts[-1])]
    for i in range(len(c)-1,0,-1):
        s=c[i]
        out.append(('L',pts[i-1]) if s[0]=='L' else ('C',s[2],s[1],pts[i-1]))
    return out
def pos(c): return c if area(c)>0 else rev(c)
def neg(c): return c if area(c)<0 else rev(c)
def tr(cs,dx,dy,k=1): return [[(s[0],)+tuple((p[0]*k+dx,p[1]*k+dy) for p in s[1:]) for s in c] for c in cs]
def bbox(cs):
    P=[p for c in cs for p in flat(c)];X=[p[0] for p in P];Y=[p[1] for p in P]
    return min(X),min(Y),max(X),max(Y)
def fit(cs,m=4,dy=0):
    a,b,c,d=bbox(cs);k=(100-2*m)/max(c-a,d-b)
    return tr(cs,50-k*(a+c)/2,50-k*(b+d)/2+dy,k)
def f(v):
    r=('%.2f'%v).rstrip('0').rstrip('.');return '0' if r in ('-0','') else r
def svg(cs,title):
    d=[]
    for c in cs:
        d.append(''.join(s[0]+' '.join(f(p[0])+' '+f(p[1]) for p in s[1:]) for s in c)+'Z')
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="MB">\n  <title>%s</title>\n  <path fill="currentColor" d="%s"/>\n</svg>\n'%(title,'\n    '.join(d))
def parse(path):
    t=open(path).read();out=[]
    for d in re.findall(r' d="([^"]*)"',t):
        for sub in d.split('Z'):
            c=[]
            for k,a in re.findall(r'([MLC])([^MLC]*)',sub):
                v=[float(x) for x in re.findall(r'-?\d*\.?\d+',a)]
                c.append((k,)+tuple(zip(v[::2],v[1::2])))
            if c: out.append(c)
    return out
def raster(cs,N,SS=5):
    k=N/100;E=[]
    for c in cs:
        P=[(x*k,y*k) for x,y in flat(c)]
        for i in range(len(P)):
            a,b=P[i-1],P[i]
            if a[1]!=b[1]: E.append((a,b,1) if a[1]<b[1] else (b,a,-1))
    img=[[0.0]*N for _ in range(N)]
    for j in range(N*SS):
        y=(j+.5)/SS;xs=sorted((a[0]+(y-a[1])*(b[0]-a[0])/(b[1]-a[1]),w) for a,b,w in E if a[1]<=y<b[1])
        w=0;row=img[j//SS]
        for i in range(len(xs)):
            if w==0: st=xs[i][0]
            w+=xs[i][1]
            if w==0:
                l,r=max(0,st),min(N,xs[i][0])
                for x in range(int(l),min(N,int(r)+1)):
                    row[x]+=max(0,min(r,x+1)-max(l,x))/SS
    return img
def png(path,px):
    raw=b''.join(b'\0'+bytes(v for p in r for v in p) for r in px)
    ch=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d))
    with open(path,'wb') as h:
        h.write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR',struct.pack('>IIBBBBB',len(px[0]),len(px),8,2,0,0,0))+ch(b'IDAT',zlib.compress(raw))+ch(b'IEND',b''))
def sheet(files,out,big=380):
    W=len(files)*(big+20);H=big+20+110+110
    L=((243,253,253),(20,48,63));D=((13,31,43),(243,253,253))
    px=[[L[0]]*W for _ in range(H)]
    for y in range(big+20+110,H): px[y]=[D[0]]*W
    def put(cs,N,X,Y,pal):
        im=raster(cs,N)
        for y in range(N):
            for x in range(N):
                a=min(1,im[y][x]);px[Y+y][X+x]=tuple(round(pal[0][i]*(1-a)+pal[1][i]*a) for i in range(3))
    for i,fn in enumerate(files):
        cs=parse(fn);X=i*(big+20)+10
        put(cs,big,X,10,L)
        for r,pal in ((big+30,L),(big+140,D)):
            x=X
            for n in (88,48,32,24,16): put(cs,n,x,r,pal);x+=n+22
    png(out,px)
