#!/usr/bin/env python3
"""Belmont Hall (1 mi. S of Smyrna on U.S. 13, Smyrna). Evidence: NPS Text Sec.7 + Photos viewed in cache-K1. Georgian brick three-story house facing south, clocked gambrel pediment over five-bay facade, stair tower north to captain's walk, Flemish bond, heavy dentilled cornices, flat arches with key blocks; front 46x21.5 ft; two parallel rear brick wings 18x16 ft, 14 ft apart; 1922 fire renovation added east/west dormers and east portico (Text Sec.7). Photos pp.1,3,5: center pediment/dormer, columned entrance portico, side sunroom/porch, tall end chimneys. MATCH: Top candidate chosen: exact name 'Belmont Hall', score 60.2, dist 4.8m, 283.9m2. Outline larger than 46ft front block: includes rear wings + east sunroom lobe, modelled as such; stage-5: true two-slope gambrel main roof + wide clocked gambrel pediment on south facade (judge KJ6 largest discrepancy), shutters/flat-arch lintels added, captain's walk seated on ridge. Frame u at -21 deg from east; anchor=footprint ring vertex-mean, never NRHP point. Bespoke, no generator."""
import math, sys
from pathlib import Path
REF="71000223"; NAME="Belmont Hall"; GERS="02de0638-be58-4119-999f-ce4fe8d3206f"
ANG=-21; EAVE=8.7; TOTAL=12.4
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.29, 0.29, 1]; ACCENT=[0.16, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-75.59587942499999, 39.294494650000004)
FOOTPRINTS=[
 {'gersId': '02de0638-be58-4119-999f-ce4fe8d3206f', 'version': 2, 'outline': [[-75.5959769, 39.2945239], [-75.5960052, 39.294466], [-75.5957759, 39.2943986], [-75.5957469, 39.2944578], [-75.5957798, 39.2944675], [-75.5957538, 39.2945207], [-75.5959851, 39.2945886], [-75.5960118, 39.2945341], [-75.5959769, 39.2945239]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000f9aa4b7c24e652c0f8318bf5b2a54340bd8ffef224e652c058e4d70fb1a54340ae8f3d3121e652c07d7e73daaea54340600c9bb720e652c0ac860ecbb0a543408427994121e652c0111e6d1cb1a54340efdd8bd420e652c05d3fb3dab2a54340cf59b09e24e652c020634914b5a54340ed41ad0e25e652c045871b4bb3a54340f9aa4b7c24e652c0f8318bf5b2a54340",-75.59587942499999,39.294494650000004)
T,_th=uv_transform(ANG)
def gambrel(s):
    # Two-slope gambrel, ridge along u: steep lower slope eave->break, shallow upper to ridge; gambrel-profile end panels.
    prof=[(-7.2,8.7),(-5.7,10.35),(-3.3,11.6),(-0.9,10.35),(0.6,8.7)]  # (v,h) south->north
    for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
        s.B.roof_quad('roof',(s.T(-9.4,v0),h0),(s.T(5.4,v0),h0),(s.T(5.4,v1),h1),(s.T(-9.4,v1),h1))
    for u in (-9,5):  # end panels following gambrel profile
        pts=[(u,-6.8,8.7)]+[(u,v,h) for v,h in prof[1:-1]]+[(u,0.2,8.7)]
        cen=(u,-3.3,9.3)
        for a,b in zip(pts,pts[1:]+pts[:1]):
            s.B.g.triangle('wall',P(s.T(cen[0],cen[1]),cen[2]),P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]))
    # Wide clocked gambrel pediment on south (long) facade, centre u=-2: gambrel-profile face + cross-gambrel cheeks back to ridge.
    face=[(-6.4,8.55),(-5.5,10.25),(-2,11.55),(1.5,10.25),(2.4,8.55)]
    cen=(-2,9.4)
    for a,b in zip(face,face[1:]+face[:1]):
        s.B.g.triangle('wall',P(s.T(cen[0],-6.92),cen[1]),P(s.T(a[0],-6.92),a[1]),P(s.T(b[0],-6.92),b[1]))
    for (u0,h0),(u1,h1) in zip(face,face[1:]):  # pediment roof cheeks, front edge -> ridge line v=-3.3
        s.B.roof_quad('roof',(s.T(u0,-6.95),h0),(s.T(u1,-6.95),h1),(s.T(-2+(u1+2)*0.25,-3.3),11.62),(s.T(-2+(u0+2)*0.25,-3.3),11.62))
    s.win(((-3.2,-6.92),(-0.8,-6.92)),0.5,0.75,9.55,10.75,'disc')  # clock / round pediment window
def massing(s):
    s.walls(-9,5,-6.8,0.2,0,8.7); gambrel(s)
    s.walls(-12.2,-6.5,0.2,6.4,0,5.4); s.roof_gable(-12.2,-6.5,0.2,6.4,5.4,7.8,axis='v',over=0.3)
    s.walls(0,5.5,0.2,6.4,0,5.4); s.roof_gable(0,5.5,0.2,6.4,5.4,7.8,axis='v',over=0.3)
    s.walls(-6.5,0,0.2,3.2,0,4.6); s.roof_shed_v(-6.5,0,0.2,3.2,5.2,4.6,over=0.2)
    s.walls(5,12.1,-6.8,0.2,0,3.4,mat='trim'); s.roof_shed_v(5,12.1,-6.8,0.2,3.4,4.1,over=0.25)
    s.box(-3.1,-0.9,0.2,2.4,0,10.0,mat='wall')  # north stair tower
def openings(s):
    seg=((-9,-6.8),(5,-6.8))
    for t in (0.1,0.3,0.7,0.9):
        s.win(seg,t,0.95,1.2,3.3); s.win(seg,t,0.95,4.3,6.3); s.win(seg,t,0.85,7.1,8.4)
    s.win(seg,0.5,0.95,4.3,6.3); s.win(seg,0.5,0.85,7.1,8.4); s.win(seg,0.5,1.25,0.35,3.25,'door')
    for u in (-6.2,2.2): s.dormer(u,0.1,'N',8.65,w=1.1,h=1.4,depth=1.5)
    for u in (-9,5):
        seg=((u,0.2),(u,-6.8))
        for t in (0.3,0.7): s.win(seg,t,0.9,1.2,3.3); s.win(seg,t,0.9,4.3,6.3)
    for a,b in ((-12.2,-6.5),(0,5.5)):
        seg=((a,6.4),(b,6.4)); s.win(seg,0.3,0.85,1.15,2.9); s.win(seg,0.7,0.85,3.7,5.0)
    seg=((5,-6.8),(12.1,-6.8))
    for t in (0.2,0.5,0.8): s.win(seg,t,1.5,0.7,3.0)  # sunroom glazing, Photo p.3
def refine(s):
    s.band(-9,5,-6.8,0.2,8.35,8.7,off=0.15); s.band(-9,5,-6.8,0.2,3.75,3.95,off=0.09); s.band(-9,5,-6.8,0.2,6.7,6.9,off=0.09)
    s.column(-3.1,-7.7,0.35,3.6,r=0.13); s.column(-0.9,-7.7,0.35,3.6,r=0.13)
    s.roof_gable(-3.6,-0.4,-8.0,-6.7,3.6,4.55,axis='v',over=0.15)  # entrance portico, Photo p.5
    for u in (-7.6,-4.8,0.8,3.6):  # shutters + flat-arch lintels, south facade (photos/Text)
        for h0,h1 in ((1.2,3.3),(4.3,6.3)):
            s.box(u-0.88,u-0.56,-6.94,-6.84,h0,h1,mat='accent'); s.box(u+0.56,u+0.88,-6.94,-6.84,h0,h1,mat='accent')
        s.box(u-0.65,u+0.65,-6.95,-6.83,3.32,3.52,mat='trim'); s.box(u-0.12,u+0.12,-6.97,-6.83,3.3,3.62,mat='trim')  # flat arch + key block
    s.box(-5,1,-3.9,-2.7,11.52,11.68,mat='trim')  # captain's walk deck seated on gambrel ridge
    for u in (-4.8,-2,0.8):
        s.column(u,-3.85,10.9,11.55,r=0.07); s.column(u,-2.75,10.9,11.55,r=0.07)
    s.rail(((-5,-3.9),(1,-3.9)),11.68,12.28,n=10); s.rail(((-5,-2.7),(1,-2.7)),11.68,12.28,n=10)
    s.chimney(-8.5,-3.3,9.0,12.4,w=1.0); s.chimney(4.5,-3.3,9.0,12.4,w=1.0)
    s.chimney(-9.3,5.9,6.0,8.6,w=0.85); s.chimney(2.7,5.9,6.0,8.6,w=0.85)
    s.steps(((-9,-6.8),(5,-6.8)),0.5,w=2.2,top=0.45,n=4)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.7m (3 stories), ridge 11.6, chimneys 12.4; rear wings eave 5.4/ridge 7.8, sunroom 3.4.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
