#!/usr/bin/env python3
"""Palmer, E. Payne, House (02000420), 6012 N. Central Ave., Phoenix.
Evidence read/viewed: 1925 two-storey Period Revival/Cape Cod-Colonial, rectangular plan, steep clipped-gable wood-shingle roof, shed dormers front/rear, symmetrical east facade, central Georgian pediment entry, French doors, shutters, one rear chimney. Photo 1 east facade viewed.
MATCH: small east candidates across Central rejected; 606m2 NW merged house/carriage/garage footprint dist28m, main block shrunk/offset SE toward point; identity_held merged reassignment. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000420"; NAME="Palmer, E. Payne, House"; GERS="d2977a9b-1cb9-4b45-95fb-373eb596b860"
ANG=0; EAVE=4.8; TOTAL=8.2
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.4, 0.32, 0.26, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-112.07491757,33.52488211)
FOOTPRINTS=[{'gersId': 'd2977a9b-1cb9-4b45-95fb-373eb596b860', 'version': 2, 'outline': [[-112.0748452, 33.524898], [-112.0747886, 33.5250353], [-112.074943, 33.5250796], [-112.075045, 33.5248324], [-112.0750322, 33.5248287], [-112.075059, 33.5247638], [-112.074886, 33.5247142], [-112.0748139, 33.524889], [-112.0748452, 33.524898]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000ce908543ca045cc02fde8fdb2fc3404046c71f56c9045cc06e5f515b34c340401b84b9ddcb045cc0fce5eece35c340409d2e8b89cd045cc0cbf044b52dc340406749db53cd045cc048403b962dc340404f9143c4cd045cc0f68fcf752bc34040693ba6eeca045cc0975fbcd529c3404051723dc0c9045cc0dc8310902fc34040ce908543ca045cc02fde8fdb2fc34040",-112.07491757,33.52488211)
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
    s.B.c=T(2,-5)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-3,7,-14,3,0,4.8)
    # clipped gable: side slopes to ridge u=2@8.2 (v=-10.5..-0.5), gable walls rise to clipped top edge u=-0.5..4.5@7.0, roof clips over them
    for (ua,va),(ub,vb) in (((-3.4,-14.4),(-3.4,3.4)),((7.4,3.4),(7.4,-14.4))):
        for i in range(8):
            f0,f1=i/8,(i+1)/8
            s.B.roof_quad('roof',(T(ua+(ub-ua)*f0,va+(vb-va)*f0),4.65),(T(ua+(ub-ua)*f1,va+(vb-va)*f1),4.65),(T(2,-10.5+10*f1),8.2),(T(2,-10.5+10*f0),8.2))
    for vv,vr in ((-14,-10.5),(3,-0.5)):
        prof=[(-3,4.8),(7,4.8),(4.5,7.0),(-0.5,7.0)]
        for i in range(1,3): s.B.g.triangle('wall',P(T(prof[0][0],vv),prof[0][1]),P(T(prof[i][0],vv),prof[i][1]),P(T(prof[i+1][0],vv),prof[i+1][1]))
        s.B.g.triangle('roof',P(T(-0.5,vv),7.0),P(T(4.5,vv),7.0),P(T(2,vr),8.2))
    pw(s,-3,2,3,7,0,3.2); s.roof_gable(-3,2,3,7,3.2,5.0,axis='u',over=0.3)
    pw(s,-6,-3,-14,-9,0,3.0); s.roof_gable(-6,-3,-14,-9,3.0,4.6,axis='v',over=0.3)
    # Stage 2: openings/features
    wa(s,7,-5.5,'y',1.3,0.2,2.8,'door')
    for v in (-11,-8,-3,0):
     wa(s,7,v,'y',1.3,0.5,2.8,'door'); wa(s,-3,v,'y',1.1,1.0,2.8)
    for v in (-11,-5.5,0): dormer2(s,6.0,v,'E',5.2,w=1.8,h=1.5,depth=1.8); dormer2(s,-2.0,v,'W',5.2,w=1.8,h=1.5,depth=1.8)
    # Stage 3: materials/refinement
    s.box(7,8.1,-6.9,-4.1,3.0,3.28,mat='trim')  # Georgian pediment entablature
    for i in range(4): s.box(7.15,8.0,-6.7+i*0.32,-4.3-i*0.32,3.28+i*0.24,3.52+i*0.24,mat='trim')
    for v in (-6.6,-4.4): s.column(7.85,v,0,3.0,0.16)
    s.chimney(-2,-8,6.5,8.8,0.8)
    for v in (-11.9,-7.1,-3.9,0.9): s.box(7.02,7.14,v-0.25,v+0.25,0.6,2.7,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 8.2m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
