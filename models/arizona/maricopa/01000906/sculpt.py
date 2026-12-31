#!/usr/bin/env python3
"""Lehi School (01000906), 2345 No. Home, Mesa.
Evidence read/viewed: 1913/1939 brick stucco classroom building approx 148x59ft after addition, flat roofs, curvilinear parapet/bell-tower over west entry, cast-stone cornice, pedimented flat porches N/S/W, large double-hung classroom windows. Photo 1 viewed.
MATCH: named Mesa Historical Museum footprint 855m2 dist15.7m, dimensions fit documented school; identity by name/size convergence, identity_held (score24.3). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01000906"; NAME="Lehi School"; GERS="213c0b12-1151-48ce-9921-8f69b2b61f36"
ANG=0; EAVE=5.0; TOTAL=7.2
WALL=[0.88, 0.83, 0.74, 1]; ROOF=[0.78, 0.74, 0.68, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-111.81312971,33.45847546)
FOOTPRINTS=[{'gersId': '213c0b12-1151-48ce-9921-8f69b2b61f36', 'version': 1, 'outline': [[-111.8131357, 33.4586508], [-111.8132083, 33.4586509], [-111.8132083, 33.4585453], [-111.8132118, 33.4585453], [-111.8132119, 33.4585158], [-111.8132283, 33.4585159], [-111.8132284, 33.4584708], [-111.8132138, 33.4584707], [-111.8132139, 33.4584425], [-111.8132082, 33.4584425], [-111.8132087, 33.4582355], [-111.8131349, 33.4582353], [-111.813135, 33.4582224], [-111.8130879, 33.4582223], [-111.8130879, 33.458236], [-111.813013, 33.4582359], [-111.8130127, 33.4584447], [-111.813018, 33.4584447], [-111.813018, 33.4585404], [-111.8130113, 33.4585404], [-111.8130113, 33.4586497], [-111.813082, 33.4586497], [-111.813082, 33.4586641], [-111.8131357, 33.4586641], [-111.8131357, 33.4586508]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001900000072ad516a0af45bc06224c511b5ba40407d55d39a0bf45bc0f7e39b12b5ba40407d55d39a0bf45bc0049ec59cb1ba40402a6e81a90bf45bc0049ec59cb1ba4040f4cdeca90bf45bc082d94ea5b0ba4040a12bb6ee0bf45bc0179925a6b0ba40406b8b21ef0bf45bc0e215d22bafba4040fae9e4b10bf45bc04d56fb2aafba4040c44950b20bf45bc0594c6c3eaeba4040b3f5679a0bf45bc0594c6c3eaeba4040a7d4809c0bf45bc0e02efb75a7ba40401eaff6660af45bc0b6af4d74a7ba4040e90e62670af45bc0b6251708a7ba40407ed1d4a109f45bc022664007a7ba40407ed1d4a109f45bc0c8ec2c7aa7ba4040438ead6708f45bc0332d5679a7ba4040e46e6b6608f45bc024c3e050aeba4040cc43a67c08f45bc024c3e050aeba4040cc43a67c08f45bc087f2aa73b1ba4040d2318c6008f45bc087f2aa73b1ba4040d2318c6008f45bc0fde88a08b5ba4040d7bd158909f45bc0fde88a08b5ba4040d7bd158909f45bc0b5ac5681b5ba404072ad516a0af45bc0b5ac5681b5ba404072ad516a0af45bc06224c511b5ba4040",-111.81312971,33.45847546)
T,_th=uv_transform(ANG)
def pw(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized walls (~1.7m panels) on the modelled block, not footprint bbox
    for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))):
        n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
        for i in range(n):
            s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat)
def cap(s,u0,u1,v0,v1,h,mat='trim'):
    n=max(1,round((u1-u0)/1.7))
    for i in range(n): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h-0.12,h,mat)
def parapet(s,u0,u1,v0,v1,h,ph=0.45):
    pw(s,u0,u1,v0,v1,h,h+ph); cap(s,u0+0.25,u1-0.25,v0+0.25,v1-0.25,h+0.08)
    s.band(u0,u1,v0,v1,h+ph-0.12,h+ph,mat='trim',off=0.18)
def _panel(s,u,v,axis,w,h0,h1,mat,off):
    # flat panel on the wall plane, panelized <=0.9m, boosted offset (no bowtie fan)
    n=max(1,round(w/0.85))
    for i in range(n):
        a=-w/2+w*i/n; b=-w/2+w*(i+1)/n
        p,q=((u+a,v),(u+b,v)) if axis=='x' else ((u,v+a),(u,v+b))
        s.seg(p,q,h0,h1,mat,off=off)
def wa(s,u,v,axis,w,h0,h1,kind='rect'):
    # flat dark opening panel centred at (u,v) on a modelled wall
    if kind=='disc':
        _panel(s,u,v,axis,w*0.62,h0,h0+(h1-h0)*0.25,'accent',0.30)
        _panel(s,u,v,axis,w,h0+(h1-h0)*0.25,h0+(h1-h0)*0.75,'accent',0.30)
        _panel(s,u,v,axis,w*0.62,h0+(h1-h0)*0.75,h1,'accent',0.30); return
    if kind=='arch':
        spring=h1-w/2
        _panel(s,u,v,axis,w+0.22,h0-0.07,spring+0.1,'trim',0.22)
        _panel(s,u,v,axis,w,h0,spring,'accent',0.30)
        for i,(f0,f1,ww) in enumerate(((0,0.45,0.92),(0.45,0.8,0.68),(0.8,1.0,0.36))):
            _panel(s,u,v,axis,w*ww,spring+(h1-spring)*f0,spring+(h1-spring)*f1,'accent',0.30)
        _panel(s,u,v,axis,0.07,h0,spring,'trim',0.36); return
    _panel(s,u,v,axis,w+0.2,h0-0.07,h1+0.07,'trim',0.22)
    _panel(s,u,v,axis,w,h0,h1,'accent',0.30)
    if kind=='door':
        _panel(s,u,v,axis,w*0.62,h1-0.85,h1-0.18,'trim',0.36)
        if w>1.3: _panel(s,u,v,axis,0.08,h0,h1,'trim',0.36)
    else:
        _panel(s,u,v,axis,0.07,h0,h1,'trim',0.36)
        _panel(s,u,v,axis,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,'trim',0.36)
def dormer2(s,u,v,face,h_base,w=1.0,h=1.5,depth=1.3):
    # dormer with flat panel window (s.dormer's fan window bowties)
    if face in "SN":
        sgn=1 if face=="S" else -1; v1=v+sgn*depth
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,sides="EW"+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.55,axis="v",over=0.12)
        wa(s,u,v,'x',w*0.62,h_base+0.25,h_base+h-0.15)
    else:
        sgn=1 if face=="W" else -1; u1=u+sgn*depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,sides="NS"+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.55,axis="u",over=0.12)
        wa(s,u,v,'y',w*0.62,h_base+0.25,h_base+h-0.15)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(0,-2)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-8,9,-24,20,0,5.0); parapet(s,-8,9,-24,20,5.0,0.55)
    pw(s,-10.5,-7.5,-3.5,1.5,0,7.4); parapet(s,-10.5,-7.5,-3.5,1.5,7.4,0.4)  # bell tower over west entry
    # Stage 2: openings/features
    for v in range(-21,19,5):
     if v!=-1: wa(s,-8,v,'y',1.8,1.4,3.9)
     wa(s,9,v,'y',1.8,1.4,3.9)
    wa(s,-10.5,-1,'y',1.8,0.2,3.2,'door')
    wa(s,0,-24,'x',1.8,0.2,3.2,'door'); wa(s,0,20,'x',1.8,0.2,3.2,'door')
    wa(s,-10.5,-1,'y',1.3,5.3,7.2,'arch')  # bell opening
    # Stage 3: materials/refinement
    for (u0,u1,v0,v1) in ((-11,-8,-3,1),(-2,2,-26,-24),(-2,2,20,22)):
     s.box(u0,u1,v0,v1,3.5,3.75,mat='trim')
    s.column(-10.7,-2.6,0,3.5,0.15); s.column(-10.7,0.6,0,3.5,0.15)
    for uu in (-1.8,1.8):  # N/S porch posts under slab corners (no floating slabs)
        s.column(uu,-25.7,0,3.5,0.14); s.column(uu,21.7,0,3.5,0.14)
    for i in range(9):  # curvilinear parapet crest on tower west face, stepped arc
        vv=-3.5+5*i/9; hh=7.8+0.85*(1-((i-4)/4.5)**2)
        s.box(-10.75,-10.35,vv,vv+0.56,7.4,hh,mat='trim')
    s.band(-8,9,-24,20,4.65,5.0,mat='trim',off=0.18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 7.2m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
