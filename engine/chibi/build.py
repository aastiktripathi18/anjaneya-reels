D='/home/claude/anime/chibi/'; R=lambda f:open(D+f).read()
def build(n,skip,low,dur): open(D+n+'.py','w').write(R('_pre.py').replace('/anime/aadat/','/anime/%s/'%n).replace("CH.append(cur)","CH.append(cur or [0])")+f"\nSKIP={skip}; LOWCAP={low}; DUR={dur}\n"+R('_hl_common.py')+R('_'+n+'.py')+"\n"+R('_main.py'))
build('yama',"(5,)","()","42.3"); build('yaksha',"(8,)","()","42.6")

y=R('_yaksha.py'); hero=y[y.index('def hero('):y.index('BRO = [')].replace("tache=True):","tache=True, hair_='#1E1412'):").replace("'#AE7748', '#1E1412'","'#AE7748', hair_")
j=R('janak.py'); ja=j[j.index('def bigarm('):j.index("S = dict(skin=")]+j[j.index('def palace('):j.index('def bed(')]
m=R('_maa.py')
open(D+'maa.py','w').write(R('_pre.py').replace('/anime/aadat/','/anime/maa/').replace("CH.append(cur)","CH.append(cur or [0])")+"\nSKIP=(); LOWCAP=(); DUR=146.4\n"+R('_hl_common.py').replace("if w['line'] == ln]:","if w['line'] == ln and w['r'] != '_']:")+hero+ja+m+"\n"+R('_main.py'))

def fam(n,dur):
    b=m[:m.index('# ---------- shots')]
    b=b.replace("txt(c, 'DEC', 990, 700, 26, '#FFFFFF'); txt(c, '25', 990, 785, 62, '#3A2218')","txt(c, 'OM', 990, 780, 46, '#C8702E')").replace("    if not mem: lights(c, -180, 1260, 930, t); xtree(c, 815, 1440, .95, t)\n","")
    h=hero.replace("hair_='#1E1412'):","hair_='#1E1412', sk_=('#D29A6A', '#AE7748')):").replace("sk, sh, hr = '#D29A6A', '#AE7748', hair_","(sk, sh), hr = sk_, hair_")
    assert "sk_, hair_" in h
    p=R('_pre.py').replace('/anime/aadat/','/anime/%s/'%n).replace("CH.append(cur)","CH.append(cur or [0])")
    a="c.move_to(-9, -206); c.line_to(9, -206); c.line_to(16, -128); c.line_to(0, -110); c.line_to(-14, -128); c.close_path(); fs(c, M['tie'], 4); rrect(c, -12, -222, 24, 18, 5); fs(c, M['tie'], 4)"
    assert a in p; p=p.replace(a,"spath(c, [(-26, -226), (0, -196), (26, -226)]); fs(c, M['skin'], 4); [(ell(c, 0, y_, 4, 4), c.set_source_rgba(*rgb(M['shirtS'])), c.fill()) for y_ in (-176, -150, -124)]")
    p=p.replace("rgb('#3A2A26', .26)","rgb('#3A2A26', .26 * M.get('beard', 1))")
    # NOFIX
    i=p.index('def forest('); j=p.index('\ndef ',i+5); fo=p[i:j]; import re; fo='\n'.join(l for l in fo.split('\n') if 'fallen_crown(' not in l); p=p[:i]+fo+p[j:]
    i=b.index("    for sd in (-1, 1): q_ = lambda d_: 225"); j=b.index("\n",i); b=b[:i]+"    [(rrect(c, x_, 588, 84, 400, 14), fs(c, '#C7603A', 5), [(c.move_to(x_ + d_, 604), c.line_to(x_ + d_, 974), c.set_source_rgba(*rgb('#A04A2A')), c.set_line_width(4), c.stroke()) for d_ in (28, 56)]) for x_ in (52, 314)]"+b[j:]
    if n=='papa':
        i=b.index("    rrect(c, 700, 640, 170, 210, 8)"); j=b.index("    if not mem: rrect(c, 930"); b=b[:i]+"    rrect(c, 700, 640, 170, 210, 8); fs(c, '#C9922A', 6); c.rectangle(718, 658, 134, 174); lin(c, 0, 658, 0, 832, [(0, '#F6B25A', 1), (1, '#FBE6B0', 1)]); c.fill(); ell(c, 785, 742, 30, 30); c.set_source_rgba(*rgb('#E8602E')); c.fill(); spath(c, [(718, 832), (745, 790), (775, 800), (812, 780), (852, 832)]); c.set_source_rgba(*rgb('#7A5A8A')); c.fill()\n"+b[j:]
    open(D+n+'.py','w').write(p+f"\nSKIP=(); LOWCAP=(); DUR={dur}\n"+R('_hl_common.py').replace("if w['line'] == ln]:","if w['line'] == ln and w['r'] != '_']:")+h+ja+b+R('_fam.py')+(R('_dsl.py')+'\n'+(R('_props.py')+('\n'+R('_props2.py') + ('\n' + R('_props3.py') if n in ('tota','umar','vimaan','bagula','saza','nevla','hans','kit') else '') if n not in ('dost','sheru','kumbh','narad','hanu','kunti','karna','kteas') else '') if n not in ('bhai','saree') else '') if '\nS(0' in '\n'+R('_'+n+'.py') else '')+R('_'+n+'.py')+"\n"+R('_main.py'))
