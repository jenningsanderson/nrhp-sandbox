#!/usr/bin/env python3
"""Gov. John Wentworth House (73000175), 346 Pleasant St., Portsmouth.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos, cache-rockingham-5).
1763 2.5-story wooden dwelling, central hall, three main chimneys, hip roof, symmetric 5-bay front, Federal doorway, modillioned portico (enclosed vestibule) on two Tuscan columns, quoined corners, seven dormers segmental/triangular pediments, roof balustrade, modillioned cornice; kitchen wing along Wentworth St; large brick nursing home added south side/rear 1927. Photos: white clapboard, dark shutters, oval window and bay on right/side elevation, dormers, fence with urn posts.
MATCH: identity_held/assumptive merged: top dbd1030f 'Mark Wentworth House' 1872.1m2 score34.4 dist22.7 is the whole house+nursing-home complex (text: brick nursing home attached south/rear 1927), not the historic house alone; REJECTED 2a3c0554 185.1m2 NW across street (front faces NW toward Pleasant, house SE of street) and Wentworth-Gardner/Joshua Wentworth name-similar houses. Model only historic NE block+kitchen wing inside merged footprint; rest of complex not modelled, footprint fit poor/held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 65deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000175"; NAME="Gov. John Wentworth House"; GERS="dbd1030f-d6dd-439d-9512-cebc1006a104"
ANG=65; EAVE=7.2; TOTAL=10.0
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.48, 0.24, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-70.753012496,43.073364902)
FOOTPRINTS=[
 {'gersId': 'dbd1030f-d6dd-439d-9512-cebc1006a104', 'version': 2, 'outline': [[-70.7527786, 43.0737459], [-70.7529485, 43.0738042], [-70.7530552, 43.0736384], [-70.7530079, 43.0736221], [-70.7530414, 43.07357], [-70.7530738, 43.0735811], [-70.7533633, 43.0731309], [-70.7533446, 43.0731245], [-70.7533512, 43.0731143], [-70.7533413, 43.0731058], [-70.7534025, 43.0730725], [-70.7533681, 43.0730476], [-70.7533271, 43.0730287], [-70.7532806, 43.0730165], [-70.7532315, 43.073012], [-70.7532339, 43.0730673], [-70.7532151, 43.0730676], [-70.7532004, 43.0730905], [-70.7531799, 43.0730835], [-70.7531193, 43.0731777], [-70.7531361, 43.0731835], [-70.7531276, 43.0731967], [-70.7530723, 43.0731777], [-70.7530282, 43.073217], [-70.7529911, 43.0732601], [-70.7529623, 43.0733053], [-70.7529412, 43.0733527], [-70.7529604, 43.0733593], [-70.7529552, 43.0733786], [-70.7529682, 43.073383], [-70.7529603, 43.0734036], [-70.7529603, 43.0734233], [-70.7529362, 43.073415], [-70.7529274, 43.0734288], [-70.7528523, 43.0734031], [-70.7528353, 43.0734296], [-70.7528044, 43.073419], [-70.7527621, 43.0734849], [-70.7527642, 43.0734856], [-70.7526911, 43.0735993], [-70.7526836, 43.0735967], [-70.7526439, 43.0736585], [-70.7527009, 43.073678], [-70.7526981, 43.0736822], [-70.7527787, 43.0737099], [-70.7527814, 43.0737057], [-70.7528003, 43.0737122], [-70.7527786, 43.0737459]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000300000003c084b862db051c0675b728170894540a0c4e74e30b051c05aa7806a728945404c05700e32b051c069ddabfb6c8945404c080c4831b051c0a5e1ef726c8945402e628ed431b051c0bdfbe3bd6a8945405d9e735c32b051c0460d011b6b8945406de0b31a37b051c0dde9735a5c89454091e744cc36b051c0a704c4245c894540c099f3e736b051c05aaf33cf5b894540798e6dbe36b051c0ef12e6875b894540618e1ebf37b051c055de8e705a89454061d6d52e37b051c09186ae9f59894540326cde8236b051c0af15230159894540856dd5bf35b051c0c1c8cb9a588945404ab4e4f134b051c0971b0c755889454044aff5fb34b051c019f4ef445a8945409e561bad34b051c0d83274475a8945406255736f34b051c0fb928d075b8945404ba0771934b051c04930d5cc5a89454021df4a1b33b051c0f4250ae35d894540f8bbc16133b051c0ac8db1135e894540c2ed1a3e33b051c06a566c825e8945408101295632b051c0f4250ae35d894540cffd309d31b051c07041b62c5f894540762b950131b051c004cd429660894540bd67c98830b051c0ce0f6d1162894540e773493030b051c062c90b9f63894540b84bd18030b051c0c12d69d6638945409ad6016b30b051c0f69c4f7864894540647b88a130b051c08b8a389d64894540edeb658030b051c04fb4064a65894540edeb658030b051c0d82148ef658945405ebe501b30b051c09604a8a965894540cad067f62fb051c0d24a6b1d66894540facd69bb2eb051c067f6d445658945408f311c742eb051c078472124668945403c9281f22db051c0d8f335cb65894540c54a16412db051c0fa1f05f4678945406026e5492db051c00c5de4f967894540619f4a172cb051c01641adb36b894540138fd5f72bb051c0f9cbdd9d6b8945402b0252512bb051c0454948a46d894540dd4a65402cb051c0a437dc476e894540bad0a6342cb051c00fa6176b6e8945400668b6862db051c01af274536f894540608209922db051c0af8339306f894540d13a4fe12db051c07a28c0666f8945403c084b862db051c0675b728170894540",-70.753012496,43.073364902)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: model the attached 1927 brick nursing home explicitly
    # (accent=brick; historic windows/shutters dark 'roof') filling the
    # merged footprint SW and S of the historic NE block, subordinate
    # flat-roofed masses; historic block gains 7 dormers, quoins,
    # dark shutters and the side bay window. Nursing-home height
    # inferred (flat roof below historic ridge), flagged in README.
    s.walls(-34,18,-5,14,0,8.6,mat='accent'); s.box(-34.2,18.2,-5.2,14.2,8.6,8.95,mat='roof')
    s.walls(18,42,-12.5,3.5,0,8.6,mat='accent'); s.box(17.8,42.2,-12.7,3.7,8.6,8.95,mat='roof')
    for t in (0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92):
        for h0 in (1.2,3.9,6.4):
            s.win(((-34,14),(18,14)),t,0.95,h0,h0+1.7,mat='roof')
            s.win(((18,-5),(-34,-5)),t,0.95,h0,h0+1.7,mat='roof')
    for t in (0.12,0.3,0.5,0.7,0.88):
        for h0 in (1.2,3.9,6.4):
            s.win(((42,-12.5),(18,-12.5)),t,0.95,h0,h0+1.7,mat='roof')
            s.win(((42,3.5),(42,-12.5)),t,0.95,h0,h0+1.7,mat='roof')
    s.band(-34,18,-5,14,8.25,8.6,mat='trim',off=0.08); s.band(18,42,-12.5,3.5,8.25,8.6,mat='trim',off=0.08)
    s.walls(30,45,4,15,0,7.2); s.roof_hip(30,45,4,15,7.2,10.0,4.5,over=0.35)
    s.walls(19,30,6,14,0,5.6); s.roof_hip(19,30,6,14,5.6,7.6,3.2,over=0.3)
    F=((30,15),(45,15)); Bk=((45,4),(30,4)); Lf=((30,4),(30,15)); Rt=((45,15),(45,4))
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.95,1.0,3.1,mat='roof'); s.win(F,t,0.95,4.1,6.3,mat='roof')
    s.win(F,0.5,1.2,0.7,3.2,'door'); s.win(F,0.5,0.95,4.1,6.3,mat='roof')
    for t in (0.25,0.55,0.85): s.win(Rt,t,0.9,1.0,3.0,mat='roof'); s.win(Rt,t,0.9,4.1,6.2,mat='roof')
    s.win(Rt,0.5,0.8,3.4,4.4,'disc',mat='roof')
    for t in (0.3,0.7): s.win(Bk,t,0.9,1.0,3.0,mat='roof'); s.win(Bk,t,0.9,4.1,6.2,mat='roof'); s.win(Lf,t,0.9,1.0,3.0,mat='roof')
    for t in (0.25,0.55,0.85): s.win(((19,14),(30,14)),t,0.85,1.0,2.8,mat='roof'); s.win(((19,14),(30,14)),t,0.85,3.6,5.2,mat='roof')
    # dark shutters, both floors, front
    for u in (31.8,34.65,40.35,43.2):
        for h0,h1 in ((1.0,3.1),(4.1,6.3)):
            s.box(u-0.68,u-0.5,15,15.14,h0,h1,mat='roof'); s.box(u+0.5,u+0.68,15,15.14,h0,h1,mat='roof')
    # quoined corners: alternating trim blocks
    for cu,cv in ((30,15),(45,15),(30,4),(45,4)):
        for i in range(7):
            w=0.55 if i%2==0 else 0.38
            s.box(cu-w/2,cu+w/2,cv-w/2,cv+w/2,0.3+i*1.0,1.15+i*1.0,mat='trim')
    # side bay window on Rt (u=45), 1-story, hip cap
    s.walls(45,45.95,7.2,10.4,0.4,3.4); s.roof_hip(45,45.95,7.2,10.4,3.4,4.1,0.45,over=0.15)
    for t in (0.25,0.5,0.75): s.win(((45.95,7.2),(45.95,10.4)),t,0.6,1.0,3.0,mat='roof')
    s.band(30,45,4,15,6.8,7.2,mat='trim',off=0.1); s.band(30,45,4,15,0,0.6,mat='roof',off=0.06)
    for u in (33.5,37.5,42.5): s.chimney(u,9.5,8.2,11.2,w=1.0,mat='accent')
    # seven dormers: 3 front, 2 rear, 1 each side; dark overlay panels
    for u in (33,37.5,42):
        s.dormer(u,13.6,'N',7.5,w=1.1,h=1.4,depth=1.6)
        s.box(u-0.34,u+0.34,13.52,13.68,7.75,8.75,mat='roof')
    for u in (34,41):
        s.dormer(u,5.4,'S',7.5,w=1.1,h=1.4,depth=1.6)
        s.box(u-0.34,u+0.34,5.32,5.48,7.75,8.75,mat='roof')
    s.dormer(43.6,9.5,'E',7.5,w=1.1,h=1.4,depth=1.6)
    s.box(43.52,43.68,9.16,9.84,7.75,8.75,mat='roof')
    s.dormer(31.4,9.5,'W',7.5,w=1.1,h=1.4,depth=1.6)
    s.box(31.32,31.48,9.16,9.84,7.75,8.75,mat='roof')
    s.box(36.2,38.8,15,16.3,3.3,3.55,mat='trim'); s.column(36.5,16.0,0.7,3.3,0.11); s.column(38.5,16.0,0.7,3.3,0.11)
    s.rail(((32,11),(43,11)),9.9,10.6,n=12); s.steps(F,0.5,w=1.8,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.0m from nomination form/storeys + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
