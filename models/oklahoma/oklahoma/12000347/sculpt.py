#!/usr/bin/env python3
"""Osler Building (12000347), 1200 N. Walker Ave., Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed. Mission/Spanish Colonial Revival blond tapestry-brick building about 80x100 ft, seven floors, U-shaped west elevation, engaged three-story tower right of entry, cast-stone belt courses, soldier-brick lintels, arched sixth-floor windows with medallions and flat membrane roof. MATCH: score 34.0, margin 11.5 over next coordinator candidate, dist 6.0 m, area 9121.3 m2; GERS 2888796c-20bd-4bbd-abe7-7ecb6d8cad9c v3; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=112.7 m D=94.4 m at 0.3 deg, footprint fill 0.75. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='12000347'; NAME='Osler Building'; GERS='2888796c-20bd-4bbd-abe7-7ecb6d8cad9c'
ANG=0.344; EAVE=23.5; TOTAL=25.0; W=112.652; D=94.442; CU=14.590; CV=1.895; PX=77.451; PY=34.237; BAYS=7; FLOORS=7
WALL=[0.78, 0.66, 0.48, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.52204730,35.48180313)
FOOTPRINTS=[{'gersId':'2888796c-20bd-4bbd-abe7-7ecb6d8cad9c','version':3,'outline':[[-97.5213498, 35.4813814], [-97.5213324, 35.4813705], [-97.5212591, 35.4813709], [-97.5212652, 35.4821655], [-97.5212237, 35.4821657], [-97.5212246, 35.4822817], [-97.522424, 35.4822758], [-97.5225313, 35.4821917], [-97.5225461, 35.4821721], [-97.5225459, 35.4821044], [-97.5225258, 35.4821045], [-97.5225247, 35.4815825], [-97.522549, 35.4815825], [-97.5225484, 35.4813608], [-97.5224534, 35.4813609], [-97.5224534, 35.4813792], [-97.5213498, 35.4813814]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000200000011000000ac318dcb5d6158c08bf3dce79dbd4140181692825d6158c02c616d8c9dbd414083cf204f5c6158c0805fc88f9dbd4140bfa2b6685c6158c037e15e99b7bd41409b59a6ba5b6158c061600c9bb7bd4140b9b76cbe5b6158c0ca7a2068bbbd414050a912656f6158c07c53a236bbbd4140ba281f27716158c08af32675b8bd4140c0893265716158c09645bcd0b7bd41402bca5b64716158c0fca0d398b5bd41403d940d10716158c09160aa99b5bd41408b76700b716158c0b8e9cf7ea4bd4140ae635c71716158c0b8e9cf7ea4bd4140f024d86e716158c0c7c90e3b9dbd4140c7ab62e06f6158c05c89e53b9dbd4140c7ab62e06f6158c0c17c68d59dbd4140ac318dcb5d6158c08bf3dce79dbd41400b0000003a3135536b6158c01768d201a4bd4140ecbbc73e6d6158c0ac27a902a4bd4140631dd83b6d6158c05cf1c3f7b4bd41403afaa93b606158c04ab4e4f1b4bd4140c398993e606158c035f74663a3bd4140ab532f09616158c0cab61d64a3bd4140455d1036616158c0f4bf01d2a3bd4140a342d02c646158c0887fd8d2a3bd4140af63b72a646158c034f44f70b1bd414046521c516b6158c0f332d472b1bd41403a3135536b6158c01768d201a4bd4140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
X0=CU-W/2;X1=CU+W/2;Y0=CV-D/2;Y1=CV+D/2
F=((X0,Y1),(X1,Y1));Bk=((X1,Y0),(X0,Y0));Lf=((X0,Y0),(X0,Y1));Rt=((X1,Y1),(X1,Y0))
def build():
    # Stage 5 fix (judge HELD 2.1): U-shaped west front (projecting wings,
    # recessed A-B-C centre), engaged crenellated 3-story tower right of entry,
    # set-back partial 7th floor, arched 6th-floor windows + medallions.
    # Merged whole-block GERS unchanged: identity/footprint still held.
    s=UVSculptor(PTS,T,_th)
    x0=max(X0,min(X1-24,PX-12)); x1=x0+24; y0=max(Y0,min(Y1-30,PY-15)); y1=y0+30
    cy=(y0+y1)/2; H6=20.5                                      # six floors to parapet
    s.walls(x0+6,x1,y0,y1,0,H6)                                # east/main body
    s.walls(x0,x0+6,y0,y0+9,0,H6)                              # south-west wing
    s.walls(x0,x0+6,y1-9,y1,0,H6)                              # north-west wing
    s.box(x0,x1,y0,y1,H6-.35,H6,mat='roof')
    s.walls(x0+4,x1-2,y0+3,y1-3,H6,EAVE)                       # set-back 7th floor
    s.box(x0+4,x1-2,y0+3,y1-3,EAVE-.3,EAVE,mat='roof')
    for h in (3.4,10.2,17.0): s.band(x0,x1,y0,y1,h,h+.45,mat='trim',off=.09)
    def floors(seg,n,arch_top=True):
        for j in range(6):
            h0=.9+j*3.3
            for i in range(n):
                if j==5 and arch_top: s.win(seg,(i+.5)/n,1.25,h0,H6-.7,'arch')
                else: s.win(seg,(i+.5)/n,1.1,h0,h0+1.95)
        for i in range(n): s.win(seg,(i+.5)/n,.62,H6-4.15,H6-3.5,'disc')  # medallions
    floors(((x0,y0),(x0,y0+9)),2)                              # wing fronts
    floors(((x0,y1),(x0,y1-9)),2)
    floors(((x0+6,y0+9),(x0+6,y1-9)),3)                        # recessed A-B-C centre
    floors(((x0,y0),(x1,y0)),6,False); floors(((x1,y1),(x0,y1)),6,False)
    floors(((x1,y0),(x1,y1)),5,False)                          # east/rear
    for i in range(5): s.win(((x0+4,y0+3),(x0+4,y1-3)),(i+.5)/5,1.05,H6+.55,EAVE-.5)
    # Engaged tower right of entry (south of centre), 3 stories, crenellated
    s.walls(x0+3.6,x0+6.4,cy-6.4,cy-2.6,0,10.5)
    for k in range(4):
        s.box(x0+3.6,x0+4.15,cy-6.4+k*1.05,cy-5.85+k*1.05,10.5,11.25,mat='trim')
        s.box(x0+3.6+k*.75,x0+4.15+k*.75,cy-3.15,cy-2.6,10.5,11.25,mat='trim')
    s.box(x0+3.6,x0+6.4,cy-6.4,cy-2.6,10.2,10.5,mat='trim')
    for j in range(3): s.win(((x0+3.6,cy-6.4),(x0+3.6,cy-2.6)),.5,.75,1.2+j*3.2,3.0+j*3.2,'arch')
    # Cast-stone entry surround in recessed centre
    s.win(((x0+6,y0+9),(x0+6,y1-9)),.5,1.8,.15,3.7,'arch')
    s.box(x0+5.55,x0+6.05,cy-1.55,cy-1.15,0,4.3,mat='trim')
    s.box(x0+5.55,x0+6.05,cy+1.15,cy+1.55,0,4.3,mat='trim')
    s.box(x0+5.55,x0+6.05,cy-1.55,cy+1.55,4.0,4.45,mat='trim')
    s.steps(((x0+6,y0+9),(x0+6,y1-9)),.5,w=3.6,top=.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 23.5 m/total 25.0 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
