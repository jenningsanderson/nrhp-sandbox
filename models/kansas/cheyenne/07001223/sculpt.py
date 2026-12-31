#!/usr/bin/env python3
"""Hickert, Henry Building (07001223), 104 W 4th, Bird City.
Evidence: 1920 two-story red-brick (red mortar) Commercial Style corner building, NW corner facing Fourth St (south) and Bird Avenue (east), two first-floor businesses forming L-shaped interior, angled SE corner bank entrance with brick pilasters, cast-stone base/capital/steps, triangular pediment, 1920 BANK inscription, blue/white transom; large storefront glass with metal awnings S/E, original 1/1 second-floor windows (four pairs south, smaller pair over corner), cast-stone sills, brick parapet with cement cap and rectangular brick pattern/coursing below parapet and above upper windows, flat asphalt roof. Photos PDF not digitized; text-only evidence, no Mapillary used.
MATCH: Named east half 0eb1057a score 53.9 dist 4.2m area 277.3m2 name-sim 0.73; west half f8381c44 score 90.0 point-in-footprint area 289.5m2. The two adjacent footprints are the two documented business halves of one corner building (shared edge, combined 25.4x25.5m, SE chamfer on east half); both embedded in FOOTPRINTS, primary GERS is the named east half. Rejecting either half would truncate the documented south/east facades. Identity confident as combined building; split-footprint flagged.
Anchor = primary footprint ring vertex-mean, never NRHP point. Frame u=east, v=north (footprint axes ~cardinal).
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF='07001223'; NAME='Hickert, Henry Building'; GERS='0eb1057a-8faa-409a-86b6-c5b99f56fb2b'
EAVE=7.6; TOTAL=8.4
WALL=[0.55, 0.25, 0.19, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.22, 0.3, 0.38, 1]; TEXTURE='brick'
ANCHOR=(-101.53305306,39.74987504)
FOOTPRINTS=[
 {'gersId': '0eb1057a-8faa-409a-86b6-c5b99f56fb2b', 'version': 1, 'outline': [[-101.5331435, 39.7499193], [-101.5331412, 39.7497684], [-101.5330078, 39.7497683], [-101.5329823, 39.7497786], [-101.5329813, 39.7499857], [-101.5330575, 39.7499859], [-101.5330578, 39.7499191], [-101.5331435, 39.7499193]]},
 {'gersId': 'f8381c44-668c-43c8-823e-e1dee594713d', 'version': 1, 'outline': [[-101.5332771, 39.7499969], [-101.5332735, 39.7497672], [-101.5331412, 39.7497684], [-101.5331435, 39.7499193], [-101.5331447, 39.7499982], [-101.5332771, 39.7499969]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000008000000cc24ea051f6259c0d2110a5bfddf43409d8944fc1e6259c081c93269f8df4340d360bfcc1c6259c0ec095c68f8df434033f6ca611c6259c0ce1ec3bef8df43404b38995d1c6259c0ddfb0a88ffdf4340cd58349d1d6259c0067bb889ffdf43402c78769e1d6259c0a8925c59fddf4340cc24ea051f6259c0d2110a5bfddf4340',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(0)

# Combined halves: u east, v north, relative to named-east-half anchor.
U0=-19.2; U1=6.2; V0=-11.9; V1=13.6; CH=2.2
PLAN=[(U0,V0),(U1-CH,V0),(U1,V0+1.1),(U1,V1),(U0,V1)]
S=((U1-CH,V0),(U0,V0)); E=((U1,V0+1.1),(U1,V1)); CORNER=((U1,V0+1.1),(U1-CH,V0))
N=((U0,V1),(U1,V1)); Wf=((U0,V1),(U0,V0))
def stage1(s):
    s.prism(PLAN,0,EAVE,mat='wall',cap='roof')
    s.prism(PLAN,EAVE,TOTAL,mat='wall')  # brick parapet
def stage2(s):
    # south storefront: large plate glass, door west of centre, stair door, two original windows east
    for t in (0.16,0.34,0.52): s.win(S,t,3.4,0.7,3.3)
    s.win(S,0.43,1.2,0.15,3.0,'door'); s.win(S,0.68,1.0,0.15,2.8,'door')
    for t in (0.82,0.93): s.win(S,t,1.3,0.9,3.2)
    for i in range(4):  # four pairs of 1/1 upper windows, south (pair centres 1.1 m apart, no overlap)
        t=0.14+i*0.24; s.win(S,t-0.024,0.75,4.6,6.9); s.win(S,t+0.024,0.75,4.6,6.9)
    # east storefront windows + side entrance north
    for t in (0.16,0.36,0.55): s.win(E,t,2.6,0.7,3.3)
    s.win(E,0.72,1.1,0.15,2.9,'door')
    for i in range(4):  # east upper pairs, same separated rhythm
        t=0.15+i*0.23; s.win(E,t-0.023,0.75,4.6,6.9); s.win(E,t+0.023,0.75,4.6,6.9)
    s.win(CORNER,0.5,1.25,0.15,3.1,'door')
    s.win(CORNER,0.32,0.65,4.8,6.7); s.win(CORNER,0.68,0.65,4.8,6.7)  # smaller pair over corner
    for seg in (N,Wf):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.1,4.6,6.9)
def stage3(s):
    # Rectangular BRICK pattern below parapet: red-brick relief panels (wall mat,
    # never the blue accent), separated by thin cast-stone lines.
    s.band(U0,U1,V0,V1,7.02,7.42,mat='wall',off=0.09)
    s.band(U0,U1,V0,V1,6.95,7.02,mat='trim',off=0.07)
    for i in range(12):  # south+east pattern rectangles as shallow brick relief
        u=U0+1.2+i*2.05; s.box(u,u+1.35,V0-0.06,V0,7.08,7.36,mat='wall')
        v=V0+1.2+i*2.05
        if v<V1-1.4: s.box(U1,U1+0.06,v,v+1.35,7.08,7.36,mat='wall')
    s.band(U0,U1,V0,V1,TOTAL-0.18,TOTAL,mat='trim',off=0.09)  # cement parapet cap
    for t in (0.16,0.34,0.52,0.82):
        u=U1-CH-(U1-CH-U0)*t; s.box(u-1.9,u+1.9,V0-0.85,V0,3.35,3.5,mat='roof')  # south metal awnings
    for t in (0.16,0.36,0.55):
        v=V0+1.1+(V1-V0-1.1)*t; s.box(U1,U1+0.85,v-1.5,v+1.5,3.35,3.5,mat='roof')  # east metal awnings
    # angled corner entrance: pilasters, pediment, inscription band, steps
    s.column(U1-0.15,V0+0.55,0.3,3.9,0.22,mat='wall'); s.column(U1-2.05,V0-0.15,0.3,3.9,0.22,mat='wall')
    s.box(U1-2.5,U1+0.25,V0-0.45,V0+0.85,3.9,4.15,mat='trim')  # triangular pediment, stepped
    s.box(U1-2.0,U1-0.25,V0-0.35,V0+0.7,4.15,4.4,mat='trim')
    s.box(U1-1.55,U1-0.7,V0-0.25,V0+0.55,4.4,4.65,mat='trim')
    s.box(U1-2.2,U1-0.05,V0-0.5,V0+0.6,3.35,3.85,mat='accent')  # 1920 BANK band, lettering not modelled
    s.steps(CORNER,0.5,w=1.9,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); stage1(s); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination dimensions/form and photo proportion; see README.",photo_credit="NRHP nomination Text/Photos PDFs (cache-ks1-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
