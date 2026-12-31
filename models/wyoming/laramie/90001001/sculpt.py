#!/usr/bin/env python3
"""Charles L. Beatty House (Kendrick Building), 2320 Capitol Ave.,
Cheyenne (90001001), 2 contributing (house + garage).
Evidence: NPS nomination Section 7 + Photos in shared Wyoming NPS cache
(fetched 2026-12-31; NE front, SE side/porte-cochere, SW rear, NW side,
garage). Modified American Foursquare (c.1916): two-story red brick,
low-pitched hipped roof with exaggerated boxed eaves/modillions, single
hipped dormer centred on NE facade with band of three windows, stone
belt course below second-story windows, asymmetrical double-hung sash
(mostly 12/1 above, 10/1 below), enclosed NE front porch with band of
eight tall 15-light windows, squared columns, hipped porch roof
wrapping SE to a porte-cochere on buttressed brick half-walls, canted
SE bay window with hipped hood, small enclosed SW porch with deck,
two chimneys. Garage SW of house, same style: red brick, hipped roof,
wide eaves, north door with flanking windows, east garage-door opening.
Match: two footprints modelled together -- house 274f1a88 v2 named
'Charles L. Beatty House' (213.0 m2, approx 14.8x17.5 m envelope incl.
porch/porte-cochere, name-sim 0.68, dist 25.4 m, height 7.65 m) and
garage d4dfc894 v2 (93.1 m2, approx 14.1x7.0 m, SW of house as
documented, dist 20.7 m). footprintProblem one-of-several.
Anchor is the mean of all ring vertices of both footprints, never NRHP
point. ANG=26: u NE (toward Capitol Ave. front), v NW; NE porch front
at high u, SE side at low v, garage at low u/v.
No generator, no photo textures, no Mapillary. Stage 5 fix (judge
stage-3 HELD 3.4): hipped dormer with three nine-light windows,
porte-cochere hipped roof on buttressed half-walls, genuinely canted
SE bay with hipped hood, modillion blocks. Pending re-judge."""
FOOTPRINTS=[{'gersId': '274f1a88-1dd6-44f9-8d8c-a3d1627a21da', 'version': 2, 'outline': [[-104.8202047, 41.1395708], [-104.8201348, 41.1394588], [-104.8200215, 41.1394968], [-104.8200021, 41.1394701], [-104.8199569, 41.1394868], [-104.8200322, 41.1396034], [-104.8200569, 41.1395947], [-104.8200729, 41.1396194], [-104.8202047, 41.1395708]]}, {'gersId': 'd4dfc894-6bac-40ca-8d20-049e3b564f66', 'version': 2, 'outline': [[-104.8201895, 41.1394466], [-104.8203389, 41.1393956], [-104.8203035, 41.139341], [-104.8201509, 41.1393944], [-104.8201895, 41.1394466]]}]
REF="90001001"; NAME='Beatty, Charles L., House'
GERS="274f1a88-1dd6-44f9-8d8c-a3d1627a21da"
WALL=[0.52, 0.3, 0.23, 1]; ROOF=[0.18, 0.17, 0.17, 1]; ACCENT=[0.25, 0.3, 0.34, 1]
TEXTURE="brick"
ANCHOR=(-104.8201221, 41.1394899)
WKB="01030000000100000009000000a2a1da3b7e345ac000bdba74dd914440f013ac167d345ac0d89134c9d99144401421753b7b345ac0c6f2f807db914440af8916ea7a345ac08a22ff27da9144404a68812c7a345ac0a21c16b4da914440af2a56687b345ac088b43286de914440fc96efcf7b345ac0f498373dde9144407f750b137c345ac08e716a0cdf914440a2a1da3b7e345ac000bdba74dd914440"
ANG=26
NOTE='House plus contributing garage; house eave 7.0 m (Overture height 7.65 m), ridge 9.8 m, chimneys 10.6 m, garage ridge 5.4 m, estimated from photos; pending re-judge (see README).'

import sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Frame offset: build coords were laid out from the closing-vertex-inclusive
# mean; shift so geometry roots on the ring-vertex-mean ANCHOR above.
_T=T; T=lambda u,v,_T=_T: _T(u+-0.67,v+0.66)
def sculptor(cx,cy):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(cx,cy); return s
def win(s,u,v,w,h0,h1,kind="rect",mat="accent",face="S"):
    if face in "SN": seg=((u-w/2,v),(u+w/2,v))
    else: seg=((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)


EAVE=7.0; TOTAL=10.6
MAIN=(-1.8,10.7,-3.7,10.4); PORCH=(10.7,13.0,-3.7,7.3)
PORTE=(8.8,13.2,-7.2,-3.7); GARAGE=(-20.2,-6.1,-9.1,-2.1)
def build(stage=5):
    s=sculptor(4.45,3.35)
    # Stage 1 massing: foursquare main block + hipped roof, enclosed
    # porch, porte-cochere roof, SE bay, SW porch, garage + hipped roof.
    s.prism([(MAIN[0],MAIN[2]),(MAIN[1],MAIN[2]),(MAIN[1],MAIN[3]),(MAIN[0],MAIN[3])],0,EAVE,mat="wall")
    s.roof_hip(MAIN[0],MAIN[1],MAIN[2],MAIN[3],EAVE,9.8,4.6,over=0.85)
    s.prism([(PORCH[0],PORCH[2]),(PORCH[1],PORCH[2]),(PORCH[1],PORCH[3]),(PORCH[0],PORCH[3])],0,3.6,mat="wall")
    s.roof_hip(PORCH[0],PORCH[1],PORCH[2],PORCH[3],3.6,4.7,1.1,over=0.55)
    # Porte-cochere: hipped roof continuous with the porch roof (stage 5,
    # was a flat slab reading as a carport).
    s.roof_hip(PORTE[0],PORTE[1],PORTE[2],PORTE[3],3.55,4.7,1.35,over=0.55)
    s.box(PORTE[0],PORTE[1],PORTE[2],PORTE[3],3.38,3.58,"trim")  # boxed eave
    # SE bay genuinely canted (stage 5): angled cheeks, narrow front.
    s.prism([(3.15,-3.7),(6.35,-3.7),(5.75,-4.85),(3.75,-4.85)],0,3.3,mat="wall")
    s.roof_hip(3.15,6.35,-4.85,-3.7,3.3,4.05,0.55,over=0.38)  # hipped hood
    s.prism([(-3.2,-1.0),(-1.8,-1.0),(-1.8,2.5),(-3.2,2.5)],0,3.4,mat="wall",cap="roof")
    s.chimney(4.5,3.4,8.6,10.6,w=0.85,mat="wall")
    s.chimney(0.2,7.2,7.6,10.2,w=0.8,mat="wall")
    s.B.c=s.T(-13.15,-5.6)
    s.prism([(GARAGE[0],GARAGE[2]),(GARAGE[1],GARAGE[2]),(GARAGE[1],GARAGE[3]),(GARAGE[0],GARAGE[3])],0,3.5,mat="wall")
    s.roof_hip(GARAGE[0],GARAGE[1],GARAGE[2],GARAGE[3],3.5,5.4,3.2,over=0.7)
    s.chimney(-9.0,-8.2,4.2,6.1,w=0.7,mat="wall")
    if stage<2: return s
    # Stage 2 openings. Porch: eight tall front windows, north-end
    # windows, front door at north end, south door to porte-cochere.
    s.B.c=s.T(4.45,3.35)
    for i in range(8):
        win(s,13.0,-2.7+i*0.95,0.78,0.85,3.25,face="E")
    for u in (11.3,12.25):
        win(s,u,7.3,0.78,0.85,3.25,face="N")
    win(s,13.0,5.95,1.15,0.55,3.25,"door",face="E")
    win(s,11.85,-3.7,1.0,0.55,3.1,"door",face="S")
    s.steps(((13.1,5.2),(13.1,6.7)),0.5,w=1.9,top=0.55,n=4)
    # Main house upper windows behind/above porch and on all sides.
    for v in (-1.5,1.5,4.5,8.6):
        win(s,10.7,v,1.05,4.95,6.55,face="E")
    # SE side: canted bay, doors, upper/stair/basement windows.
    win(s,4.75,-4.85,1.25,1.0,3.05,face="S")  # bay front (8/1)
    s.win(((3.75,-4.85),(3.15,-3.7)),0.5,0.85,1.0,3.05)   # canted cheek (12/1)
    s.win(((6.35,-3.7),(5.75,-4.85)),0.5,0.85,1.0,3.05)   # canted cheek (12/1)
    win(s,8.6,-3.7,1.0,0.55,3.0,"door",face="S")
    win(s,0.4,-3.7,1.0,0.1,2.7,"door",face="S")
    for u in (2.4,6.2):
        win(s,u,-3.7,1.05,4.95,6.55,face="S")
    win(s,0.4,-3.7,0.95,3.3,4.9,face="S")
    win(s,-0.9,-3.7,0.9,1.35,2.85,face="S")
    for u in (1.8,4.75,7.6):
        win(s,u,-3.7,0.95,0.3,0.85,face="S")
    # NW side: triple ground windows, upper + stair windows, basement.
    for u in (1.8,4.0,6.2):
        win(s,u,10.4,1.05,1.25,3.15,face="N")
    win(s,4.0,10.4,1.05,4.95,6.55,face="N")
    win(s,7.6,10.4,0.95,3.6,5.2,face="N")
    for u in (6.4,7.8):
        win(s,u,10.4,0.9,0.3,0.85,face="N")
    # SW rear: porch windows/door, sideboard projection, upper triple.
    for v in (0.1,1.4):
        win(s,-3.2,v,0.85,1.25,2.9,face="W")
    win(s,-2.5,-1.0,1.0,0.35,2.85,"door",face="S")
    s.box(-2.15,-1.8,4.0,7.4,0,3.15,"wall")
    s.roof_hip(-2.15,-1.8,4.0,7.4,3.15,3.65,0.2,over=0.35)
    win(s,-2.15,5.7,1.3,1.7,2.95,face="W")
    for v in (3.2,5.7,8.2):
        win(s,-1.8,v,1.0,4.95,6.55,face="W")
    win(s,-1.8,1.6,0.85,5.25,6.45,face="W")
    win(s,-1.8,8.8,0.95,1.35,2.85,face="W")
    # Garage: north door + 4 windows, south 3, west 1, east vehicle door.
    s.B.c=s.T(-13.15,-5.6)
    win(s,-13.15,-2.1,1.05,0.1,2.55,"door",face="N")
    for u in (-18.2,-16.2):
        win(s,u,-2.1,0.95,0.85,2.85,face="N")
    for u in (-10.2,-8.2):
        win(s,u,-2.1,0.95,1.35,2.85,face="N")
    for u in (-17.5,-13.5,-9.5):
        win(s,u,-9.1,0.95,1.1,2.85,face="S")
    win(s,-20.2,-6.2,0.95,0.85,2.85,face="W")
    s.box(-6.25,-5.95,-7.7,-3.5,0.05,2.85,"trim")
    s.box(-6.3,-6.0,-5.68,-5.52,0.05,2.85,"accent")
    if stage<3: return s
    # Stage 3 materials: stone belt course, eave bands/modillions,
    # dormer, porch columns, porte-cochere half-walls/posts, deck rail.
    s.B.c=s.T(4.45,3.35)
    s.band(*MAIN,4.62,4.92,mat="trim",off=0.13)
    s.band(*MAIN,6.72,7.02,mat="trim",off=0.3)
    s.band(*MAIN,0,0.55,mat="trim",off=0.1)
    # Hipped dormer centred on NE facade (stage 5; was gabled): brown
    # wood-shingle sides (roof mat), exaggerated boxed eaves/modillions
    # matching the main roof, band of three nine-light windows.
    s.box(7.8,11.35,1.5,5.2,6.85,8.55,"roof")  # front breaks the main eave
    s.box(7.7,11.6,1.35,5.35,8.48,8.68,"trim")  # boxed eave
    s.roof_hip(7.8,11.35,1.5,5.2,8.68,9.6,1.05,over=0.55)
    for v in (2.35,3.35,4.35):
        win(s,11.35,v,0.78,7.25,8.38,face="E")  # three nine-light windows
    s.brackets(((11.65,1.45),(11.65,5.25)),8.48,n=7)  # dormer modillions
    for v in (-3.7,-0.4,2.9,5.15,7.3):
        s.box(12.82,13.18,v-0.18,v+0.18,0.55,3.6,"trim")
    s.box(12.85,13.15,-3.7,7.3,0,0.8,"wall")
    # Continuous buttressed brick half-walls under squared posts (stage 5).
    s.box(8.8,13.2,-7.2,-6.82,0,1.05,"wall")       # south half-wall
    s.box(12.82,13.2,-7.2,-3.7,0,1.05,"wall")      # east half-wall
    for u in (9.1,11.0,12.9):                      # buttresses, south
        s.box(u-0.34,u+0.34,-7.48,-6.82,0,1.05,"wall")
    for v in (-6.9,-5.35,-3.95):                   # buttresses, east
        s.box(12.82,13.48,v-0.34,v+0.34,0,1.05,"wall")
    for u,v in ((12.95,-6.95),(12.95,-5.35),(12.95,-3.95),(11.0,-6.95),(9.05,-6.95)):
        s.box(u-0.19,u+0.19,v-0.19,v+0.19,1.05,3.55,"trim")  # squared posts
    # Modillion blocks under main, porch and garage eaves (stage 5).
    s.brackets(((11.05,-3.7),(11.05,10.4)),7.0,n=20)
    s.brackets(((-2.15,-3.7),(-2.15,10.4)),7.0,n=20)
    s.brackets(((10.7,-4.05),(10.7,10.75)),7.0,n=1)
    s.brackets(((-1.8,-4.05),(10.7,-4.05)),7.0,n=18)
    s.brackets(((-1.8,10.75),(10.7,10.75)),7.0,n=18)
    s.brackets(((13.35,-3.7),(13.35,7.3)),3.6,n=16)   # porch eave
    s.brackets(((10.7,7.65),(13.0,7.65)),3.6,n=4)
    s.rail(((-3.2,-1.0),(-3.2,2.5)),3.4,4.25,n=8)
    s.B.c=s.T(-13.15,-5.6)
    s.band(*GARAGE,3.22,3.52,mat="trim",off=0.28)
    s.band(*GARAGE,0,0.5,mat="trim",off=0.1)
    s.brackets(((-20.2,-1.75),(-6.1,-1.75)),3.5,n=20)  # garage modillions
    s.brackets(((-20.2,-9.45),(-6.1,-9.45)),3.5,n=20)
    s.brackets(((-5.75,-9.1),(-5.75,-2.1)),3.5,n=10)
    s.brackets(((-20.55,-9.1),(-20.55,-2.1)),3.5,n=10)
    return s


SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # are the judged package, preserved byte-for-byte.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
