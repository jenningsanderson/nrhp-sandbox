#!/usr/bin/env python3
"""McNair, Jonas, House (06000768), 5919 W. Myrtle Ave., Glendale.
Evidence read/viewed: Gable-front-and-wing Folk Victorian, T plan, steep standing-seam metal roofs, recessed front porch turned posts, horizontal lap siding, 1/1 windows, paired French entry doors, rear shed addition, small chimney. Photo 1 viewed.
MATCH: nearest 0.5m score39.5, 9.6x12.3m fits narrow deep house on 45ft lot; adjacent east house score37.8 rejected by dimensions/margin; identity_held small margin. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at 0deg, v north; modelled dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06000768"; NAME="McNair, Jonas, House"; GERS="56000ef2-d26e-4cb7-967b-f1d5b9be1319"
ANG=0; EAVE=3.4; TOTAL=6.4
WALL=[0.78, 0.82, 0.84, 1]; ROOF=[0.62, 0.65, 0.67, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="clapboard"
ANCHOR=(-112.1871258,33.5419822)
FOOTPRINTS=[{'gersId': '56000ef2-d26e-4cb7-967b-f1d5b9be1319', 'version': 2, 'outline': [[-112.187167, 33.542025], [-112.187165, 33.541916], [-112.187064, 33.541918], [-112.187066, 33.542027], [-112.187167, 33.542025]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000fdf84b8bfa0b5cc0a54e401361c540402c7de882fa0b5cc0ee96e4805dc54040939048dbf80b5cc08f8eab915dc54040630cace3f80b5cc04546072461c54040fdf84b8bfa0b5cc0a54e401361c54040",-112.1871258,33.5419822)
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
    s.B.c=T(1,-1)  # modelled-block centre: opening outward offsets
    # Stage 1: footprint lock + massing
    pw(s,-3.5,1.5,-1,5,0,3.4); s.roof_gable(-3.5,1.5,-1,5,3.4,6.4,axis='v',over=0.35)
    pw(s,1.5,5.5,-4,2,0,3.4); s.roof_gable(1.5,5.5,-4,2,3.4,5.9,axis='u',over=0.35)
    pw(s,-3,3,-7,-4,0,2.9); s.roof_shed_v(-3,3,-7,-4,2.9,3.4,over=0.25)
    s.box(-3.5,1.5,5,7,0,0.25,mat='trim'); s.roof_shed_v(-3.5,1.5,5,7,2.9,3.3,over=0.2)
    # Stage 2/3 rebuilt into script (candidate was fuller than script): openings, porch posts, chimney
    wa(s,-1,5,'x',1.6,0.25,2.6,'door')  # paired French entry doors under recessed porch
    wa(s,-2.9,5,'x',0.9,1.0,2.6); wa(s,-1,5,'x',0.8,4.1,5.5)  # front window + gable attic window
    wa(s,5.5,-1,'y',1.1,1.0,2.6); wa(s,3.5,-4,'x',1.1,1.0,2.6); wa(s,5.5,1,'y',0.9,1.0,2.6)
    wa(s,-3.5,2,'y',1.1,1.0,2.6); wa(s,-3.5,-0,'y',0.9,1.0,2.6)
    wa(s,0,-7,'x',1.0,0.2,2.4,'door'); wa(s,-2,-7,'x',0.9,1.0,2.3)  # rear shed
    for uu in (-3.2,-1.0,1.2): s.column(uu,6.7,0.25,2.9,0.11)  # turned porch posts
    s.steps(((-2,7),(0,7)),0.5,w=1.8,top=0.25,n=2)
    s.chimney(0.4,0.5,5.0,7.0,0.7)
    s.band(-3.5,1.5,-1,5,3.15,3.4,mat='trim',off=0.18); s.band(1.5,5.5,-4,2,3.15,3.4,mat='trim',off=0.18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.4m from nomination form, documented dimensions and photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
