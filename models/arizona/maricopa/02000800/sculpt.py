#!/usr/bin/env python3
"""915 E. Pierce Street/Grand Pyramid House (02000800), 915 E. Pierce St., Phoenix.
Evidence read/viewed: Two-storey brick Grand Pyramid House, truncated pyramidal belcast hip roof, central dormers, recessed entry, offset front porch single classical column, corbelled/segmental brick arches, oversized double-hung windows, one surviving narrow chimney. Text detailed; photo 1 interior only.
MATCH: nearest 1492m2 merged north footprint score38.9; house modelled shrunk at south/street end toward point, small south strip rejected as fragment; identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000800"; NAME="915 E. Pierce Street/Grand Pyramid House"; GERS="45e94f17-0138-4967-9ef2-92896e71f15c"
ANG=0; EAVE=7.2; TOTAL=9.8
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.34, 0.3, 0.28, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-112.0611584,33.44656896)
FOOTPRINTS=[{'gersId': '45e94f17-0138-4967-9ef2-92896e71f15c', 'version': 1, 'outline': [[-112.0612866, 33.4463902], [-112.0609586, 33.4463941], [-112.0609661, 33.4468371], [-112.0612941, 33.4468332], [-112.0612866, 33.4463902]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000b7aba11eec035cc0a120675023b940403d5ae6bee6035cc04d501e7123b940408a6a5bdee6035cc0db9145f531b9404004bc163eec035cc02e628ed431b94040b7aba11eec035cc0a120675023b94040",-112.0611584,33.44656896)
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
    s.B.c=T(7.5,-11.5)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,2,13,-18,-5,0,7.2); s.pyramid(7.5,-11.5,6.0,7.0,7.2,10.4,mat='roof')
    s.box(5.3,9.7,-13.7,-9.3,9.55,9.8,mat='roof')
    # Stage 2: openings/features
    for u in (4,7.5):
     wa(s,u,-18,'x',1.2,1.0,3.6,'arch'); wa(s,u,-18,'x',1.2,4.4,6.8,'arch')
    wa(s,11,-18,'x',1.2,4.4,6.8,'arch'); wa(s,11,-18,'x',1.2,0.2,3.2,'door')  # door bay de-overlapped
    for v in (-16,-11.5,-7):  # both side elevations, both storeys (no blank side)
     wa(s,2,v,'y',1.2,1.0,3.6,'arch'); wa(s,2,v,'y',1.2,4.4,6.8,'arch')
     wa(s,13,v,'y',1.2,1.0,3.6,'arch'); wa(s,13,v,'y',1.2,4.4,6.8,'arch')
    dormer2(s,7.5,-16.8,'S',7.5,w=1.6,h=1.5,depth=1.6); dormer2(s,11.8,-11.5,'E',7.5,w=1.6,h=1.5,depth=1.6)
    # Stage 3: materials/refinement
    s.box(9.5,13,-19.8,-18,3.3,3.55,mat='trim'); s.column(12.6,-19.4,0,3.3,0.14)
    s.chimney(2.6,-11.5,7.0,9.4,0.6)
    s.band(2,13,-18,-5,6.9,7.2,mat='trim',off=0.18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.8m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
