#!/usr/bin/env python3
"""Alma Ward Meeting House (05001198), 809 W. Main St., Mesa.
Evidence read/viewed: Colonial Revival meeting house, asymmetrical T plan long axis N-S, two storeys incl street-level basement, intersecting medium gable roofs, brick/stucco, quoins, circular gable ventilators, paired tall semicircular east entry openings with fanlights. Photo 1 viewed.
MATCH: nearest score38.5 but only 6m-wide fragmented strip; T block modelled offset west from strip toward complex; identity_held fragmented/merged footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05001198"; NAME="Alma Ward Meeting House"; GERS="a13cd078-1d50-4c55-8f75-c4d226e6c419"
ANG=0; EAVE=6.5; TOTAL=9.5
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-111.84938416,33.41703796)
FOOTPRINTS=[{'gersId': 'a13cd078-1d50-4c55-8f75-c4d226e6c419', 'version': 1, 'outline': [[-111.8494058, 33.4172068], [-111.8494117, 33.4167853], [-111.8493517, 33.4167847], [-111.8493458, 33.4172062], [-111.8494058, 33.4172068]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000180225aa5cf65bc09cd54c0867b54040bf15e4c25cf65bc00e7a803859b5404054933bc75bf65bc091fc773359b54040ad7f7cae5bf65bc01f58440367b54040180225aa5cf65bc09cd54c0867b54040",-111.84938416,33.41703796)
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
    s.B.c=T(-8,1)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-16,-4,-14,16,0,6.5); s.roof_gable(-16,-4,-14,16,6.5,9.5,axis='v',over=0.4)
    pw(s,-16,2,8,16,0,6.5); s.roof_gable(-16,2,8,16,6.5,9.2,axis='u',over=0.4)
    # Stage 2: openings/features
    for v in (-10,-5,0,5):
     wa(s,-4,v,'y',1.2,2.2,5.4,'arch'); wa(s,-16,v,'y',1.2,2.2,5.4,'arch')
    for u in (-12,-7):
     wa(s,u,8,'x',1.2,2.2,5.4,'arch'); wa(s,u,16,'x',1.2,2.2,5.4,'arch')
    wa(s,2,10,'y',1.6,0.6,4.2,'arch'); wa(s,2,14,'y',1.6,0.6,4.2,'arch')
    wa(s,-10,-14,'x',1.4,0.6,3.4,'door')
    # Stage 3: materials/refinement
    wa(s,-10,-14,'x',1.0,7.6,8.6,'disc'); wa(s,2,12,'y',1.0,7.4,8.4,'disc')
    for u,v in ((-16,-14),(-4,-14),(-16,16),(2,16)): s.box(u-0.28,u+0.28,v-0.28,v+0.28,0,6.5,mat='trim')
    s.band(-16,-4,-14,16,6.15,6.5,mat='trim',off=0.18)
    s.band(-16,-4,-14,16,4.9,6.15,mat='trim',off=0.14)  # stucco upper division over brick
    s.band(-16,2,8,16,4.9,6.15,mat='trim',off=0.14)
    for u in (-13,-7): wa(s,u,-14,'x',1.2,2.2,5.4,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 9.5m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
