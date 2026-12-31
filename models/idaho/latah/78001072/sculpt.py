#!/usr/bin/env python3
"""Administration Building, University of Idaho (78001072), University of Idaho campus, Moscow, Idaho.
Evidence read/viewed: NPS/Idaho SHPO nomination Section 7 text + nomination photos (cache-tranche2-19). 1909/1912/1916 massive three-story red brick Tudor-Gothic, Y-shaped plan, outset central bay rising above structure with two-story corbelled cast-stone Tudor-arched entry, octagonal towers, decorated battlement, clock in bay (photo), three steep gabled dormers with finials either side of entry bay, wing gables with dormer motif, chimneys, north wing auditorium stained glass, metal roof replacing tile. Aerial photo: E facade center tower, N/S wings, west arm.
MATCH: Point-in-footprint named Administration Building score107, 3232m2 Y outline; massing follows outline blocks, central tower dominant, west arm demoted. Candidate 41f87108-c610-4ff5-b99b-233891d5488a v2 score 107.4 dist 0.0m area 3232.2m2 (Overture 2026-12-16.0, idaho-matches.json).
Anchor = footprint ring vertex-mean [-117.01111094000001, 46.72568964], never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-6 fix (re-judge 3.20): blank west arm/rear wing given full window rhythm (west-arm north two floors + south upper + west end; rear west face of east range three floors), stone string courses, six west-arm gabled dormers; clock panel enlarged; white baseColorFactor, texture carries wall colour."""
import math, sys
from pathlib import Path
REF="78001072"; NAME="Administration Building, University of Idaho"; GERS="41f87108-c610-4ff5-b99b-233891d5488a"
ANG=0; EAVE=13.5; TOTAL=25.0
WALL=[0.54, 0.25, 0.18, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-117.01111094000001,46.72568964)
FOOTPRINTS=[{'gersId': '41f87108-c610-4ff5-b99b-233891d5488a', 'version': 2, 'outline': [[-117.0107536, 46.7259054], [-117.0107547, 46.7260074], [-117.0115512, 46.7260034], [-117.0115508, 46.7259603], [-117.0116051, 46.72596], [-117.0116043, 46.7258827], [-117.0115581, 46.7258829], [-117.0115578, 46.7258493], [-117.011069, 46.7258516], [-117.0110647, 46.7254089], [-117.0115536, 46.7254066], [-117.0115521, 46.7252538], [-117.010749, 46.7252575], [-117.01075, 46.7253604], [-117.0107713, 46.7253603], [-117.0107736, 46.7255748], [-117.0107222, 46.7255751], [-117.0107235, 46.7256937], [-117.010776, 46.7256934], [-117.0107782, 46.7259053], [-117.0107536, 46.7259054]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000150000001d14de2fb0405dc0b27ed877ea5c4740d0317b34b0405dc0b6d37bcfed5c4740b18e3e41bd405dc075e4edaded5c4740870f913fbd405dc0e0586144ec5c4740e03d5123be405dc0221add41ec5c47408d3ff61fbe405dc0b89d6cb9e95c474040602f5ebd405dc0e21c1abbe95c4740e140ed5cbd405dc089a93ea1e85c4740f73fc05ab5405dc0e8df89b4e85c4740f728b748b5405dc019dde632da5c4740ab894f4bbd405dc0baa69b1fda5c4740cfec0445bd405dc05d26d41dd55c4740bedd921cb0405dc0e0d6dd3cd55c4740a69bc420b0405dc020e80d9cd85c4740114f1b7ab0405dc08b28379bd85c474040eac083b0405dc09f6692a2df5c4740d6952aacaf405dc05ea516a5df5c47401d739eb1af405dc0e534fa87e35c47403be5d18db0405dc026f67585e35c4740a0200c97b0405dc01dbf0177ea5c47401d14de2fb0405dc0b27ed877ea5c4740",-117.01111094000001,46.72568964)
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
    s=UVSculptor(PTS,T,_th); s.B.c=s.T(19,0)
    # east range (N/S wings) + west arm, footprint-rooted; tower outset east
    s.walls(12.0,26.5,-47.0,34.5,0,13.5)
    s.roof_gable(12.0,26.5,-47.0,34.5,13.5,18.6,axis="v",over=0.4)
    s.walls(-36.0,12.0,18.0,30.0,0,11.0)
    s.roof_gable(-36.0,12.0,18.0,30.0,11.0,15.2,axis="u",over=0.35)
    # slender outset clock/battlement bay, octagonal turrets flanking
    s.walls(20.0,29.5,-7.0,7.0,0,21.5)
    s.band(20.0,29.5,-7.0,7.0,20.55,21.5,mat="trim",off=0.18)
    s.band(20.0,29.5,-7.0,7.0,13.9,14.4,mat="trim",off=0.14)
    s.box(29.15,29.62,-7.0,7.0,21.5,22.3,mat="wall")
    s.box(20.0,29.62,6.55,7.02,21.5,22.3,mat="wall")
    s.box(20.0,29.62,-7.02,-6.55,21.5,22.3,mat="wall")
    for v in range(-6,7,2): s.box(29.1,29.67,v-0.55,v+0.55,22.3,23.15,mat="wall")
    for u in range(22,29,2):
        s.box(u-0.55,u+0.55,6.5,7.07,22.3,23.15,mat="wall")
        s.box(u-0.55,u+0.55,-7.07,-6.5,22.3,23.15,mat="wall")
    for v in (-6.2,6.2):
        s.cyl(28.6,v,1.55,0,24.2,mat="wall",seg=8)
        s.cyl(28.6,v,1.82,24.2,24.55,mat="trim",seg=8)
        s.cone(28.6,v,1.7,24.55,25.0,mat="roof",seg=8)
        op(s,'E',v,30.12,0.45,17.0,19.6)
        op(s,'E',v,30.12,0.45,9.0,12.0)
    # Tudor-arched entry, stepped stone surround; clock panel above
    s.box(29.5,29.78,-2.6,2.6,0,7.6,mat="trim")
    s.box(29.78,29.98,-2.0,2.0,0,5.6,mat="accent")
    s.box(29.78,29.98,-1.3,1.3,5.6,6.9,mat="accent")
    s.box(29.78,29.98,-0.6,0.6,6.9,7.6,mat="accent")
    s.box(29.5,31.3,-2.8,2.8,0,0.35,mat="trim")
    s.box(29.5,30.6,-2.5,2.5,0.35,0.65,mat="trim")
    op(s,'E',0,29.5,3.6,8.6,13.8); op(s,'E',0,29.5,2.6,14.6,16.9)
    op(s,'N',24.5,7.0,2.0,9.0,13.2); op(s,'S',24.5,-7.0,2.0,9.0,13.2)
    s.box(29.5,29.74,-2.2,2.2,17.35,21.35,mat="trim")
    s.box(29.74,29.88,-1.9,1.9,17.65,21.05,mat="accent")
    s.box(29.88,30.0,-1.62,1.62,17.92,20.78,mat="trim")
    s.box(30.0,30.1,-0.09,0.09,19.4,20.55,mat="accent")
    s.box(30.0,30.1,0.0,0.95,19.31,19.49,mat="accent")
    # steep gabled dormers with finials, three either side of entry bay
    for v in (-28.0,-21.0,-14.0,14.0,21.0,28.0):
        dorm(s,26.3,v,'E',12.9,w=2.7,h=3.1,depth=2.6)
        s.box(26.12,26.48,v-0.13,v+0.13,17.25,18.05,mat="trim")
    # wing window rhythm, east face
    for v in (-43.5,-37.0,-30.5,-24.0,-17.5,-11.0,11.0,17.5,24.0,30.5):
        op(s,'E',v,26.5,2.4,2.0,5.4); op(s,'E',v,26.5,2.4,6.8,10.2)
        op(s,'E',v,26.5,1.8,11.0,12.8)
    for u in (16.0,20.0,24.0):
        op(s,'N',u,34.5,2.0,2.2,6.4,'gothic'); op(s,'N',u,34.5,2.0,7.2,10.6)
        op(s,'S',u,-47.0,2.0,2.2,6.4,'gothic'); op(s,'S',u,-47.0,2.0,7.2,10.6)
    for u in (-30.0,-22.0,-14.0,-6.0): op(s,'S',u,18.0,2.2,2.4,7.6,'gothic')
    op(s,'W',24.0,-36.0,2.4,2.4,7.6,'gothic')
    # stage-6: west-arm + rear (west face of east range) window rhythm,
    # stone string courses and west-arm dormers -- no blank wing walls
    for u in (-32.0,-25.0,-18.0,-11.0,-4.0,3.0):
        op(s,'N',u,30.0,2.1,2.0,5.4); op(s,'N',u,30.0,2.1,6.6,9.9)
        op(s,'S',u,18.0,1.8,8.4,10.5)
    op(s,'W',21.0,-36.0,2.0,8.4,10.5); op(s,'W',27.0,-36.0,2.0,2.4,6.2,'gothic')
    op(s,'W',27.0,-36.0,2.0,8.4,10.5)
    for v in (-41.0,-34.0,-27.0,-20.0,-13.0,-6.0,1.0,8.0,32.0):
        op(s,'W',v,12.0,2.2,2.0,5.4); op(s,'W',v,12.0,2.2,6.8,10.2)
        op(s,'W',v,12.0,1.7,11.0,12.8)
    s.band(-36.0,12.0,18.0,30.0,5.7,6.05,mat="trim",off=0.13)
    s.band(-36.0,12.0,18.0,30.0,10.55,11.05,mat="trim",off=0.15)
    for v0,v1 in ((-47.0,17.8),(30.2,34.5)):
        s.box(11.82,12.02,v0,v1,5.7,6.05,mat="trim")
        s.box(11.80,12.02,v0,v1,10.55,11.0,mat="trim")
    for u in (-24.0,-12.0,0.0):
        dorm(s,u,18.7,'S',10.5,w=2.5,h=2.7,depth=2.3)
        dorm(s,u,29.3,'N',10.5,w=2.5,h=2.7,depth=2.3)
    s.band(12.0,26.5,-47.0,34.5,12.9,13.55,mat="trim",off=0.12)
    s.chimney(-20.0,24.0,14.2,17.4,w=1.1,mat="wall")
    s.chimney(19.0,-32.0,17.6,20.5,w=1.2,mat="wall")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.5m/total 25.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,wall_color_from_stage=6,wall_color=[1,1,1,1]))
if __name__=="__main__":
    main()
