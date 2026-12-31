#!/usr/bin/env python3
"""Cornwall, Mason, House (77000465), 308 S. Hayes St., Moscow, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1889 high Victorian Italianate brick with smooth stucco veneer simulating cut stone, two-story L plan entry left of intersection, wing terminates in two-story bay, one-story shed extension rear, red tile hipped roof, gabled dormers left/rear, first-story round-arched openings linked by band molding, rusticated quoins, bracketed eaves, one-story portico replacing bracketed porch, cupola removed after 1940 (not modelled). Photo front from west.
MATCH: Chosen L-shaped 154m2 footprint matches documented L plan; rejected rectangular 157m2 footprint S and 187m2 further S as neighbouring houses despite similar distance. Candidate e17c4c0c-fdda-4e67-8512-b39110346285 v2 score 30.1 dist 9.9m area 154.4m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.9880721875, 46.7321337625], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000465"; NAME="Cornwall, Mason, House"; GERS="e17c4c0c-fdda-4e67-8512-b39110346285"
ANG=0; EAVE=6.8; TOTAL=9.9
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.58, 0.2, 0.14, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-116.9880721875,46.7321337625)
FOOTPRINTS=[{'gersId': 'e17c4c0c-fdda-4e67-8512-b39110346285', 'version': 2, 'outline': [[-116.9879873, 46.7322057], [-116.9881751, 46.732204], [-116.9881736, 46.7321241], [-116.9881054, 46.7321247], [-116.9881047, 46.7320886], [-116.9880226, 46.7320893], [-116.9880231, 46.7321167], [-116.9879857, 46.732117], [-116.9879873, 46.7322057]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000004197152f3b3f5dc0efb897eab85d47402e4ec6423e3f5dc00d0055dcb85d474051b17b3c3e3f5dc0850e153eb65d474010806e1e3d3f5dc0028c1d43b65d474087e17e1b3d3f5dc020634914b55d47405ead24c33b3f5dc032a0281ab55d4740538c3dc53b3f5dc07fad0100b65d47409a9a5f283b3f5dc03eec8502b65d47404197152f3b3f5dc0efb897eab85d4740",-116.9880721875,46.7321337625)
T,_th=uv_transform(ANG)


def op(s,face,c,fix,w,h0,h1,kind="rect"):
    # seated proud opening: trim surround + dark glazing box (no fan/X muntins)
    sgn=-1 if face in "SW" else 1
    def seg(half,d0,d1,hh0,hh1,mat):
        b0,b1=fix+sgn*d0,fix+sgn*d1
        if face in "SN": s.box(c-half,c+half,min(b0,b1),max(b0,b1),hh0,hh1,mat=mat)
        else: s.box(min(b0,b1),max(b0,b1),c-half,c+half,hh0,hh1,mat=mat)
    seg(w/2+0.09,-0.03,0.07,h0-0.07,h1+0.07,"trim")
    if kind=="arch":
        seg(w/2,-0.02,0.13,h0,h1-w*0.28,"accent")
        seg(w*0.36,-0.02,0.13,h1-w*0.28,h1-w*0.10,"accent")
        seg(w*0.20,-0.02,0.13,h1-w*0.10,h1,"accent")
    elif kind=="gothic":
        seg(w/2,-0.02,0.13,h0,h1-w*0.42,"accent")
        seg(w*0.34,-0.02,0.13,h1-w*0.42,h1-w*0.18,"accent")
        seg(w*0.16,-0.02,0.13,h1-w*0.18,h1,"accent")
        seg(0.035,-0.02,0.16,h0,h1-w*0.3,"trim")
    elif kind=="door":
        seg(w/2,-0.02,0.13,h0,h1,"accent")
        seg(w/2,-0.02,0.16,h1-0.55,h1-0.48,"trim")
    else:
        seg(w/2,-0.02,0.13,h0,h1,"accent")
        seg(w/2,-0.02,0.16,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim")
        if w>1.25: seg(0.035,-0.02,0.16,h0,h1,"trim")
def dorm(s,u,v,face,base,w=1.9,h=1.9,depth=1.8):
    if face in "SN":
        v1=v+depth if face=="S" else v-depth
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),base,base+h,sides="EW"+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),base+h,base+h+w*0.55,axis="v",over=0.14)
        op(s,face,u,v,w*0.58,base+0.3,base+h-0.2)
    else:
        u1=u+depth if face=="W" else u-depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,base,base+h,sides="NS"+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,base+h,base+h+w*0.55,axis="u",over=0.14)
        op(s,face,v,u,w*0.58,base+0.3,base+h-0.2)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=s.T(-1,1)
    s.walls(-6.0,5.0,-4.0,3.0,0,6.8)
    s.roof_hip(-6.0,5.0,-4.0,3.0,6.8,9.4,3.4,over=0.45)
    s.walls(0.5,6.2,3.0,8.0,0,6.8)
    s.roof_hip(0.5,6.2,3.0,8.0,6.8,9.2,2.6,over=0.4)
    s.walls(-4.5,1.5,3.0,5.6,0,3.1)
    s.roof_shed_v(-4.5,1.5,3.0,5.6,3.6,3.1,over=0.2)
    # two-story bay terminating the wing, proud of west front
    s.prism([(-6.0,0.6),(-7.35,1.15),(-7.35,2.85),(-6.0,3.4)],0,6.8,mat="wall",cap="trim")
    s.pyramid(-6.7,2.0,0.9,1.55,6.8,7.95,mat="roof")
    op(s,'W',2.0,-7.35,1.15,1.15,3.3,'arch'); op(s,'W',2.0,-7.35,1.05,4.35,6.15)
    s.band(-7.35,-6.0,0.85,3.15,3.45,3.8,mat="trim",off=0.1)
    # entry left of L intersection; round-arched first story, sash above
    op(s,'W',-1.2,-6.0,1.25,0.45,3.15,'arch')
    op(s,'W',-3.1,-6.0,1.15,1.15,3.3,'arch')
    for v in (-3.1,-1.2): op(s,'W',v,-6.0,1.05,4.35,6.15)
    for u in (-4.2,-0.6,3.2):
        op(s,'S',u,-4.0,1.1,1.15,3.3,'arch'); op(s,'S',u,-4.0,1.0,4.35,6.15)
    for u in (2.0,4.6):
        op(s,'N',u,8.0,1.1,1.15,3.3,'arch'); op(s,'N',u,8.0,1.0,4.35,6.15)
    for v in (4.2,6.6):
        op(s,'E',v,6.2,1.1,1.15,3.3,'arch'); op(s,'E',v,6.2,1.0,4.35,6.15)
    # larger gabled dormers left / rear / south
    dorm(s,-3.2,-3.85,'S',6.35,w=2.0,h=1.9,depth=1.8)
    dorm(s,3.4,7.85,'N',6.35,w=2.0,h=1.9,depth=1.8)
    dorm(s,-5.85,-2.9,'W',6.35,w=1.8,h=1.8,depth=1.7)
    # one-story portico: columns, entablature, hipped roof, steps
    s.box(-8.0,-6.0,-2.9,0.5,0,0.45,mat="trim")
    for v in (-2.55,0.15): s.column(-7.7,v,0.45,3.3,r=0.17)
    s.box(-8.05,-5.95,-3.0,0.6,3.3,3.65,mat="trim")
    s.roof_hip(-8.1,-5.9,-3.05,0.65,3.65,4.6,1.0,over=0.1)
    s.box(-8.55,-8.0,-2.2,-0.2,0,0.28,mat="trim")
    # band molding linking arches; rusticated quoins; bracketed eaves
    s.band(-6.0,5.0,-4.0,3.0,3.45,3.8,mat="trim",off=0.11)
    s.band(-6.0,5.0,-4.0,3.0,6.42,6.82,mat="trim",off=0.14)
    s.band(0.5,6.2,3.0,8.0,3.45,3.8,mat="trim",off=0.11)
    s.band(0.5,6.2,3.0,8.0,6.42,6.82,mat="trim",off=0.14)
    for u,v in ((-6.0,-4.0),(5.0,-4.0),(6.2,8.0),(0.5,8.0),(6.2,3.0)):
        for i in range(8):
            hh=i*0.8+(0.38 if i%2 else 0)
            s.box(u-0.25,u+0.25,v-0.25,v+0.25,hh,hh+0.52,mat="trim")
    s.brackets(((-6.08,-4.0),(-6.08,0.4)),6.72,n=6)
    s.brackets(((-6.0,-4.08),(5.0,-4.08)),6.72,n=11)
    s.brackets(((0.5,8.08),(6.2,8.08)),6.72,n=7)
    s.brackets(((6.28,3.0),(6.28,8.0)),6.72,n=6)
    s.chimney(-3.5,0.5,8.4,9.85,w=0.8,mat="roof")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
