#!/usr/bin/env python3
"""Coldwater Church of the Brethren, 100 Block N. High St. Greene (79000883).
Nomination Section 7 + Photos viewed (front/side, looking south): 1873 front-gable locally-quarried limestone, rubble side/rear, front stone in regular courses, approx 40x60 ft, sanctuary on high windowed basement, side walls four bays, front symmetrical three bays, broad flat stone lintels, tall upper sash, basement 2/2 sash, centre original door later fitted with sash above a ground-level door cut c.1915, semicircular 1873 date plaque over original door lintel, frame parsonage east (non-contributing, not modelled). Photo: steep gable roof, small brick chimney toward rear, stone quoins/coursing.
Match: Kept top candidate 53309c19: clean rectangle 13.7x19.7 m on NE-SW axis, area 272 m2, height 6.7 m, nearest at 12.4 m; other candidates are irregular house-like polygons south (parsonage/neighbours). Oversize vs 40x60 ft. footprint_problem: too-big.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '53309c19-9c88-4163-badb-8bff0d868a13', 'version': 2, 'outline': [[-92.8088134, 42.8921843], [-92.8089223, 42.8922791], [-92.8091072, 42.892165], [-92.8089983, 42.8920702], [-92.8088134, 42.8921843]]},
]
import math, sys
from pathlib import Path
REF="79000883"; NAME="Coldwater Church of the Brethren"; GERS="53309c19-9c88-4163-badb-8bff0d868a13"
ANG=39.9; EAVE=7.2; TOTAL=10.4
WALL=[0.72, 0.66, 0.55, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.28, 0.34, 0.38, 1]; TEXTURE="stone"
ANCHOR=(-92.8089603, 42.89217465)
WKB="0103000000010000000500000043644799c33357c098405b183372454054e00962c53357c0c1b398333672454052bd9069c83357c063d17476327245404141cea0c63357c03b5e375b2f72454043644799c33357c098405b1833724540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    def win(seg,t,w,h0,h1,kind="rect"):
        # regular rectangular quad-panel openings (no fan-triangulated polys)
        a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
        cx=a[0]+(b[0]-a[0])*t; cy=a[1]+(b[1]-a[1])*t
        dx=(b[0]-a[0])/L; dy=(b[1]-a[1])/L
        def panel(ww,hh0,hh1,mat,off,shift=0):
            s.seg((cx+dx*(shift-ww/2),cy+dy*(shift-ww/2)),(cx+dx*(shift+ww/2),cy+dy*(shift+ww/2)),hh0,hh1,mat,off)
        if kind=="disc":  # square clock panel with hands (round face simplified)
            mid=(h0+h1)/2
            panel(w+0.3,mid-w/2-0.15,mid+w/2+0.15,"trim",0.055); panel(w,mid-w/2,mid+w/2,"accent",0.075)
            panel(0.08,mid,mid+w*0.38,"trim",0.095); panel(w*0.34,mid-0.04,mid+0.04,"trim",0.095,shift=w*0.17); return
        panel(w+0.18,h0-0.06,h1+0.06,"trim",0.055); panel(w,h0,h1,"accent",0.075)
        if kind=="door":
            panel(w*0.62,h1-0.85,h1-0.18,"trim",0.09); panel(w,h1+0.05,h1+0.38,"accent",0.075)
        else:
            panel(0.07,h0,h1,"trim",0.09); panel(w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.09)

    # u=NE along 60 ft length (front gable at +u), v=NW across 40 ft
    s.walls(-9.15,9.15,-6.1,6.1,0,7.2)                       # 18.3x12.2 m (60x40 ft), raised basement+sanctuary
    s.roof_gable(-9.15,9.15,-6.1,6.1,7.2,10.4,axis="u",over=0.45)
    # ---- openings / features
    F=((9.15,-6.1),(9.15,6.1)); R=((-9.15,6.1),(-9.15,-6.1))
    NW=((9.15,6.1),(-9.15,6.1)); SE=((-9.15,-6.1),(9.15,-6.1))
    win(F,0.5,1.25,0.15,2.55,kind="door")                  # ground-level door cut c.1915
    win(F,0.5,1.25,3.1,5.9)                                # original door opening, sash-fitted
    win(F,0.18,1.05,3.4,6.5); win(F,0.82,1.05,3.4,6.5)   # front three-bay composition
    win(F,0.18,0.9,0.7,2.1); win(F,0.82,0.9,0.7,2.1)     # front basement windows
    for seg in (NW,SE):
        for t in (0.16,0.39,0.62,0.85):
            win(seg,t,1.05,3.4,6.6)                        # four tall side bays
            win(seg,t,0.9,0.7,2.1)                         # windowed basement
    win(R,0.5,1.0,3.4,6.2); win(R,0.5,0.9,0.7,2.1)
    s.chimney(-4.5,0,9.3,11.0,w=0.65,mat="wall")             # small rear chimney in photo
    s.steps(F,0.5,w=2.0,top=0.35,n=2)
    # ---- materials / refinement
    s.band(-9.15,9.15,-6.1,6.1,2.55,2.85,mat="trim",off=0.09)  # basement/sanctuary stone course
    s.band(-9.15,9.15,-6.1,6.1,6.85,7.2,mat="trim",off=0.09)   # eave course
    for h in (1.2,2.4,3.6,4.8,6.0):                          # front regular stone courses
        s.seg((9.15,-6.1),(9.15,6.1),h,h+0.10,mat="trim",off=0.04)
    s.box(9.15,9.32,-0.85,0.85,6.05,6.75,mat="trim")         # semicircular 1873 plaque (simplified panel)
    for u,v in [(9.15,6.1),(9.15,-6.1),(-9.15,6.1),(-9.15,-6.1)]:
        s.box(u-0.28,u+0.28,v-0.28,v+0.28,0,7.2,mat="trim")  # corner quoins (stylised)
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Text/Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 3, "status": "held-pending-judge", "footprint_problem": "too-big"}))
