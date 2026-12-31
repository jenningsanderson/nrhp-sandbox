#!/usr/bin/env python3
"""Adams, Abram A., House (100000908), 191 State St., Juliaetta, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1906 castellated Gothic Revival, two-story rectangular 40x30ft, rusticated concrete block, square parapet profiles/merlons, smooth concrete quoins and string courses at window heads/sills, east facade centered recessed entry with covered porch on block posts + curved porch, full-light door, seven one-over-one sash on east (first floor 4x6ft), west kitchen entrance with flat rolled-asphalt porch roof, concrete basement. Photos show grey block, red porch roofs, crenellated parapet.
MATCH: Nearest candidate 126m2 rotated rectangle matches documented 12.2x9.1m/111m2 plan; rejected 257m2 block S as neighbour. Frame along facade width, front SE. Candidate a771c6c0-90f1-46d4-a98a-89bf1ef73cb2 v4 score 13.6 dist 26.4m area 126.5m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-116.709743575, 46.57680125], never NRHP point. Frame u at 62deg (footprint long edge).
No procedural generator; explicit dimensions from evidence above.
Stage-6 fix (re-judge 3.00): oversized flat red oval porch replaced by shallow rectangular slab on block posts with semicircular deck edge, proud cream recess surround/steps so entry reads; navy accent flat roof replaced by panelized plain roof material inset/lowered behind parapet; white baseColorFactor, texture carries wall colour."""
import math, sys
from pathlib import Path
REF="100000908"; NAME="Adams, Abram A., House"; GERS="a771c6c0-90f1-46d4-a98a-89bf1ef73cb2"
ANG=62; EAVE=7.3; TOTAL=8.1
WALL=[0.58, 0.55, 0.5, 1]; ROOF=[0.55, 0.16, 0.12, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-116.709743575,46.57680125)
FOOTPRINTS=[{'gersId': 'a771c6c0-90f1-46d4-a98a-89bf1ef73cb2', 'version': 4, 'outline': [[-116.709769, 46.576871], [-116.7098418, 46.5767765], [-116.7097181, 46.5767315], [-116.7096454, 46.576826], [-116.709769, 46.576871]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000bcadf4da6c2d5dc06281afe8d64947405d154d0c6e2d5dc0f94cf6cfd3494740463877056c2d5dc059897956d249474070308ad46a2d5dc0c2bd326fd5494740bcadf4da6c2d5dc06281afe8d6494740",-116.709743575,46.57680125)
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
    s=UVSculptor(PTS,T,_th); s.B.c=s.T(0,0)
    # stepped plan: front block full width, rear inset N 30in / S 42in setbacks;
    # centre entry recessed 3ft, 8ft wide (documented), bridged above porch
    s.walls(-5.9,-1.22,-4.55,0.2,0,7.3); s.walls(1.22,5.9,-4.55,0.2,0,7.3)
    s.walls(-1.22,1.22,-3.65,0.2,0,7.3)
    s.walls(-4.83,5.14,-0.2,4.55,0,7.3)
    s.box(-1.22,1.22,-4.55,-3.65,3.6,7.3,mat="wall")
    # flat roof: plain roof material, inset/lowered behind parapet, panelized
    for _i in range(8):
        for _j in range(6):
            s.box(-4.9+_i*1.225,-4.9+(_i+1)*1.225,-3.65+_j*1.217,-3.65+(_j+1)*1.217,6.98,7.12,mat="roof")
    # parapet following stepped plan + irregular square merlons, taller corners
    s.box(-6.02,6.02,-4.67,-4.35,7.3,7.72,mat="wall")
    s.box(-6.02,-5.7,-4.67,0.2,7.3,7.72,mat="wall"); s.box(5.7,6.02,-4.67,0.2,7.3,7.72,mat="wall")
    s.box(-4.95,-4.63,-0.2,4.67,7.3,7.72,mat="wall"); s.box(5.02,5.34,-0.2,4.67,7.3,7.72,mat="wall")
    s.box(-4.95,5.34,4.35,4.67,7.3,7.72,mat="wall")
    for u,hh in ((-5.7,8.1),(-3.9,7.98),(-2.0,8.06),(0.1,7.95),(2.1,8.04),(4.0,7.97),(5.7,8.1)):
        s.box(u-0.42,u+0.42,-4.72,-4.3,7.72,hh,mat="wall")
    for u,hh in ((-4.6,8.02),(-2.4,7.96),(0.0,8.05),(2.5,7.97),(5.0,8.08)):
        s.box(u-0.42,u+0.42,4.3,4.72,7.72,hh,mat="wall")
    for v,hh in ((-3.4,8.0),(-1.2,7.95)):
        s.box(-6.07,-5.65,v-0.42,v+0.42,7.72,hh,mat="wall")
        s.box(5.65,6.07,v-0.42,v+0.42,7.72,hh,mat="wall")
    for v,hh in ((1.4,8.03),(3.6,7.98)):
        s.box(-5.0,-4.58,v-0.42,v+0.42,7.72,hh,mat="wall")
        s.box(4.97,5.39,v-0.42,v+0.42,7.72,hh,mat="wall")
    # east facade: seven sash (2 first + 3 second + 2 basement), recessed door
    op(s,'S',0,-3.65,1.25,0.42,3.05,'door')
    # proud cream surround marking the recess mouth + entry steps
    for _u in (-1.28,1.28): s.box(_u-0.14,_u+0.14,-4.72,-4.42,0.4,3.35,mat="trim")
    s.box(-1.42,1.42,-4.72,-4.42,3.18,3.42,mat="trim")
    s.box(-0.95,0.95,-6.35,-5.95,0,0.18,mat="trim")
    for u in (-3.9,3.9):
        op(s,'S',u,-4.55,1.22,1.1,2.95); op(s,'S',u,-4.55,1.1,0.12,0.92)
    for u in (-3.9,0,3.9): op(s,'S',u,-4.55,1.1,4.5,6.05)
    # north/south elevations: four sash each, on front and setback rear faces
    for face,fix in (('W',-5.9),('E',5.9)):
        op(s,face,-2.2,fix,1.1,1.1,2.95); op(s,face,-2.2,fix,1.0,4.5,6.05)
    op(s,'W',2.2,-4.83,1.1,1.1,2.95); op(s,'W',2.2,-4.83,1.0,4.5,6.05)
    op(s,'E',2.2,5.14,1.1,1.1,2.95); op(s,'E',2.2,5.14,1.0,4.5,6.05)
    op(s,'N',-1.2,4.55,1.05,0.4,2.8,'door'); op(s,'N',2.6,4.55,1.0,1.1,2.9)
    op(s,'N',2.6,4.55,1.0,4.5,6.05)
    # shallow rectangular curved-front porch (photo): thin red slab on
    # block posts, semicircular deck edge only, entry left readable
    s.box(-2.25,2.25,-5.95,-4.4,0,0.42,mat="trim")
    s.cyl(0,-5.95,1.15,0,0.42,mat="trim",seg=14)
    for u in (-1.95,1.95): s.box(u-0.27,u+0.27,-5.95,-5.42,0.42,3.3,mat="wall")
    for _i in range(4): s.box(-2.42+_i*1.21,-2.42+(_i+1)*1.21,-6.18,-4.32,3.3,3.46,mat="roof")
    s.box(-2.42,2.42,-6.22,-6.05,3.08,3.32,mat="trim")  # porch fascia
    s.box(-2.4,0.2,4.55,6.05,0,0.4,mat="trim")
    for u in (-2.1,-0.1): s.column(u,5.8,0.4,3.0,r=0.13)
    s.box(-2.6,0.4,4.45,6.25,3.0,3.22,mat="roof")
    # smooth quoins + string courses at window heads/sills
    for u,v in ((-5.9,-4.55),(5.9,-4.55),(-4.83,4.55),(5.14,4.55)):
        for i in range(7):
            hh=i*0.92+(0.44 if i%2 else 0)
            s.box(u-0.24,u+0.24,v-0.24,v+0.24,hh,hh+0.6,mat="trim")
    for h0 in (0.95,3.05,4.35,6.15):
        s.band(-5.9,5.9,-4.55,0.2,h0,h0+0.22,mat="trim",off=0.07)
        s.band(-4.83,5.14,-0.2,4.55,h0,h0+0.22,mat="trim",off=0.07)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.3m/total 8.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,wall_color_from_stage=6,wall_color=[1,1,1,1]))
if __name__=="__main__":
    main()
