#!/usr/bin/env python3
"""Smurthwaite House (01000479), 1317 W. Jefferson, Phoenix.
Evidence read/viewed: 1897 Shingle Style 2.5-storey, brick first storey, wood-shingle upper walls, steep gambrel roof, large+two small hipped dormers front, inset porch, Palladian attic window, rear ell. Moved/rotated to face north. Photo 1 viewed.
MATCH: nearest small east structures rejected; 178m2/6.3m west footprint fits 2.5-storey house by size/height, dist21.6m; identity_held reassignment. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01000479"; NAME="Smurthwaite House"; GERS="82209238-95c6-45ce-83e9-f4fdf3cc370d"
ANG=0; EAVE=5.2; TOTAL=9.2
WALL=[0.42, 0.3, 0.22, 1]; ROOF=[0.3, 0.24, 0.2, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="clapboard"
ANCHOR=(-112.09006915,33.44676462)
FOOTPRINTS=[{'gersId': '82209238-95c6-45ce-83e9-f4fdf3cc370d', 'version': 2, 'outline': [[-112.0901251, 33.4468082], [-112.0901238, 33.4467362], [-112.0900846, 33.4467367], [-112.0900843, 33.4467227], [-112.0900674, 33.4467229], [-112.0900673, 33.4467187], [-112.090033, 33.4467192], [-112.090033, 33.4467234], [-112.0900177, 33.4467236], [-112.0900181, 33.4467456], [-112.0900043, 33.4467458], [-112.0900067, 33.4468757], [-112.0901241, 33.4468742], [-112.0901228, 33.4468082], [-112.0901251, 33.4468082]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f0000001e43119cc4055cc0d54ad70231b94040d7659d96c4055cc03b78dca62eb94040e3b732f2c3055cc024360eab2eb940408498f0f0c3055cc0bf709d352eb94040e35b0eaac3055cc0e8ef4a372eb9404019fca2a9c3055cc07d810f142eb94040e4a3c519c3055cc0653f41182eb94040e4a3c519c3055cc0d1ad7c3b2eb94040ea6399d9c2055cc0fa2c2a3d2eb9404013e346dbc2055cc0e2d0b6f52eb94040f63f65a1c2055cc00c5064f72eb94040f03a76abc2055cc04570123933b940403685df97c4055cc08d367d2c33b94040efa76b92c4055cc0d54ad70231b940401e43119cc4055cc0d54ad70231b94040",-112.09006915,33.44676462)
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
    s.B.c=T(0,4)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-5,5,-2,10,0,5.2)
    # steep gambrel (ridge along u): steep lower slopes v=-2/10@5.2 to breaks v=-0.2/8.2@7.1, shallow upper slopes to ridge v=4@9.2; pentagon gable ends E/W
    for (va,ha),(vb,hb) in (((-2.35,5.05),(-0.2,7.1)),((-0.2,7.1),(4,9.2)),((8.2,7.1),(10.35,5.05)),((4,9.2),(8.2,7.1))):
        for i in range(6):
            a=-5.35+10.7*i/6; b=-5.35+10.7*(i+1)/6
            s.B.roof_quad('roof',(T(a,va),ha),(T(b,va),ha),(T(b,vb),hb),(T(a,vb),hb))
    for uu in (-5,5):
        prof=[(-2,5.2),(10,5.2),(8.2,7.1),(4,9.2),(-0.2,7.1)]
        for i in range(1,4): s.B.g.triangle('wall',P(T(uu,prof[0][0]),prof[0][1]),P(T(uu,prof[i][0]),prof[i][1]),P(T(uu,prof[i+1][0]),prof[i+1][1]))
    pw(s,-3,3,-5,-2,0,4.6); s.roof_gable(-3,3,-5,-2,4.6,6.2,axis='v',over=0.3)
    # Stage 2: openings/features
    for u in (-3.2,3.2): wa(s,u,10,'x',1.1,1.0,2.8)
    for u in (-3.2,0,3.2): wa(s,u,10,'x',1.0,3.4,5.0)
    wa(s,0,10,'x',1.2,0.2,2.9,'door')  # centre bay = door only, no overlapping window
    for v in (0,3,6,9):
     wa(s,5,v,'y',1.0,1.0,2.8); wa(s,5,v,'y',1.0,3.4,5.0)
     wa(s,-5,v,'y',1.0,1.0,2.8)
    wa(s,5,4,'y',1.1,7.3,8.6,'arch')  # Palladian attic arch in east gambrel gable
    dormer2(s,0,8.9,'N',5.6,w=1.7,h=1.5,depth=1.6)  # large front hipped dormer
    for u in (-3.4,3.4): dormer2(s,u,8.9,'N',5.6,w=1.1,h=1.25,depth=1.4)  # two small front dormers
    # Stage 3: materials/refinement
    s.band(-5,5,-2,10,0,2.7,mat='roof',off=0.18)
    s.box(-5,5,10,12.2,2.9,3.15,mat='roof')
    for u in (-4.6,-1.6,1.6,4.6): s.column(u,11.9,0,2.9,0.17)
    s.chimney(0,2,7.5,9.6,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 9.2m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
