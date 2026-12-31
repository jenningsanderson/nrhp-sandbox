#!/usr/bin/env python3
"""Mokuaikaua Church (78001015). Evidence summary in README.md.
Local frame u at -57 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "78001015"; NAME = "Mokuaikaua Church"
GERS = "ad104050-f736-45e9-9150-b497e3d58b47"
FOOTPRINTS=[
 {'gersId': 'ad104050-f736-45e9-9150-b497e3d58b47', 'version': 1, 'outline': [[-155.9937465, 19.6397974], [-155.9938737, 19.6397213], [-155.9936788, 19.6394323], [-155.9935515, 19.6395085], [-155.9937465, 19.6397974]]},
]
ANG = -57; EAVE = 7.5; TOTAL = 18.5
WALL = [0.38, 0.34, 0.3, 1]; ROOF = [0.62, 0.6, 0.56, 1]
ACCENT = [0.16, 0.13, 0.11, 1]; TEXTURE = "ashlar"  # dark openings + shingled spire (stage-5)
ANCHOR = (-155.993712625, 19.639614875)
WKB = "0103000000010000000500000076c075c5cc7f63c0da102dc3c9a3334058bb37d0cd7f63c0fb0d6ec6c4a3334050977b37cc7f63c08d81d0d5b1a3334089ec832ccb7f63c097033dd4b6a3334076c075c5cc7f63c0da102dc3c9a33340"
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

    # Massing: 48x120 ft lava-rock/coral-mortar church (nomination dims),
    # steep gable, high steeple at NW end (u min). Footprint 38.1x16.0 m
    # is the named Mokuaikaua footprint; walls inset to nomination size.
    s.walls(-18.3,18.3,-7.3,7.3,0,EAVE)
    s.roof_gable(-18.3,18.3,-7.3,7.3,EAVE,11.8,axis="u",over=0.45)
    # Steeple (stage-5): white rectangular base raised well above the
    # roof and tapered in two steps, polygonal clapboard core, and a
    # DARK shingled spire (accent, near-black/brown) instead of the
    # light-grey roof material.
    s.box(-17.5,-13.1,-2.2,2.2,6.8,11.0,"trim")
    s.box(-17.1,-13.5,-1.8,1.8,11.0,12.4,"trim")  # top above the 11.8 m ridge
    s.cyl(-15.3,0,1.7,12.4,14.6,mat="trim",seg=8)
    s.cone(-15.3,0,2.25,14.6,TOTAL,mat="accent",seg=8)
    # Segmental (shallow-arched) cement pediment over a doorway, as
    # photographed -- replaces the flat boxes of stage 3.
    def pediment(seg,t,width=2.5,h0=3.55,rise=0.55):
        outline=[(-.5,h0),(.5,h0)]
        for i in range(1,8):
            a=math.pi*i/8
            outline.append((0.5*math.cos(a),h0+rise*math.sin(a)))
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,width,outline,"trim",0.10)
    # Openings (stage-5, judge's largest discrepancy): the six tall
    # arched side windows are REMOVED. Photographed pattern instead:
    # small rectangular windows HIGH on each stone side wall, plus
    # arched side doorways with segmental pediments.
    for seg,sgn in (((( -18.3,-7.3),(18.3,-7.3)),1),(((18.3,7.3),(-18.3,7.3)),-1)):
        def tt(u,sgn=sgn): return (u+18.3)/36.6 if sgn>0 else (18.3-u)/36.6
        for u in (-15.0,-10.5,-1.0,3.5,12.5,16.0):
            s.win(seg,tt(u),0.95,4.7,6.2)  # small, high, rectangular
        for u in (-5.5,8.0):
            s.win(seg,tt(u),1.5,0.2,3.4,"arch")  # arched side doorway
            pediment(seg,tt(u))
    end=((18.3,-7.3),(18.3,7.3))
    s.win(end,0.30,1.5,0.2,3.6,"arch"); s.win(end,0.70,1.5,0.2,3.6,"arch")
    pediment(end,0.30,h0=3.75); pediment(end,0.70,h0=3.75)
    s.win(end,0.50,1.3,4.4,7.0,"arch")  # central window above
    # Rear (south/steeple) elevation: single central pedimented door
    # and a small SQUARE gable vent, as photographed.
    rear=((-18.3,7.3),(-18.3,-7.3))
    s.win(rear,0.5,1.5,0.2,3.4,"arch"); pediment(rear,0.5)
    s.win(rear,0.5,0.75,8.7,9.45)
    for t in (0.28,0.72):  # louvered arches on steeple core faces
        s.win(((-16.6,-1.55),(-14.0,-1.55)),t,0.7,12.7,14.3,"arch")
        s.win(((-14.0,1.55),(-16.6,1.55)),t,0.7,12.7,14.3,"arch")
    # Materials/refinement (stage-5): quoins as FLUSH alternating
    # cut-stone blocks at the corners (proud by only 0.07 m, long/short
    # courses alternating), not protruding full-height columns;
    # bartizans as small white pinnacles with dark caps at the corners
    # of the raised steeple base; eave cornice.
    for cu in (-18.3,18.3):
        for cv in (-7.3,7.3):
            for k in range(8):
                z=k*0.94; lu,lv=(1.1,0.55) if k%2==0 else (0.55,1.1)
                u0,u1=(cu-lu,cu+0.07) if cu>0 else (cu-0.07,cu+lu)
                v0,v1=(cv-lv,cv+0.07) if cv>0 else (cv-0.07,cv+lv)
                s.box(u0,u1,v0,v1,z,z+0.82,"trim")
    for du in (-1.95,1.95):
        for dv in (-1.95,1.95):
            s.cyl(-15.3+du,dv,0.34,11.0,12.5,mat="trim",seg=8)
            s.cone(-15.3+du,dv,0.46,12.5,13.4,mat="accent",seg=8)
    s.band(-18.3,18.3,-7.3,7.3,7.05,7.5,mat="trim",off=0.10)
    s.band(-18.3,18.3,-7.3,7.3,0,0.6,mat="trim",off=0.08)

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 7.5 m / total 18.5 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge (see README)"}))