fam('papa',108.0); fam('dadi',116.6)

def land(f):
    x=open(f).read()
    for a,b in (("W, H, FPS = 1080, 1920, 24","W, H, FPS = 1920, 1080, 24"),("if warm: glow(c, 540, 1010, 1000,","if warm: glow(c, W / 2, H * .6, 900,"),("d.text((1040, 40), '@anjaneya.app'","d.text((W - 40, 40), '@anjaneya.app'"),("dd.text((540, 50), ref","dd.text((W / 2, 50), ref"),("(540, size * .85)","(W / 2, size * .85)"),("else 170)","else H - 215)"),("place(out, watermark(), 1820)","place(out, watermark(), H - 84)"),("len(cur) == 3 or","len(cur) == 5 or"),("if tot < 960: break","if tot < 1560: break"),("sz = 88\n","sz = 80\n")):
        assert a in x,a; x=x.replace(a,b)
    i=x.rindex('def app_card('); j=x.index('def bigword(',i); b=x[i:j]; b=b.replace("(110, 20, 970, 280)","(530, 20, 1390, 280)").replace("(145, 60, 325, 240)","(565, 60, 745, 240)").replace("(235, 158)","(655, 158)").replace("(360, 100)","(780, 100)").replace("(362, 164)","(782, 164)").replace("(362, 222)","(782, 222)"); x=x[:i]+b+x[j:]
    a="out = place(out, pill(tx, sm((t - ta) / .25) if not o.get('still') else 1, sz, **(dict(bg=YEL, h=int(sz * 2.55)) if y_ >= 0 else {})), abs(y_))"
    assert a in x; x=x.replace(a,"out = lpill(out, pill(tx, sm((t - ta) / .25) if not o.get('still') else 1, sz, **(dict(bg=YEL, h=int(sz * 2.55)) if y_ >= 0 else {})))")
    x=x.replace("def frame(t):","def lpill(o, im):\n    if im is None: return o\n    xs = np.flatnonzero(im[..., 3].any(0)); im = im[:, xs[0]:xs[-1] + 1]; return at(o, im, 70 + im.shape[1] / 2, 120)\ndef frame(t):",1)
    open(f,'w').write(x)
def dsl(n):
    import json
    fam(n, round(json.load(open(f'/home/claude/anime/{n}/data/timing.json'))['ends'][-1]+3.0,2))
import sys
for n in sys.argv[1:]:
    dsl(n)
    if n=='karna': land(D+n+'.py')
