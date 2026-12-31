#!/usr/bin/env python3
"""Van Tassell Carriage Barn, 1010 E. 16th St, Cheyenne (78002829).
Evidence read/seen: NPS nomination Section 7 + continuation sheet +
Photos fetched to shared Wyoming NPS cache 2026-12-31 (main/south face
looking N, west+south faces looking E with fire escape, east+north faces
looking W, interiors). Frame two-story rectangular carriage barn c.1886,
approx 55x38 ft, moved c.1960 to Holliday Park minus its spired cupola
(cupola deliberately NOT modelled) and turned so the main entrance faces
south. Hip roof of wooden shingles painted red, cross gables on west and
north ends, dormers on east and south; west gable porthole window with
hoist beam above and French doors below opening to a wooden fire escape
(1974); north gable lunette; low east dormer with three sliding-sash
windows replacing haymow doors; prominent south dormer with three small
windows and hoist beam above; eight square windows below the roofline on
east and south faces, two sets of French doors on the south, single
east door with bracketed hood; recessed main entrance. Walls wooden
shingles painted white (rectangular below, curved/tile-like above)
except the south face in unpainted shake shingles covering two windows.
Chain-link fence is a site feature, not modelled.
Match: wyoming-matches.json top candidate 62222fd9 v3 named "Cheyenne
Artists Guild" -- the barn's occupant per the nomination (OSM+Microsoft
ML, 182.9 m2, height 5.64 m, score 33.1, 6.9 m from NRHP point, nearest
candidate by far; next is 290 m away). Outline 15.8x11.7 m in local
frame vs documented 55x38 ft (16.8x11.6 m): width exact, length ~1 m
short, modelled to the outline. Identity firm by occupant name +
dimensions + Holliday Park siting despite the sub-34 score;
footprintProblem: none (length shortfall noted).
Local frame u SE along the long axis (-33 deg, turned siting), v NE;
south/main face v=-4.7, east end u=+7.7, west gable u=-8.1, north
v=+7.0. Origin = footprint ring vertex-mean, never NRHP point.
Stages 1 massing, 2 openings/features, 3 materials, 5 fix round
(connected fire-escape stair, shingled/lowered dormers, differentiated
south openings with eight square windows east+south, brighter white
shingles); candidate.gltf == rounds/stage-5.gltf. No generic generator, no photo textures, no
Mapillary. Pending judge, publishable false."""
FOOTPRINTS=[{'gersId': '62222fd9-27d9-4ab1-8f18-d40904766c5c', 'version': 3, 'outline': [[-104.8036019, 41.1381025], [-104.80376, 41.1381793], [-104.8038351, 41.1380916], [-104.8037464, 41.1380485], [-104.803677, 41.1380148], [-104.8036019, 41.1381025]]}]
import sys
from pathlib import Path
REF="78002829"; NAME="Van Tassell Carriage Barn"
GERS="62222fd9-27d9-4ab1-8f18-d40904766c5c"
ANG=-33; EAVE=3.7; TOTAL=8.6
WALL=[0.97,0.94,0.87,1]; ROOF=[0.62,0.22,0.16,1]; ACCENT=[0.30,0.21,0.14,1]
TEXTURE="clapboard"
ANCHOR=(-104.8037241, 41.1380873)
WKB="0103000000010000000600000039e0a9366e335ac0787fbc57ad9144404f75c8cd70335ac0f93dfbdbaf9144401f78c60872335ac019ed4cfcac914440c691bd9470335ac08461c092ab91444008e3a7716f335ac0972e0e78aa91444039e0a9366e335ac0787fbc57ad914440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
BLK=(-8.1,7.7,-4.7,7.0)  # outline 15.8 x 11.7 m vs documented 55x38 ft

