#!/usr/bin/env python3
"""Boeing/United Airlines Terminal Building, Hangar and Fountain,
200 E. 8th Ave., Cheyenne (85000249), 2 contributing buildings + fountain.
Evidence: NPS nomination Section 7 + Photos in shared Wyoming NPS cache
(fetched 2026-12-31; terminal south front/rear, hangar west/south,
fountain). Terminal (1929): two-story, nine bays, red pressed brick on
concrete base, flat parapet roof, basket-weave brick band near parapet,
projecting entrance vestibule with double doors, marquee, large upper
wood-paned window and Boeing-insignia circle, small east addition.
Hangar directly north (1930 in significance text; 1939 in description):
red brick, two-story hangar with large glass-paned sliding doors and
clerestory band on east/west walls, gable roof with parapets, corner
pilasters, one-story south office wing (1952 frame second story above,
overhead doors), two-story north wing. Fountain (1934) in 8th Ave.
median south of terminal: Art Deco terra-cotta, two stacked pools,
tall rectangular spire with lighthouse beacon, sculpted airplane panel;
modelled at approximate median position south of the terminal (no
footprint; position flagged in README).
Match: two footprints modelled together -- terminal 299a0d25 v1
(534.9 m2, approx 28.4x19.6 m, polygon-overlap 1.00, dist 15.0 m) and
hangar 96e05c4c v1 (3391.6 m2, approx 61.1x56.4 m, overlap 0.70,
dist 21.9 m), both OSM. footprintProblem one-of-several.
Anchor is the mean of all ring vertices of both footprints, never NRHP
point. ANG=0: u east, v north; terminal south front at low v.
No generator, no photo textures, no Mapillary. Stage 5 fix (judge
stage-3 HELD 3.0): fountain rebuilt as stacked stepped pools + broad
rectangular spire, vestibule centred on its bay, hangar parapets/
ridge, pale 1952 south-wing story, patterned basket-weave. Pending re-judge."""
FOOTPRINTS=[{'gersId': '299a0d25-4ee1-455a-9c36-6faa42622e36', 'version': 1, 'outline': [[-104.8205701, 41.1536891], [-104.8209058, 41.1536919], [-104.8209085, 41.153516], [-104.820753, 41.1535146], [-104.8207529, 41.1535238], [-104.8205726, 41.1535223], [-104.8205701, 41.1536891]]}, {'gersId': '96e05c4c-c9cb-4445-a031-865400c14180', 'version': 1, 'outline': [[-104.82057, 41.1545322], [-104.8212752, 41.1545322], [-104.8212824, 41.1541175], [-104.8212845, 41.1540259], [-104.820556, 41.1540223], [-104.82057, 41.1545322]]}]
REF="85000249"; NAME='Boeing/United Airlines Terminal Building, Hangar and Fountain'
GERS="299a0d25-4ee1-455a-9c36-6faa42622e36"
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.22, 0.3, 0.36, 1]
TEXTURE="brick"
ANCHOR=(-104.8208574, 41.1538807)
WKB="01030000000100000007000000d4e4733884345ac037209d15ac93444031067bb889345ac07e141a2dac9344408a20cec389345ac0d5b48b69a69344400246973787345ac0b13acd5da693444038e62b3787345ac02e14faaaa6934440993ff04284345ac075da649ea6934440d4e4733884345ac037209d15ac934440"
ANG=0
NOTE='Two contributing brick buildings plus fountain; terminal eave 7.6 m, hangar ridge 14.0 m, fountain spire 10.4 m, all estimated from photos; pending re-judge (see README).'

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
_T=T; T=lambda u,v,_T=_T: _T(u+3.71,v+3.91)
def sculptor(cx,cy):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(cx,cy); return s
def win(s,u,v,w,h0,h1,kind="rect",mat="accent",face="S"):
    if face in "SN": seg=((u-w/2,v),(u+w/2,v))
    else: seg=((u,v-w/2),(u,v+w/2))
    s.win(seg,0.5,w,h0,h1,kind,mat=mat)


