# SUPERSEDED: this script rendered the old guideline-based cover and would overwrite the current one.
# The live share image is now site/tools/og/cover.html, rendered to src/static/assets/brand/og-image.png.
import pymupdf, sys, re
sys.path.insert(0,'.')
pdf, outdir = sys.argv[1], sys.argv[2]
d=pymupdf.open(pdf); p=d[0]
def f(v): return f"{v:.2f}".rstrip('0').rstrip('.')
def path(items):
    s=[]; cur=None
    for it in items:
        k=it[0]
        if k=='l':
            a,b=it[1],it[2]
            if cur is None or abs(cur.x-a.x)>.01 or abs(cur.y-a.y)>.01: s.append(f"M{f(a.x)} {f(a.y)}")
            s.append(f"L{f(b.x)} {f(b.y)}"); cur=b
        elif k=='c':
            a,c1,c2,b=it[1:5]
            if cur is None or abs(cur.x-a.x)>.01 or abs(cur.y-a.y)>.01: s.append(f"M{f(a.x)} {f(a.y)}")
            s.append(f"C{f(c1.x)} {f(c1.y)} {f(c2.x)} {f(c2.y)} {f(b.x)} {f(b.y)}"); cur=b
        elif k=='re':
            q=it[1]; s.append(f"M{f(q.x0)} {f(q.y0)}H{f(q.x1)}V{f(q.y1)}H{f(q.x0)}Z"); cur=None
    return "".join(s)
# headline glyphs: y between 300 and 680 pts on page 1 (1440x810)
paper=[];lime=[]
for dr in p.get_drawings():
    r=dr['rect']
    if dr.get('fill') and 300<r.y0 and r.y1<680 and r.width<1300 and r.height<300:
        col=dr['fill']
        (lime if col[2]<0.5 else paper).append(path(dr['items']))
print(len(paper),len(lime))
logo=open(outdir+'/logo-paths.txt').read()
vb=re.search(r'VB=(.*)',logo).group(1); sym=re.search(r'SYM=(.*)',logo).group(1); word=re.search(r'WORD=(.*)',logo).group(1)
# OG: 1200x630, page coords: headline spans x~90..1140, y~330..650. Map with scale 0.92 translate.
sc=0.92; tx=48-90*sc; ty=150-325*sc
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630">
<rect width="1200" height="630" fill="#0C0D0E"/>
<g stroke="#1A1C1D" stroke-width="1">{"".join(f'<line x1="{48+i*(1104+24)/12:.1f}" y1="0" x2="{48+i*(1104+24)/12:.1f}" y2="630"/>' for i in range(13))}</g>
<g transform="translate(48 48) scale({28/92.25:.5f})"><path fill="#C6E829" d="{sym}"/><path fill="#F1F1EC" d="{word}"/></g>
<g transform="translate({tx:.2f} {ty:.2f}) scale({sc})"><path fill="#F1F1EC" d="{"".join(paper)}"/><path fill="#C6E829" d="{"".join(lime)}"/></g>
</svg>'''
open(outdir+'/og.svg','w').write(svg)
def render(svgtext, out, w):
    doc=pymupdf.open(stream=svgtext.encode(), filetype='svg'); pdfb=pymupdf.open('pdf', doc.convert_to_pdf())
    pg=pdfb[0]; z=w/pg.rect.width
    pix=pg.get_pixmap(matrix=pymupdf.Matrix(z,z), alpha=False); pix.save(out)
render(svg, outdir+'/og-image.png', 1200)
fav=open(outdir+'/favicon.svg').read()
render(fav, outdir+'/apple-touch-icon.png', 180)
render(fav, outdir+'/icon-512.png', 512)
render(fav, outdir+'/favicon-32.png', 32)
