#!/usr/bin/env python3
"""Linekona School (80001279). Evidence: 1908 H.L. Kerr Linekona School: two-story concrete-block building tinted/shaped to imitate blue lava rock, Georgian/Romanesque Revival, T/U plan in footprint, symmetrical facade, single-story semicircular portico on four Tuscan columns with balustraded flat roof and semicircular steps, single-story end wings, double-hung sash (flat arches 1st story, round arches 2nd), raised foundation, bracketed metal cornice with balustrade, galvanized-iron hipped roofs. Frame classroom buildings makai excluded. Photos: front from NW + frame classrooms viewed (Photos PDF pp.1-6 of 20).
Local frame u at -21 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "80001279"; NAME = 'Linekona School'
GERS = "a707587e-3e79-4de3-9ee6-187b5a3be901"
FOOTPRINTS=[
 {'gersId': 'a707587e-3e79-4de3-9ee6-187b5a3be901', 'version': 1, 'outline': [[-157.8478264, 21.3046722], [-157.8479398, 21.3047126], [-157.8480409, 21.3044665], [-157.8477462, 21.3043614], [-157.847645, 21.3046077], [-157.8477532, 21.3046462], [-157.8478159, 21.3044934], [-157.8478892, 21.3045195], [-157.8478264, 21.3046722]]},
]
ANG = -21; EAVE = 8.6; TOTAL = 11.0
WALL = [0.21, 0.26, 0.34, 1]; ROOF = [0.48, 0.50, 0.48, 1]
ACCENT = [0.16, 0.18, 0.2, 1]; TEXTURE = "ashlar"
ANCHOR = (-157.84783207499999, 21.3045599375)
WKB = "01030000000100000009000000ef95d46421bb63c018004ffffe4d354042bfa55222bb63c0dbad1ba5014e35407465ab2623bb63c0433a3c84f14d3540dd89a3bc20bb63c02f2af3a0ea4d3540c63368e81fbb63c01a9c2dc5fa4d35408aa251cb20bb63c0c6d9194bfd4d3540ec70cf4e21bb63c00cd98a47f34d3540361488e821bb63c0897e6dfdf44d3540ef95d46421bb63c018004ffffe4d3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th)
    def sash(seg,t,w,h0,h1,rows=3):
        s.win(seg,t,w,h0,h1)
        a,b=s.T(*seg[0]),s.T(*seg[1])
        for k in range(1,rows):
            if rows==2 and k==1: continue
            h=h0+(h1-h0)*k/rows
            s.B.poly(a,b,t,w,[(-.5,h-.03),(.5,h-.03),(.5,h+.03),(-.5,h+.03)],"trim",0.095)
    # Stage 5 fix: blue lava-block walls, true 1-story wings, full
    # semicircular Tuscan portico with balustrade + semicircular steps.
    s.walls(-16.5,16.2,-17.4,-6.3,0,EAVE)             # two-story bar
    s.roof_hip(-16.5,16.2,-17.4,-6.3,EAVE,TOTAL,inset=5.0,over=0.4)
    s.walls(-16.5,-3.9,-6.3,11.8,0,4.3)               # west 1-story wing
    s.roof_hip(-16.5,-3.9,-6.3,11.8,4.3,5.9,inset=4.4,over=0.35)
    s.walls(4.2,16.2,-6.3,11.9,0,4.3)                 # east 1-story wing
    s.roof_hip(4.2,16.2,-6.3,11.9,4.3,5.9,inset=4.4,over=0.35)
    # semicircular portico centred on facade (front v=-17.4)
    for r,h in ((4.7,0.18),(4.3,0.38),(3.9,0.58)):    # semicircular steps
        s.cyl(0.0,-17.4,r,0,h,mat="trim",seg=24)
    for u,v in ((-3.1,-19.3),(-1.15,-20.7),(1.15,-20.7),(3.1,-19.3)):
        s.column(u,v,0.58,4.15,r=0.26,mat="trim")      # four Tuscan columns
        s.box(u-0.34,u+0.34,v-0.34,v+0.34,3.9,4.15,"trim")
    s.cyl(0.0,-17.4,3.95,4.15,4.5,mat="trim",seg=24)  # entablature / flat roof
    s.cyl(0.0,-17.4,3.7,4.5,4.62,mat="roof",seg=24)
    import math as _m
    for k in range(8):                                 # balustrade chords on arc
        a0=_m.radians(180+22.5*k); a1=_m.radians(180+22.5*(k+1))
        p=(3.75*_m.cos(a0),-17.4+3.75*_m.sin(a0)); q=(3.75*_m.cos(a1),-17.4+3.75*_m.sin(a1))
        s.rail((p,q),4.62,5.35,n=4)
    front=((-16.5,-17.4),(16.2,-17.4))
    s.win(front,0.50,2.2,0.58,3.9,"door")
    for t in (0.07,0.17,0.27,0.37,0.63,0.73,0.83,0.93):
        sash(front,t,1.15,1.35,3.6,rows=2)             # flat-arch 1st story
        s.win(front,t,1.15,5.2,7.7,"arch")             # round-arch 2nd story
    s.win(front,0.50,1.3,5.2,7.7,"arch")
    for seg in (((-16.5,-6.3),(-16.5,11.8)),((16.2,11.9),(16.2,-6.3)),
                ((-3.9,11.8),(-3.9,-6.3)),((4.2,-6.3),(4.2,11.9))):
        for t in (0.18,0.38,0.58,0.78): sash(seg,t,1.15,1.25,3.45,rows=2)
    for seg in (((-16.5,11.8),(-3.9,11.8)),((16.2,11.9),(4.2,11.9))):
        s.win(seg,0.5,1.6,0.35,3.2,"door")             # wing end entries
        s.brackets(seg,3.45,n=5)                       # modillion ornaments
    for seg in (((-3.9,2.0),(-3.9,8.0)),((4.2,8.0),(4.2,2.0))):
        s.win(seg,0.5,1.5,0.35,3.1,"door")             # wing side entries
    s.band(-16.5,16.2,-17.4,-6.3,0,0.75,mat="trim",off=0.09)   # raised foundation
    s.band(-16.5,-3.9,-6.3,11.8,0,0.65,mat="trim",off=0.08)
    s.band(4.2,16.2,-6.3,11.9,0,0.65,mat="trim",off=0.08)
    s.band(-16.5,16.2,-17.4,-6.3,8.1,EAVE,mat="trim",off=0.14) # bracketed cornice
    s.brackets(front,8.1,n=26)
    s.rail(((-16.0,-17.0),(16.0,-17.0)),EAVE,EAVE+0.75,n=29)   # roof balustrade
    s.rail(((-16.0,-6.7),(16.0,-6.7)),EAVE,EAVE+0.75,n=29)
    for u in (-16.2,-8.0,8.0,15.9): s.box(u-0.3,u+0.3,-17.65,-17.25,0,EAVE,"trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 8.6 m / total 11.0 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
