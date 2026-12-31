#!/usr/bin/env python3
"""Hocking, Alfred, House (84000246). Two-story Queen Anne house with full attic (1904/05), irregular U plan (bottom of U south/makai), intersecting gables with projecting gabled ends, octagonal tower with turreted roof and finial centred over one-story polygonal porch, transite shingle roof (originally wood), one-story skylighted hipped rockery on Diamond Head side, leaded-glass double-hung windows, two-story segmented bay, projecting bays, diamond attic sash, ogee leaded verandah doors. Front photo (from south) + interior viewed; B/W, colours assumed.
Local frame u at 19 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "84000246"; NAME = 'Hocking, Alfred, House'
GERS = "465ddefe-5efc-4d03-8591-1a4c60adff19"
FOOTPRINTS=[
 {'gersId': '465ddefe-5efc-4d03-8591-1a4c60adff19', 'version': 1, 'outline': [[-157.8346101, 21.3101161], [-157.8345233, 21.3101437], [-157.8345455, 21.3102044], [-157.8345724, 21.3101959], [-157.8345974, 21.3102641], [-157.8346851, 21.3102362], [-157.8346568, 21.3101591], [-157.8347178, 21.3101397], [-157.8346945, 21.310076], [-157.8346057, 21.3101042], [-157.8346101, 21.3101161]]},
]
ANG = 19; EAVE = 6.4; TOTAL = 11.4
WALL = [0.88, 0.84, 0.72, 1]; ROOF = [0.36, 0.37, 0.38, 1]
ACCENT = [0.36, 0.29, 0.25, 1]; TEXTURE = "clapboard"
ANCHOR = (-157.83462086, 21.310163940000002)
WKB = "0103000000010000000b000000298d3d20b5ba63c08b76cbc4634f35400028356ab4ba63c0798fd893654f3540c4b0c398b4ba63c04713398e694f35409e842dd1b4ba63c071da9dff684f3540744a9b05b5ba63c0759fd2776d4f3540acde86bdb5ba63c00a09bda36b4f35404a6c2d82b5ba63c08a0e3796664f3540738c1a02b6ba63c0f6b0bc50654f3540d6743dd1b5ba63c045460724614f3540c4510317b5ba63c02d5a25fd624f3540298d3d20b5ba63c08b76cbc4634f3540"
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
    def diamond(seg,t,w,h0,h1):
        s.win(seg,t,w,h0,h1)
        a,b=s.T(*seg[0]),s.T(*seg[1])
        s.B.poly(a,b,t,w,[(-.5,h0),(.40,h1),(.5,h1),(-.40,h0)],"trim",0.095)
        s.B.poly(a,b,t,w,[(-.5,h1),(.40,h0),(.5,h0),(-.40,h1)],"trim",0.095)
    # Stage 5 fix: open/glazed polygonal porch, leaded/diamond sash,
    # segmented bay, shingled gable ends, skylighted rockery, finial.
    s.walls(-10.4,8.8,-6.8,0.7,0,EAVE)
    s.roof_gable(-10.4,8.8,-6.8,0.7,EAVE,9.2,axis="u",over=0.45,gable="accent")
    s.walls(-3.7,5.9,0.7,9.7,0,EAVE)
    s.roof_gable(-3.7,5.9,0.7,9.7,EAVE,9.0,axis="v",over=0.45,gable="accent")
    # octagonal tower over polygonal porch
    s.cyl(-4.0,-6.6,2.35,3.3,8.55,mat="wall",seg=8)
    s.cyl(-4.0,-6.6,2.55,8.3,8.62,mat="trim",seg=8)
    s.cone(-4.0,-6.6,2.85,8.55,11.0,mat="roof",seg=8)
    s.cyl(-4.0,-6.6,0.13,11.0,TOTAL,mat="accent",seg=8)   # finial
    s.cone(-4.0,-6.6,0.34,11.05,11.45,mat="accent",seg=8)
    # open polygonal porch: deck, columns, glazed ogee doors, porch roof
    s.cyl(-4.0,-6.9,2.95,0,0.28,mat="trim",seg=8)
    s.cyl(-4.0,-6.9,3.05,3.0,3.32,mat="roof",seg=8)
    import math as _m
    for a in (180,225,270,315,0):
        u=-4.0+2.72*_m.cos(_m.radians(a)); v=-6.9+2.72*_m.sin(_m.radians(a))
        s.column(u,v,0.28,3.0,r=0.15,mat="trim")
    for a in (225,270,315):                            # ogee leaded doors (arched)
        u=-4.0+2.30*_m.cos(_m.radians(a)); v=-6.9+2.30*_m.sin(_m.radians(a))
        s.box(u-0.5,u+0.5,v-0.14,v+0.14,0.35,2.75,"accent")
        s.box(u-0.58,u+0.58,v-0.17,v+0.17,2.6,2.85,"trim")
    for a in (200,245,290,335):                        # tower windows
        u=-4.0+2.36*_m.cos(_m.radians(a)); v=-6.6+2.36*_m.sin(_m.radians(a))
        s.box(u-0.4,u+0.4,v-0.12,v+0.12,6.7,8.2,"accent")
        s.box(u-0.48,u+0.48,v-0.14,v+0.14,8.15,8.32,"trim")
    # segmented two-story bay, front east
    s.cyl(5.6,-6.8,1.75,0,6.1,mat="wall",seg=8)
    s.cone(5.6,-6.8,2.0,6.1,7.3,mat="roof",seg=8)
    for a in (225,270,315):
        u=5.6+1.76*_m.cos(_m.radians(a)); v=-6.8+1.76*_m.sin(_m.radians(a))
        s.box(u-0.42,u+0.42,v-0.12,v+0.12,1.0,2.9,"accent")
        s.box(u-0.42,u+0.42,v-0.12,v+0.12,3.9,5.8,"accent")
    # skylighted hipped rockery, Diamond Head side
    s.walls(5.9,8.8,-6.8,-2.0,0,3.0)
    s.roof_hip(5.9,8.8,-6.8,-2.0,3.0,4.2,1.0,over=0.4)
    s.box(6.55,8.15,-5.15,-3.65,4.05,4.38,"accent")    # skylight
    s.box(6.45,8.25,-5.25,-3.55,3.95,4.08,"trim")
    front=((-10.4,-6.8),(8.8,-6.8)); rear=((5.9,9.7),(-3.7,9.7))
    sideW=((-10.4,0.7),(-10.4,-6.8)); sideE=((8.8,-6.8),(8.8,0.7))
    for t in (0.08,0.20,0.52,0.88):
        diamond(front,t,1.0,0.9,2.9); diamond(front,t,1.0,3.85,5.85)
    s.win(front,0.36,1.6,0.2,2.95,"door")
    diamond(front,0.68,0.85,3.85,5.85)
    for t in (0.25,0.55,0.85):
        diamond(rear,t,1.0,0.9,2.9); diamond(rear,t,1.0,3.85,5.85)
        diamond(sideW,t,0.95,0.9,2.9); diamond(sideE,t,0.95,3.85,5.85)
    # diamond attic sash + Palladian landing window
    diamond(((-10.4,-6.8),(-10.4,0.7)),0.5,0.7,7.3,8.4)
    s.win(rear,0.5,1.5,4.6,6.9,"arch")
    s.steps(front,0.36,w=2.6,top=0.45,n=3)
    s.band(-10.4,8.8,-6.8,0.7,0,0.65,mat="accent",off=0.08)
    s.band(-10.4,8.8,-6.8,0.7,3.25,3.52,mat="trim",off=0.1)
    s.band(-3.7,5.9,0.7,9.7,3.25,3.52,mat="trim",off=0.1)
    s.brackets(front,EAVE,n=18)
    for u in (-9.6,-7.2,0.8,3.6,7.4):
        s.box(u-0.16,u+0.16,-6.95,-6.62,0,EAVE,"trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.4 m / total 11.4 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