EAVE=10.5; TOTAL=14.2
TERM=(-8.0,20.4,-43.5,-24.8); VEST=(3.7,8.7,-44.6,-43.5)  # centred on bay u=6.2 (stage 5)
HWING_S=(-39.5,21.5,11.7,27.0); HMAIN=(-39.5,21.5,27.0,57.0); HWING_N=(-39.5,21.5,57.0,68.1)
BAYS=[-6.4+3.15*i for i in range(9)]
def build(stage=5):
    s=sculptor(6.2,-34.0)
    # Stage 1 massing: terminal + vestibule, hangar south wing / main
    # gabled volume / north wing, fountain pools and spire.
    s.prism([(TERM[0],TERM[2]),(TERM[1],TERM[2]),(TERM[1],TERM[3]),(TERM[0],TERM[3])],0,7.6,mat="wall",cap="roof")
    s.prism([(VEST[0],VEST[2]),(VEST[1],VEST[2]),(VEST[1],VEST[3]),(VEST[0],VEST[3])],0,8.0,mat="wall",cap="roof")
    s.B.c=s.T(-9.0,40.0)
    _sw=[(HWING_S[0],HWING_S[2]),(HWING_S[1],HWING_S[2]),(HWING_S[1],HWING_S[3]),(HWING_S[0],HWING_S[3])]
    s.prism(_sw,0,4.45,mat="wall")  # 1930s brick office wing
    s.prism(_sw,4.45,7.8,mat="trim",cap="roof")  # 1952 frame/asbestos 2nd story, pale (stage 5)
    s.prism([(HMAIN[0],HMAIN[2]),(HMAIN[1],HMAIN[2]),(HMAIN[1],HMAIN[3]),(HMAIN[0],HMAIN[3])],0,10.5,mat="wall")
    s.roof_gable(HMAIN[0],HMAIN[1],HMAIN[2],HMAIN[3],10.5,14.0,axis="u",over=0.15)  # legible ridge
    s.band(*HMAIN,10.5,11.15,mat="wall",off=0.16)  # gable parapets, all sides
    s.box(HMAIN[0],HMAIN[1],41.75,42.25,13.95,14.2,"roof")  # ridge cap
    s.prism([(HWING_N[0],HWING_N[2]),(HWING_N[1],HWING_N[2]),(HWING_N[1],HWING_N[3]),(HWING_N[0],HWING_N[3])],0,8.5,mat="wall",cap="roof")
    # Fountain rebuilt from photos (stage 5), centred on the vestibule
    # axis u=6.2 in the 8th Ave. median: two stacked stepped octagonal
    # pools, broad rectangular stepped terra-cotta spire, beacon cap.
    s.B.c=s.T(6.2,-62.0)
    s.cyl(6.2,-62.0,3.55,0,0.55,mat="trim",seg=8)      # lower pool, stepped
    s.cyl(6.2,-62.0,3.25,0.55,1.05,mat="trim",seg=8)
    s.cyl(6.2,-62.0,3.45,1.05,1.25,mat="trim",seg=8)   # lower rim, terra-cotta
    s.cyl(6.2,-62.0,2.35,1.25,1.95,mat="trim",seg=8)   # upper pool
    s.cyl(6.2,-62.0,2.55,1.95,2.15,mat="trim",seg=8)   # upper rim
    s.box(4.95,7.45,-63.25,-60.75,2.15,3.1,"trim")      # spire steps
    s.box(5.25,7.15,-62.95,-61.05,3.1,4.1,"trim")
    s.box(5.5,6.9,-62.7,-61.3,4.1,8.9,"trim")           # broad rectangular spire
    s.box(6.05,6.35,-62.85,-61.15,4.1,8.9,"wall")       # spire centre rib, terra-cotta
    s.box(5.35,7.05,-62.85,-61.15,8.9,9.35,"trim")      # beacon stage
    s.cyl(6.2,-62.0,0.42,9.35,10.05,mat="accent",seg=10)  # lighthouse beacon
    s.cone(6.2,-62.0,0.62,10.05,10.45,mat="roof",seg=10)
    if stage<2: return s
    # Stage 2 openings. Terminal: nine south bays, vestibule door and
    # large upper window, rear grouped windows/doors, end windows.
    s.B.c=s.T(6.2,-34.0)
    for i,u in enumerate(BAYS):
        if i==4:
            win(s,u,-44.6,2.4,0.15,3.2,"door",face="S")
            win(s,u,-44.6,2.6,4.0,7.0,face="S")
        else:
            win(s,u,-43.5,1.5,1.1,3.4,face="S")
            win(s,u,-43.5,1.5,4.3,6.7,face="S")
        win(s,u,-24.8,1.6,4.3,6.7,face="N")
        if i%3==1:
            win(s,u,-24.8,1.3,0.15,3.0,"door",face="N")
        else:
            win(s,u,-24.8,1.6,1.1,3.4,face="N")
    for v in (-39.0,-34.0,-29.0):
        for h0,h1 in ((1.1,3.4),(4.3,6.7)):
            win(s,-8.0,v,1.5,h0,h1,face="W")
            win(s,20.4,v,1.5,h0,h1,face="E")
    win(s,20.4,-27.0,1.4,0.15,3.2,"arch",face="E")
    # Hangar: glass sliding doors + clerestory east/west, south-wing
    # overhead doors and upper window band, north-wing windows.
    s.B.c=s.T(-9.0,40.0)
    for u,face in ((-39.5,"W"),(21.5,"E")):
        for v in (32.0,37.0,42.0,47.0,52.0):
            win(s,u,v,4.4,0.1,7.4,face=face)
        for v in (30.5,35.5,40.5,45.5,50.5,55.0):
            win(s,u,v,4.2,7.9,9.9,face=face)
    for u in (-32.0,-20.0,-8.0,4.0,16.0):
        s.box(u-2.2,u+2.2,11.55,11.85,0.1,3.4,"trim")
        s.box(u-2.2,u+2.2,11.5,11.8,3.4,3.55,"accent")
    for u in range(-36,20,4):
        win(s,float(u),11.7,2.6,4.6,7.0,face="S")
    for u in range(-34,20,6):
        win(s,float(u),68.1,2.4,1.4,3.6,face="N")
        win(s,float(u),68.1,2.4,4.8,7.4,face="N")
    for v in (16.0,21.0,62.0):
        win(s,-39.5,v,2.2,4.6,7.0,face="W")
        win(s,21.5,v,2.2,4.6,7.0,face="E")
    # External stair at south end of hangar west wall (photo p1).
    for i in range(7):
        s.box(-41.2,-39.6,14.0+i*1.05,14.9+i*1.05,0.4+i*0.85,0.65+i*0.85,"trim")
    if stage<3: return s
    # Stage 3 materials: concrete bases, basket-weave/parapet bands,
    # soldier courses, corner pilasters, marquee, insignia, relief.
    s.B.c=s.T(6.2,-34.0)
    for rect,h in ((TERM,7.6),(VEST,8.0)):
        s.band(*rect,0,0.9,mat="trim",off=0.14)
        s.band(*rect,h-0.35,h,mat="trim",off=0.18)
    s.band(*TERM,6.75,7.25,mat="wall",off=0.14)  # basket-weave band, brick-toned
    _u=TERM[0]+0.35
    while _u<TERM[1]-0.2:  # woven pattern: alternating pale brick ticks S+N
        for _v in (TERM[2]-0.3,TERM[3]+0.02):
            s.box(_u,_u+0.34,_v,_v+0.28,6.8,7.2,"trim")
        _u+=0.62
    s.band(*TERM,3.75,4.05,mat="trim",off=0.1)
    s.box(3.55,8.85,-45.7,-44.5,3.35,3.6,"trim")  # marquee, centred on vestibule/bay
    win(s,6.2,-44.62,1.05,7.02,8.07,kind="disc",mat="trim",face="S")  # Boeing insignia circle, enlarged
    s.B.c=s.T(-9.0,40.0)
    for rect,h in ((HWING_S,7.8),(HWING_N,8.5)):
        s.band(*rect,0,0.8,mat="trim",off=0.14)
        s.band(*rect,h-0.35,h,mat="trim",off=0.18)
    s.band(*HWING_S,4.15,4.45,mat="trim",off=0.1)
    s.band(*HWING_S,7.15,7.45,mat="trim",off=0.1)
    for u in (-39.5,21.5):
        for v in (27.0,57.0):
            s.box(u-0.55,u+0.55,v-0.55,v+0.55,0,11.0,"wall")
            s.box(u-0.7,u+0.7,v-0.7,v+0.7,11.0,11.35,"trim")
    s.box(-39.7,-39.3,30.0,54.0,9.95,10.45,"trim")  # west sign band, no lettering
    s.B.c=s.T(6.2,-62.0)
    # Sculpted airplane/cloud relief on the upper pool wall (S + E + W),
    # lettering/figures abstracted as a terra-cotta panel with pale relief.
    s.box(4.75,7.65,-64.42,-64.22,1.32,1.92,"wall")
    s.box(5.55,6.85,-64.52,-64.4,1.55,1.72,"trim")   # airplane body relief
    s.box(6.05,6.35,-64.52,-64.4,1.38,1.88,"trim")   # wing relief
    for _u in (3.72,8.48):
        s.box(_u,_u+0.2,-63.3,-60.7,1.32,1.92,"wall")
    return s


SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,NOTE)
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # are the judged package, preserved byte-for-byte.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
