#!/usr/bin/env python3
"""Union Church, Clark at Sycamore St. Davis City (76000759).
Nomination Section 7 + Photos viewed (side from east, front): 1878, 36x56 ft red brick on stone foundation, symmetrical front with slightly protruding central pavilion becoming square clock-and-bell tower at roof line, clock each face, bell atop flat tower roof (outside), front 4/4 sash Romanesque, fanlights over two entrance doors flanking tower, side walls four segmental-arched windows, stone sills, simulated brick cornice/frieze, slanting brick gable parapet, corner pinnacles in photo.
Match: REASSIGNED: top candidate 09a530a7 is 8.2x9.9 m / 77 m2, far too small for 36x56 ft church, and no 11x17 m footprint sits at the index NRHP point. Footprint 1518a327 about 100 m SE is 12.8x16.9 m / 216 m2, N-S long axis, anchor -93.80612,40.63838 matching published coordinates 40.63833,-93.80611 for Clark at Sycamore; side-from-east photo puts tower/front at south end. Width oversize. footprint_problem: too-big.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '1518a327-5b05-43ea-88c5-8020e70b487d', 'version': 4, 'outline': [[-93.8061954, 40.638459], [-93.8061894, 40.6383064], [-93.8060377, 40.6383098], [-93.8060436, 40.6384623], [-93.8061954, 40.638459]]},
]
import math, sys
from pathlib import Path
REF="76000759"; NAME="Union Church"; GERS="1518a327-5b05-43ea-88c5-8020e70b487d"
ANG=0; EAVE=7.0; TOTAL=15.5
WALL=[0.48, 0.2, 0.14, 1]; ROOF=[0.4, 0.39, 0.38, 1]; ACCENT=[0.3, 0.36, 0.4, 1]; TEXTURE="brick"
ANCHOR=(-93.80611652, 40.63838438)
WKB="01030000000100000005000000e14b97b4987357c01e6b4606b951444070d86c9b987357c0eb692c06b4514440f535261f967357c0b0dbb122b45144409b49e537967357c04e1df521b9514440e14b97b4987357c01e6b4606b9514440"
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

    # u=east, v=north; front/tower at south (-v), long axis N-S
    s.walls(-5.5,5.5,-8.55,8.55,0,7.0)                       # 11.0x17.1 m (36x56 ft)
    s.roof_gable(-5.5,5.5,-8.55,8.55,7.0,9.9,axis="v",over=0.35)
    s.box(-1.65,1.65,-9.0,-7.6,0,14.6,mat="wall")            # central front pavilion / square clock tower
    s.box(-1.9,1.9,-9.25,-7.35,14.6,15.0,mat="trim")         # flat tower roof cap
    # ---- openings / features
    F=((-5.5,-8.55),(5.5,-8.55)); TF=((-1.65,-9.0),(1.65,-9.0))
    E=((5.5,-8.55),(5.5,8.55)); W=((-5.5,8.55),(-5.5,-8.55)); R=((5.5,8.55),(-5.5,8.55))
    for t in (0.16,0.84):
        win(F,t,1.15,0.15,2.85,kind="door")                # two entrance doors flanking tower
        win(F,t,1.05,3.7,6.3)                              # front Romanesque windows (rectangular read)
    for h0,h1 in [(1.0,3.2),(4.1,6.4),(8.0,10.3)]:
        win(TF,0.5,1.0,h0,h1)                              # stacked tower windows
    for seg in (E,W):
        for t in (0.18,0.41,0.64,0.87):
            win(seg,t,1.05,2.2,5.9)                        # four segmental-arched side windows
    win(R,0.5,1.05,2.6,5.9)
    win(TF,0.5,1.7,11.7,13.4,kind="disc")                  # south clock face
    win(((1.65,-9.0),(1.65,-7.6)),0.5,1.5,11.7,13.4,kind="disc")   # east clock
    win(((-1.65,-7.6),(-1.65,-9.0)),0.5,1.5,11.7,13.4,kind="disc") # west clock
    s.box(-0.45,0.45,-8.75,-7.95,15.0,15.55,mat="accent")    # bell atop flat tower roof (simplified block bell)
    s.chimney(2.8,1.5,8.6,10.2,w=0.55,mat="wall")             # small roof chimney/stove pipe base in side photo
    # ---- materials / refinement
    s.band(-5.5,5.5,-8.55,8.55,6.45,7.0,mat="wall",off=0.14) # simulated brick cornice/frieze
    s.band(-5.5,5.5,-8.55,8.55,0,0.6,mat="trim",off=0.09)    # stone foundation
    s.band(-1.65,1.65,-9.0,-7.6,10.9,11.25,mat="trim",off=0.08)
    for u in (-5.5,5.5):
        s.box(u-0.24,u+0.24,-8.8,-8.3,7.0,8.1,mat="wall")    # front corner pinnacles / slanting parapet ends
        s.box(u-0.24,u+0.24,8.3,8.8,7.0,8.1,mat="wall")
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Text/Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 3, "status": "held-pending-judge", "footprint_problem": "too-big"}))
