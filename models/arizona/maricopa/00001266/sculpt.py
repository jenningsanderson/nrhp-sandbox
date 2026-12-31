#!/usr/bin/env python3
"""Angulo--Hostetter House (00001266), 150 North Wilbur, Mesa.
Evidence read/viewed: 1902 one-storey stucco Colonial Revival/Queen Anne, 35x30ft, gable-on-hip asphalt roof, shed dormer front, scalloped shingle gables/dormer, 10x30ft full-front porch on four turned posts, central door, leaded front windows. Photo 1 viewed.
MATCH: nearest 11.1m score28.9 west of Wilbur but 35m-long merged footprint; modelled block shrunk to documented size at east/street end; identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00001266"; NAME="Angulo--Hostetter House"; GERS="fcf606a5-91f6-45de-a81a-3d8334fce15e"
ANG=0; EAVE=3.2; TOTAL=5.8
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-111.8253478,33.4191714)
FOOTPRINTS=[{'gersId': 'fcf606a5-91f6-45de-a81a-3d8334fce15e', 'version': 2, 'outline': [[-111.825497, 33.419215], [-111.825499, 33.419112], [-111.825124, 33.419106], [-111.825122, 33.419209], [-111.825497, 33.419215]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000008d7c5ef1d4f45bc00f7f4dd6a8b540405df8c1f9d4f45bc03aae4676a5b5404043c9e4d4cef45bc058c7f143a5b54040724d81cccef45bc02d98f8a3a8b540408d7c5ef1d4f45bc00f7f4dd6a8b54040",-111.8253478,33.4191714)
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
    s.B.c=T(13.5,0)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,9,18,-5,5,0,3.2); s.roof_hip(9,18,-5,5,3.2,5.8,inset=2.6,over=0.4)
    pw(s,9,12,-3,3,3.2,4.4); s.roof_gable(9,12,-3,3,4.4,5.6,axis='u',over=0.25,gable='roof')  # scalloped-shingle gable
    s.box(18,21,-5,5,0,0.25,mat='trim'); s.roof_shed_u(18,21,-5,5,3.3,2.9,over=0.2)
    # Stage 2: openings/features
    wa(s,18,0,'y',1.2,0.25,2.7,'door')
    for v in (-3.2,3.2): wa(s,18,v,'y',1.2,1.0,2.7)
    for u in (11,14,16.5): wa(s,u,-5,'x',1.0,1.0,2.7); wa(s,u,5,'x',1.0,1.0,2.7)
    dormer2(s,17.2,0,'E',3.5,w=1.6,h=1.1,depth=1.5)
    # Stage 3: materials/refinement
    for v in (-4.6,-1.6,1.6,4.6): s.column(20.7,v,0.25,2.95,0.09)
    s.band(9,18,-5,5,2.95,3.2,mat='trim',off=0.18)
    for hh in (3.5,3.9,4.3): s.box(11.95,12.1,-2.7,2.7,hh,hh+0.14,mat='roof')  # shingle courses, east gable
    s.steps(((21,-1),(21,1)),0.5,w=1.8,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.8m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
