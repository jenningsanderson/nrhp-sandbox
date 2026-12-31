#!/usr/bin/env python3
"""Union Congregational Church and Parsonage, 110 Bennett St, Buffalo (85000248).
Evidence: nomination Section 7 + Photos 1,3 viewed (view west / northeast).
1884 frame church 26x29 ft, narrow beveled siding, south entry hall; 1911-12
moved onto basement 14 ft wider, west gable addition, north-south roof extended
over entry, square belfry tower at southwest juncture two feet above roof peaks
with large square open belfry, rooms added north 1938/1953, 1913 stained glass,
tall paired windows, stone-faced basement (1974 flagstone), exposed carved/
pierced rafters. Parsonage 1910 just northwest: frame, gable roof, tall paired
windows, shed-roofed south porch. Match: TWO contributing buildings, both
exact-named Overture footprints accepted -- church 6e19d307 (374 m2 L-plan,
13.8 m) primary + parsonage d0b91387 (115.9 m2, 6.8 m); both in FOOTPRINTS,
both modelled. Local u NE (16 deg town grid), v NW; church L: sanctuary/
west wing v[-14,2], north rooms u[-0.35,8.78] v[2,14.08]; parsonage centred
uv(-8.2,9.3). Origin = church footprint vertex-mean. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '6e19d307-33a5-449c-becd-ae57ac72cb72', 'version': 2, 'outline': [[-106.6961704, 44.3453304], [-106.6962807, 44.3453076], [-106.696231, 44.3451847], [-106.6963305, 44.3451641], [-106.6962815, 44.345043], [-106.6960717, 44.3450864], [-106.6961704, 44.3453304]]},
 {'gersId': 'd0b91387-2668-41f9-9e35-e1063cb83903', 'version': 2, 'outline': [[-106.696322, 44.3453104], [-106.6964319, 44.3452912], [-106.6963998, 44.3451819], [-106.6962817, 44.345203], [-106.696322, 44.3453104]]},
]
import math, sys
from pathlib import Path
REF="85000248"; NAME='Union Congregational Church and Parsonage'
GERS="6e19d307-33a5-449c-becd-ae57ac72cb72"
ANG=16.0; EAVE=6.0; TOTAL=13.4
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.25, 0.23, 0.22, 1]
ACCENT=[0.56,0.53,0.48,1]; TEXTURE="clapboard"  # warm-grey flagstone (stage 5) / muted stained glass
ANCHOR=(-106.69622763333332, 44.345186033333334)
WKB="010300000001000000070000005e1c4b0e8eac5ac045285bc9332c464081d5ecdc8fac5ac0b687180a332c464087dd770c8fac5ac02fca22032f2c4640452dcdad90ac5ac06ba054562e2c4640d4d347e08fac5ac05b5b785e2a2c4640f4ca50708cac5ac0ae2589ca2b2c46405e1c4b0e8eac5ac045285bc9332c4640"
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
    # Stage 5 (judge fixes, regression-checked vs stage 3): tower narrowed
    # (3.2 m sq) and raised so a large square open belfry with paired
    # openings clears both ridges, legible cross; sanctuary pitch steepened
    # and cross-gable separated (west wing lower, north rooms stepped down
    # and inset, no longer one long roof mass); basement raised to a full
    # warm-grey flagstone storey; parsonage kept on its footprint but as a
    # plain lower gable with legible shed-roofed south porch; tall paired
    # stained glass regularised (two pairs per side); rafter brackets removed.
    s.prism([(-8.5,-14),(8.9,-14),(8.9,14.08),(-0.35,14.08),(-0.35,-0.07),(-8.5,-0.07)],0,2.1,mat="accent")
    s.walls(-0.3,8.9,-14,2,2.1,6.0)                      # sanctuary
    s.roof_gable(-0.3,8.9,-14,2,6.0,9.7,axis="v",over=0.35)
    s.walls(-8.5,-0.3,-14,-0.07,2.1,5.5)                 # 1911-12 west addition
    s.roof_gable(-8.5,-0.1,-14,-0.07,5.5,8.6,axis="u",over=0.3)
    s.walls(0.1,8.5,2,13.9,1.7,4.3)                      # 1938/53 north rooms, stepped down/inset
    s.roof_gable(0.1,8.5,2,13.9,4.3,6.3,axis="v",over=0.25)
    s.walls(-8.9,-5.7,-14.4,-11.2,0,8.6)  # protrudes 0.4 m at SW corner so shaft reads                 # narrow SW tower shaft
    s.walls(-9.05,-5.55,-14.55,-11.05,8.6,10.45)         # large square open belfry stage
    s.pyramid(-7.3,-12.8,2.05,2.05,10.45,11.95)          # pyramidal tower roof, overhanging
    s.walls(-12.9,-3.5,3.2,15.5,0.4,3.9)                 # parsonage (on footprint)
    s.roof_gable(-12.9,-3.5,3.2,15.5,3.9,6.1,axis="v",over=0.3)  # plain gable, lower
    s.walls(-11.6,-4.8,1.3,3.2,0.4,2.55,sides="EW")      # parsonage south porch
    s.roof_shed_v(-11.6,-4.8,1.3,3.2,2.55,3.25,over=0.2)
    # openings: regular tall paired stained glass, belfry, doors
    east=((8.9,-14),(8.9,2)); south=((-0.3,-14),(8.9,-14)); west=((-8.5,-14),(-8.5,-0.07))
    for c in (-9.6,-3.6):                                # east: two pairs
        for d in (-0.58,0.58): s.win(east,(c+d+14)/16,0.85,3.0,5.6,mat="roof")
    for u in (3.1,6.1): s.win(south,(u+0.3)/9.2,1.05,3.0,5.6,mat="roof")   # south gable pair
    s.win(south,0.53,0.7,6.9,8.1,mat="roof")                        # gable vent window
    for v in (-11.2,-7.05,-2.9): s.win(west,(v+14)/13.93,0.95,3.0,5.3,mat="roof")  # west tall windows
    neast=((8.5,2),(8.5,13.9))
    for t in (0.25,0.55,0.85): s.win(neast,t,1.1,2.3,4.0,mat="roof")  # north-room windows
    for t in (0.18,0.42,0.66,0.9): s.win(south,t,0.55,0.7,1.7,mat="roof")  # basement windows, south
    for t in (0.25,0.55,0.85): s.win(east,t,0.55,0.7,1.7,mat="roof")       # basement windows, east
    s.win(((-5.7,-14.4),(-5.7,-11.2)),0.5,1.2,0.15,2.0,"door")  # tower basement door (photo 3)
    s.win(((-8.9,-14.4),(-5.7,-14.4)),0.5,0.55,4.6,6.0,mat="roof")         # tower narrow window, south
    s.win(((-5.7,-14.4),(-5.7,-11.2)),0.5,0.55,4.6,6.0,mat="roof")         # tower narrow window, east
    for seg in (((-9.05,-14.55),(-5.55,-14.55)),((-5.55,-14.55),(-5.55,-11.05)),
                ((-5.55,-11.05),(-9.05,-11.05)),((-9.05,-11.05),(-9.05,-14.55))):
        s.win(seg,0.3,1.05,8.95,10.25,mat="roof"); s.win(seg,0.7,1.05,8.95,10.25,mat="roof")  # paired belfry openings
    s.B.c=s.T(-8.2,9.3)                                   # parsonage outward centre
    ps=((-12.9,3.2),(-3.5,3.2)); pe=((-3.5,3.2),(-3.5,15.5)); pw=((-12.9,15.5),(-12.9,3.2))
    s.win(ps,0.5,1.1,0.45,2.55,"door")
    for t in (0.3,0.55,0.8): s.win(pe,t,1.3,1.5,3.6,mat="roof")      # tall paired windows
    for t in (0.3,0.65): s.win(pw,t,1.3,1.5,3.6,mat="roof")
    s.win(ps,0.22,1.1,1.5,3.4,mat="roof"); s.win(ps,0.78,1.1,1.5,3.4,mat="roof")
    s.B.c=s.T(0,0)
    # refinement: legible cross, flagstone cap, belfry bands, porch posts
    s.box(-7.39,-7.21,-12.89,-12.71,11.95,13.4,"accent")  # cross, vertical
    s.box(-7.8,-6.8,-12.89,-12.71,12.68,12.86,"accent")   # cross bar
    s.band(-8.5,8.9,-14,2,1.95,2.18,mat="trim",off=0.08)  # flagstone basement cap
    s.band(-9.05,-5.55,-14.55,-11.05,8.45,8.68,mat="trim",off=0.07)   # belfry sill band
    s.band(-9.05,-5.55,-14.55,-11.05,10.3,10.5,mat="trim",off=0.07)   # belfry cap band
    for u in (-11.4,-8.2,-5.0): s.column(u,1.5,0.4,2.6,r=0.09)         # porch posts
    s.chimney(2.0,10.0,6.3,7.6,w=0.6)                     # north-rooms chimney
    s.steps(((-5.7,-14.4),(-5.7,-11.2)),0.5,w=1.8,top=0.18,n=1)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights from nomination proportions/photos and Overture height where present; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"pending-rejudge","heldReason":'stage-5 fix pending rejudge; two contributing buildings modelled (church 6e19d307 primary + parsonage d0b91387), anchor unverified'}))
