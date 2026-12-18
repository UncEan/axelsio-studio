import pymupdf, sys
d=pymupdf.open(sys.argv[1]); out=sys.argv[2]
p=d[6]; r=pymupdf.Rect(170,380,840,500)
sym=None; glyphs=[]
def f(v): return f"{v:.2f}".rstrip('0').rstrip('.')
def path(items, ox, oy):
    s=[]; cur=None
    for it in items:
        k=it[0]
        if k=='l':
            a,b=it[1],it[2]
            if cur is None or (abs(cur.x-a.x)>0.01 or abs(cur.y-a.y)>0.01): s.append(f"M{f(a.x-ox)} {f(a.y-oy)}")
            s.append(f"L{f(b.x-ox)} {f(b.y-oy)}"); cur=b
        elif k=='c':
            a,c1,c2,b=it[1:5]
            if cur is None or (abs(cur.x-a.x)>0.01 or abs(cur.y-a.y)>0.01): s.append(f"M{f(a.x-ox)} {f(a.y-oy)}")
            s.append(f"C{f(c1.x-ox)} {f(c1.y-oy)} {f(c2.x-ox)} {f(c2.y-oy)} {f(b.x-ox)} {f(b.y-oy)}"); cur=b
        elif k=='re':
            q=it[1]; s.append(f"M{f(q.x0-ox)} {f(q.y0-oy)}H{f(q.x1-ox)}V{f(q.y1-oy)}H{f(q.x0-ox)}Z"); cur=None
        elif k=='qu':
            q=it[1]; pts=[q.ul,q.ur,q.lr,q.ll]
            s.append("M"+" L".join(f"{f(pt.x-ox)} {f(pt.y-oy)}" for pt in pts)+"Z"); cur=None
    return "".join(s)+"Z" if s and s[-1][-1]!="Z" else "".join(s)
for dr in p.get_drawings(extended=True):
    if dr['type']=='clip' and dr['items'] and dr['items'][0][0]=='l' and r.intersects(dr['scissor']):
        sym={'items':dr['items'],'rect':pymupdf.Rect(min(i[1].x for i in dr['items']),min(i[1].y for i in dr['items']),max(i[1].x for i in dr['items']),max(i[1].y for i in dr['items']))}
    elif dr['type']=='f' and r.intersects(dr['rect']) and dr['rect'].width<700 and dr['fill'][2]>0.5:
        glyphs.append(dr)
x0=sym['rect'].x0; y0=sym['rect'].y0; x1=max(g['rect'].x1 for g in glyphs); y1=sym['rect'].y1
W=x1-x0; H=y1-y0
sp=path(sym['items'],x0,y0)
wp="".join(path(g['items'],x0,y0) for g in glyphs)
sw=sym['rect'].width; sh=sym['rect'].height
def svg(vb,body,title): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n'
vb=f"0 0 {f(W)} {f(H)}"
open(f"{out}/logo-horizontal-reversed.svg","w").write(svg(vb,f'<path fill="#C6E829" d="{sp}"/><path fill="#F1F1EC" fill-rule="nonzero" d="{wp}"/>',"Axelsio"))
open(f"{out}/logo-horizontal-ink.svg","w").write(svg(vb,f'<path fill="#0C0D0E" d="{sp}"/><path fill="#0C0D0E" d="{wp}"/>',"Axelsio"))
# currentColor version for inline use
open(f"{out}/logo-paths.txt","w").write(f"VB={vb}\nSYM={sp}\nWORD={wp}\n")
open(f"{out}/symbol-lime.svg","w").write(svg(f"0 0 {f(sw)} {f(sh)}",f'<path fill="#C6E829" d="{sp}"/>',"Axelsio symbol"))
open(f"{out}/symbol-ink.svg","w").write(svg(f"0 0 {f(sw)} {f(sh)}",f'<path fill="#0C0D0E" d="{sp}"/>',"Axelsio symbol"))
# favicon: ink square, symbol 62%
S=100; s=S*0.62; sc=s/max(sw,sh); off=(S-s)/2
open(f"{out}/favicon.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" fill="#0C0D0E"/><g transform="translate({f(off)} {f(off)}) scale({sc:.5f})"><path fill="#C6E829" d="{sp}"/></g></svg>\n')
print(W,H,sw,sh)
