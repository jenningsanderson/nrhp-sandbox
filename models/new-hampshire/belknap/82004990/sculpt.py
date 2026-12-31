#!/usr/bin/env python3
"""Laconia District Court (82004990), Academy Sq., Laconia.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-belknap-1).
Brick former Laconia High School/district court: high basement + 2 classroom floors + full floor under slate mansard, tall central belfry; rectangle 7 bays wide x 6 deep, 3-bay central pavilion projecting west, 1-story entry porches west/east; tall classroom windows granite lintels/sills, brick cornice/dentils, large pedimented dormers with double windows, square wooden belfry double louvers, steep pyramidal fishscale-slate roof, weathervane; west central pediment round window; tall paneled chimneys north/south sides with corbeled crowns. Photo 1 north/west viewed.
MATCH: CONFIDENT top candidate 5ddd8e33 score38.9 dist1.1m area475.8m2 class school (former high school); Belknap County Courthouse candidate rejected by name/position north.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 80deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82004990"; NAME="Laconia District Court"; GERS="5ddd8e33-8072-4d9e-92b8-ab00df8d1b0a"
ANG=80; EAVE=11.0; TOTAL=20.2
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.24, 0.26, 0.31, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"  # slate mansard, dark glass
ANCHOR=(-71.4695715, 43.52371255384616)
FOOTPRINTS=[{'gersId': '5ddd8e33-8072-4d9e-92b8-ab00df8d1b0a', 'version': 2, 'outline': [[-71.4695729, 43.5236644], [-71.4695855, 43.5236111], [-71.4693716, 43.5235844], [-71.469322, 43.5237931], [-71.4695359, 43.5238198], [-71.4695508, 43.523757], [-71.4696237, 43.5237661], [-71.4696309, 43.5237356], [-71.4696461, 43.5237375], [-71.4696501, 43.5237206], [-71.4696547, 43.523701], [-71.4696396, 43.5236991], [-71.4696457, 43.5236735], [-71.4695729, 43.5236644]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e000000a0257e7b0dde51c02c0a606f07c34540404b57b00dde51c04a2943b005c34540f5ea2d2f0ade51c00f5949d004c34540c652245f09de51c06b2ffda60bc3454011b34de00cde51c0a6fff6860cc34540e173cc1e0dde51c08a0629780ac345404c3b90500ede51c072207fc40ac345403a2cc36e0ede51c01fe0a4c409c345406a0c84ae0ede51c02b1895d409c345400a044bbf0ede51c0e99ed04609c345406a3a96d20ede51c0f6f065a208c3454004ba40930ede51c0eab8759208c34540408dd6ac0ede51c01424b6bb07c34540a0257e7b0dde51c02c0a606f07c34540",-71.4695715,43.52371255384616)
T,_th=uv_transform(ANG)

def frustum(s,u0,u1,v0,v1,h0,h1,inset,mat='roof',cap=True):
    a=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]; b=[(u0+inset,v0+inset),(u1-inset,v0+inset),(u1-inset,v1-inset),(u0+inset,v1-inset)]
    for k in range(4): s.B.roof_quad(mat,(s.T(*a[k]),h0),(s.T(*a[(k+1)%4]),h0),(s.T(*b[(k+1)%4]),h1),(s.T(*b[k]),h1))
    if cap: s.box(u0+inset,u1-inset,v0+inset,v1-inset,h1-0.08,h1,mat=mat)
def mansard(s,u0,u1,v0,v1,h0,h1,inset):
    mid=h0+(h1-h0)*0.55; i1=inset*0.42
    frustum(s,u0,u1,v0,v1,h0,mid,i1,cap=False)
    frustum(s,u0+i1,u1-i1,v0+i1,v1-i1,mid,h1,inset-i1)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11.2,12.3,-18.3,-0.8,0,11.0)
    s.walls(-5.3,5.1,-0.8,3.2,0,11.6)  # central pavilion west
    mansard(s,-11.55,12.65,-18.65,-0.45,11.0,14.7,3.1)  # stage5: steep slate mansard (full floor), not hip
    mansard(s,-5.6,5.4,-0.8,3.5,11.6,14.2,1.7)  # pavilion mansard
    s.walls(-2.4,1.7,3.2,6.2,0,3.8); s.box(-2.7,2.0,3.0,6.5,3.8,4.15,mat='trim')
    s.walls(-2.0,1.5,-21.0,-18.3,0,3.8)
    for i in range(7):
        u=-9.6+i*3.55
        for h in ((1.6,4.6),(6.0,9.2)):
            s.win(((-11.2,-0.8),(12.3,-0.8)),(u+11.2)/23.5,1.25,h[0],h[1])
            s.win(((-11.2,-18.3),(12.3,-18.3)),(u+11.2)/23.5,1.25,h[0],h[1])
    for i in range(5):
        v=-16.0+i*3.4
        for h in ((1.6,4.6),(6.0,9.2)):
            s.win(((-11.2,-18.3),(-11.2,-0.8)),(v+18.3)/17.5,1.2,h[0],h[1])
            s.win(((12.3,-18.3),(12.3,-0.8)),(v+18.3)/17.5,1.2,h[0],h[1])
    s.win(((-2.4,6.2),(1.7,6.2)),0.5,1.7,0.4,3.3,'arch')
    s.win(((-5.3,3.2),(5.1,3.2)),0.5,1.6,6.2,9.4,'arch')
    s.win(((-5.3,3.2),(5.1,3.2)),0.5,1.3,9.9,11.2,'disc')
    # stage5: large pedimented dormers on ALL mansard slopes, regular rhythm
    for u in (-8.5,-4.2,0.5,5.2,9.5):
        s.dormer(u,-0.55,'N',11.05,w=2.0,h=2.2,depth=1.7)
        s.dormer(u,-18.55,'S',11.05,w=2.0,h=2.2,depth=1.7)
    for v in (-15.5,-11.8,-8.1,-4.4):
        s.dormer(-11.45,v,'W',11.05,w=2.0,h=2.2,depth=1.7)
        s.dormer(12.55,v,'E',11.05,w=2.0,h=2.2,depth=1.7)
    s.dormer(0.0,3.4,'N',11.65,w=2.0,h=2.0,depth=1.5)
    s.band(-11.2,12.3,-18.3,-0.8,0,1.3,mat='trim',off=0.1)
    s.band(-11.2,12.3,-18.3,-0.8,10.55,11.05,mat='trim',off=0.14)
    s.chimney(-11.6,-9.5,6,14.8,w=1.5,mat='wall'); s.chimney(12.7,-9.5,6,14.8,w=1.5,mat='wall')
    # stage5: taller belfry, double-louver tiers all faces, steep fishscale spire + vane
    s.walls(-1.6,2.2,-11.2,-7.8,14.0,16.9,mat='trim')
    s.band(-1.6,2.2,-11.2,-7.8,15.35,15.55,mat='roof',off=0.1)
    s.band(-1.6,2.2,-11.2,-7.8,16.65,16.95,mat='roof',off=0.16)
    for seg in [((-1.6,-7.8),(2.2,-7.8)),((-1.6,-11.2),(2.2,-11.2)),((-1.6,-11.2),(-1.6,-7.8)),((2.2,-7.8),(2.2,-11.2))]:
        for t in (0.35,0.65):
            s.win(seg,t,0.7,14.45,15.3,'arch'); s.win(seg,t,0.7,15.65,16.5,'arch')
    s.pyramid(0.3,-9.5,2.2,2.0,16.9,19.7,mat='roof')
    for hh,rr in ((17.6,1.62),(18.3,1.12),(19.0,0.62)):  # fishscale course rings
        s.box(0.3-rr,0.3+rr,-9.5-rr*0.91,-9.5+rr*0.91,hh,hh+0.09,mat='trim')
    s.cyl(0.3,-9.5,0.06,19.6,20.2,mat='accent',seg=8)
    s.box(-0.15,0.75,-9.56,-9.44,20.05,20.18,mat='accent')  # weathervane
    s.steps(((-2.4,6.2),(1.7,6.2)),0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0/total 19.0m belfry top from 4-floor form + Photo 1 proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