def build(stage=5):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(-0.2,1.15)
    # Stage 1 massing: rectangular frame barn, big red hip roof, west and
    # north cross gables, south and east dormers, dark shake south face.
    # Spired cupola removed before the move: deliberately not modelled.
    s.prism([(BLK[0],BLK[2]),(BLK[1],BLK[2]),(BLK[1],BLK[3]),(BLK[0],BLK[3])],
            0,EAVE,mat="wall")
    s.seg((BLK[1],BLK[2]-0.14),(BLK[0],BLK[2]-0.14),0,EAVE,mat="accent")  # south shakes
    s.roof_hip(BLK[0],BLK[1],BLK[2],BLK[3],EAVE,8.4,5.4,over=0.4)
    # West cross gable (porthole + fire-escape doors below).
    s.box(BLK[0]-0.25,-5.4,-1.2,3.5,EAVE,5.6,"wall")
    s.roof_gable(BLK[0]-0.25,-5.4,-1.2,3.5,5.6,8.3,axis="u",over=0.3)
    # North cross gable (lunette).
    s.box(-2.2,1.6,5.2,BLK[3]+0.25,EAVE,5.4,"wall")
    s.roof_gable(-2.2,1.6,5.2,BLK[3]+0.25,5.4,7.9,axis="v",over=0.3)
    # Prominent south dormer body; low sloping east dormer body.
    # Stage 5: dormers shingled pale like the walls, south dormer
    # narrower with a proper red gable cap, east dormer low/sloping.
    s.box(-1.75,1.35,BLK[2]-0.1,-1.7,4.25,6.05,"trim")
    s.roof_gable(-1.75,1.35,BLK[2]-0.1,-1.7,6.05,7.35,axis="v",over=0.24)
    s.box(5.35,BLK[1]+0.08,-0.45,2.75,4.0,5.3,"trim")
    s.roof_shed_u(5.35,BLK[1]+0.08,-0.45,2.75,5.95,5.3,over=0.2)
    if stage<2: return s
    # Stage 2 openings/features.
    def winS(u,v,w,h0,h1,kind="rect"):
        s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind)
    def winN(u,v,w,h0,h1,kind="rect"):
        s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind)
    def winE(u,v,w,h0,h1,kind="rect"):
        s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind)
    def winW(u,v,w,h0,h1,kind="rect"):
        s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind)
    # South/main face: recessed double-door entrance, two French-door
    # sets, square windows below the roofline (shakes cover two more,
    # deliberately omitted), dormer trio above.
    # Stage 5: recessed main entrance reads as a shake-covered recess
    # (deep jambs + lintel, doors set back) vs the two glazed
    # French-door sets flush in the shake wall.
    for u in (-1.32,0.92):
        s.box(u-0.14,u+0.14,BLK[2]-0.55,BLK[2]-0.05,0,3.05,"accent")
    s.box(-1.46,1.06,BLK[2]-0.55,BLK[2]-0.05,2.92,3.22,"accent")
    s.win(((0.62,BLK[2]-0.02),(-1.02,BLK[2]-0.02)),0.5,1.55,0.15,2.85,"door")
    s.steps(((0.85,BLK[2]-0.62),(-1.25,BLK[2]-0.62)),0.5,w=2.1,top=0.16,n=1)
    for u in (-4.8,3.9):
        s.win(((u+0.85,BLK[2]-0.2),(u-0.85,BLK[2]-0.2)),0.5,1.55,0.15,2.8,"door")
        for du in (-0.4,0.4):  # French-door glazing panes
            winS(u+du,BLK[2]-0.34,0.58,1.15,2.62)
    # Eight square windows below the roofline, east + south total
    # (four south here, four east below); the two shake-covered
    # south windows stay omitted, so no window sits over a door.
    for u in (-6.8,-3.05,1.55,5.85):
        winS(u,BLK[2]-0.2,0.8,2.6,3.4)
    for u in (-1.08,-0.2,0.68):
        winS(u,BLK[2]-0.14,0.62,4.65,5.75)
    # East end: hooded single door, square windows, dormer trio.
    s.win(((BLK[1],1.95),(BLK[1],0.85)),0.5,1.0,0.15,2.6,"door")
    for v in (-3.6,-1.2,3.8,6.0):
        winE(BLK[1],v,0.8,2.6,3.4)
    winE(BLK[1],5.6,0.85,1.1,2.1)
    for v in (0.15,1.15,2.15):
        winE(BLK[1]+0.1,v,0.66,4.35,5.15)
    # West gable: porthole, French doors to the fire escape, ground door.
    winW(BLK[0]-0.28,1.15,0.95,6.15,7.1,"disc")
    s.win(((BLK[0]-0.28,0.35),(BLK[0]-0.28,1.95)),0.5,1.45,3.85,5.6,"door")
    s.win(((BLK[0],0.6),(BLK[0],1.7)),0.5,1.0,0.15,2.55,"door")
    for v in (-3.2,5.2):
        winW(BLK[0],v,0.85,1.5,2.6)
    # North face: windows + lunette in the cross gable.
    for u in (-6.2,-3.4,3.2,6.0):
        winN(u,BLK[3],0.95,1.35,2.65)
    winN(-0.3,BLK[3]+0.28,1.5,5.75,6.7,"arch")
    # Wooden fire escape below the west French doors: platform, rails,
    # stair flight down to the south.
    # Stage 5: connected wooden fire escape as photographed -- landing
    # at the French doors, steep stair descending south with solid
    # stringers, treads, inclined rails both sides, support posts.
    import math as _m
    from manual_lib import P as _P
    s.box(BLK[0]-1.3,BLK[0]-0.02,0.0,2.3,3.66,3.82,"trim")  # landing
    s.rail(((BLK[0]-1.26,0.04),(BLK[0]-1.26,2.26)),3.82,4.78,n=6)
    s.rail(((BLK[0]-1.26,2.26),(BLK[0]-0.06,2.26)),3.82,4.78,n=4)
    for u in (BLK[0]-1.18,BLK[0]-0.14):  # landing posts to grade
        s.box(u-0.07,u+0.07,0.08,0.22,0,3.66,"accent")
        s.box(u-0.07,u+0.07,2.08,2.22,0,3.66,"accent")
    # stair: top at landing south edge (v=0, h=3.82), foot v=-4.35
    _top,_foot,_ht=0.0,-4.35,3.82
    for k in range(11):
        vv=_top-0.4*k; hh=_ht-0.35*(k+1)
        s.box(BLK[0]-1.22,BLK[0]-0.1,vv-0.42,vv,hh,hh+0.09,"trim")
    def _quad(pts,mat="accent"):
        s.B.g.quad(mat,*[[s.T(u,v)[0],h,-s.T(u,v)[1]] for u,v,h in pts])
    for u in (BLK[0]-1.24,BLK[0]-0.08):  # stringers
        _quad([(u,_top,_ht-0.05),(u,_foot,0.42),(u,_foot,0.02),(u,_top,_ht-0.5)])
        for dh in (0.92,0.5):  # inclined top + mid rails
            _quad([(u,_top,_ht+dh),(u,_foot,0.35+dh),(u,_foot,0.27+dh),(u,_top,_ht+dh-0.08)],"trim")
        for k in range(6):  # balusters
            f=k/5; vv=_top+(_foot-_top)*f; hh=_ht*(1-f)+0.35*f
            s.box(u-0.035,u+0.035,vv-0.035,vv+0.035,hh,hh+0.92,"trim")
    if stage<3: return s
    # Stage 3 materials/refinement: shingle coursing, corner/eave trim,
    # hoist beams, bracketed hood over the east door, foundation.
    s.band(BLK[0],BLK[1],BLK[2],BLK[3],0,0.55,mat="trim",off=0.1)
    for h in (0.85,1.5,2.15):  # rectangular first-level shingles
        s.band(BLK[0],BLK[1],BLK[2],BLK[3],h,h+0.05,mat="accent",off=0.035)
    for h in (2.62,2.92,3.22):  # curved upper shingles, finer courses
        s.band(BLK[0],BLK[1],BLK[2],BLK[3],h,h+0.045,mat="accent",off=0.05)
    # dormer shingle coursing on fronts/cheeks
    for h in (4.6,5.05,5.5):
        s.band(-1.75,1.35,BLK[2]-0.1,-1.7,h,h+0.06,mat="accent",off=0.04)
    for h in (4.35,4.75):
        s.band(5.35,BLK[1]+0.08,-0.45,2.75,h,h+0.06,mat="accent",off=0.04)
    s.band(BLK[0],BLK[1],BLK[2],BLK[3],EAVE-0.32,EAVE,mat="trim",off=0.16)
    for u in (BLK[0],BLK[1]):
        for v in (BLK[2],BLK[3]):
            s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,EAVE,"trim")
    # Hoist beams: above west porthole and above south dormer.
    s.box(BLK[0]-1.25,BLK[0]+0.3,0.98,1.32,7.35,7.62,"accent")
    s.box(-0.39,-0.01,BLK[2]-1.45,BLK[2]+0.3,6.62,6.92,"accent")
    # Bracketed hood over the east door.
    s.roof_shed_u(BLK[1]-0.05,BLK[1]+0.95,0.55,2.25,3.15,2.8,over=0.08)
    s.brackets(((BLK[1]+0.75,2.15),(BLK[1]+0.75,0.65)),2.8,n=3)
    # Recessed-entry surround on the south face.
    s.box(-1.45,1.05,BLK[2]-0.34,BLK[2]-0.14,2.9,3.2,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Documented approx 55x38 ft two-story frame barn; outline 15.8x11.7 m, modelled to outline; eave 3.7 m, hip ridge 8.4 m from photos/Overture height 5.64 m; cupola removed pre-move, not modelled; stage-5 fix, pending re-judge.")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # Final script builds the stage-5 candidate only; rounds/stage-1..3
    # on disk are the judged rounds and are not rewritten.
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
