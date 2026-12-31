#!/usr/bin/env python3
"""Jim Baker Cabin, Off WY 70, Savery (82001830).
Evidence read/seen: NPS nomination Section 7 + Photos fetched to shared
Wyoming NPS cache 2026-12-30. Weatherbeaten two-story rough-hewn cottonwood log fort-house, logs 12-15 in, concrete foundation. Lower story 16x31 ft exterior, two rooms, two windows each on north and south walls, door on each east and west face. Smaller second story single room approx 15 ft square, window on north and south, doors at east and west ends opening onto slightly sloping first-story roof. Cupola removed 1881, not modelled. Identity (judge correction): the
nomination continuation sheet states the cabin, formerly in Frontier
Park, Cheyenne, "is now located at Savery, Wyoming, not far from its
original location", moved 1973, reassembled at Savery on school-district
property as a museum, most logs original -- the Savery cabin IS the
historic cabin, returned, NOT a replica/wrong building. 1980 photos
caption Savery. Photos: historic view with railing, NW, east, west
facade Savery 1980, north+east Savery.
Match: named candidate Jim Baker Cabin 35.0m, 163.4 m2 T-shaped bbox 11.6x17.4 m vs documented lower 4.88x9.45 m (46 m2): footprint ~3.5x cabin area, presumably including museum/adjacent structure; documented form modelled in the north bar of the T (u -4.7..4.7, v -0.5..4.4), which portion is the cabin itself remains unverified from cache evidence. footprintProblem: too-big (NOT wrong-building).
Local frame u at 0 deg from east, v 90 deg CCW; origin =
footprint ring vertex-mean, never NRHP point. No arguments; writes
candidate.gltf (= rounds/stage-5.gltf, byte-identical copy); judged
rounds/stage-1..3.gltf retained untouched (build(1..3) unchanged).
Stage 5 (judge fix, pending re-judge): visible horizontal log coursing
with chink lines both stories + course-aligned corner log ends, plain
plank doors (no transom/black fill), smaller multi-pane windows,
concrete-grey foundation (no cream band), roof-deck railing at BOTH
ends, flattened near-flat overhanging upper roof.
No generic generator, no photo textures, no Mapillary.
HELD pending re-judge, publishable false."""
FOOTPRINTS=[{'gersId': '03608c41-d8b6-48aa-9a9d-7c480506adf6', 'version': 1, 'outline': [[-107.4493961, 41.0265316], [-107.4495335, 41.0265322], [-107.4495342, 41.0264449], [-107.4495094, 41.0264448], [-107.44951, 41.0263752], [-107.4494309, 41.0263749], [-107.4494303, 41.0264449], [-107.4493967, 41.0264448], [-107.4493961, 41.0265316]]}]
import sys
from pathlib import Path
REF="82001830"; NAME="Jim Baker Cabin"
GERS="03608c41-d8b6-48aa-9a9d-7c480506adf6"
ANG=0; EAVE=2.9; TOTAL=6.2
WALL=[0.53, 0.43, 0.33, 1]; ROOF=[0.34, 0.29, 0.24, 1]; ACCENT=[0.18, 0.15, 0.12, 1]
TEXTURE="clapboard"
ANCHOR=(-107.4494676, 41.0264492)
WKB="01030000000100000009000000cc1cdce7c2dc5ac0c027316365834440363d2828c5dc5ac03da5396865834440bfdb172bc5dc5ac0b052e68b62834440a70f13c3c4dc5ac01b930f8b62834440664e97c5c4dc5ac075b6364360834440f553d279c3dc5ac0b777b2406083444037154e77c3dc5ac0b052e68b628344408a5b60eac2dc5ac01b930f8b62834440cc1cdce7c2dc5ac0c027316365834440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build(stage=5):
    if stage>=5: return build5()
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0, 1.9)

    # Stage 1: documented lower log block + smaller square upper story offset west
    s.box(-5.0,5.0,-0.7,4.6,0,0.35,"trim")
    s.prism([(-4.7,-0.5),(4.7,-0.5),(4.7,4.4),(-4.7,4.4)],0.3,EAVE,mat="wall")
    s.roof_shed_v(-4.7,4.7,-0.5,4.4,3.25,3.05,over=0.35)
    s.prism([(-3.4,0.0),(1.2,0.0),(1.2,4.6),(-3.4,4.6)],3.05,5.6,mat="wall")
    s.roof_hip(-3.4,1.2,0.0,4.6,5.6,6.2,1.6,over=0.4)
    if stage<2: return s
    # Stage 2: doors east/west both levels, windows north/south per text
    for u in (-2.6,2.6):
        s.win(((u+0.45,4.4),(u-0.45,4.4)),0.5,0.85,1.0,2.45,"rect")
        s.win(((u-0.45,-0.5),(u+0.45,-0.5)),0.5,0.85,1.0,2.45,"rect")
    s.win(((-1.1+0.45,4.6),(-1.1-0.45,4.6)),0.5,0.85,3.8,5.25,"rect")
    s.win(((-1.1-0.45,0.0),(-1.1+0.45,0.0)),0.5,0.85,3.8,5.25,"rect")
    s.win(((4.7,1.4),(4.7,2.5)),0.5,1.0,0.35,2.5,"door")
    s.win(((-4.7,2.5),(-4.7,1.4)),0.5,1.0,0.35,2.5,"door")
    s.win(((1.2,1.8),(1.2,2.9)),0.5,1.0,3.1,5.3,"door")
    s.win(((-3.4,2.9),(-3.4,1.8)),0.5,1.0,3.1,5.3,"door")
    if stage<3: return s
    # Stage 3: log-end protrusions, foundation, roof-deck rail posts east
    for u in (-4.85,4.85):
        for v in (-0.5,4.4):
            for h in (0.7,1.3,1.9,2.5): s.box(u-0.18,u+0.18,v-0.18,v+0.18,h,h+0.28,"wall")
    for u in (-3.55,1.35):
        for v in (0.0,4.6):
            for h in (3.4,4.1,4.8,5.35): s.box(u-0.16,u+0.16,v-0.16,v+0.16,h,h+0.26,"wall")
    s.band(-4.7,4.7,-0.5,4.4,0.3,0.55,mat="trim",off=0.12)
    s.rail(((4.9,-0.4),(4.9,4.3)),3.2,4.05,n=8)
    return s

def build5():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,1.9)
    # Concrete-grey foundation (mat roof, grey in SPEC5), no cream band
    s.box(-4.95,4.95,-0.72,4.62,0,0.38,"roof")
    s.prism([(-4.7,-0.5),(4.7,-0.5),(4.7,4.4),(-4.7,4.4)],0.32,2.92,mat="wall")
    s.roof_shed_v(-4.7,4.7,-0.5,4.4,3.22,3.04,over=0.38)  # sloping lower roof deck
    s.prism([(-3.4,0.0),(1.2,0.0),(1.2,4.6),(-3.4,4.6)],3.04,5.58,mat="wall")
    s.roof_hip(-3.4,1.2,0.0,4.6,5.58,5.96,1.7,over=0.58)  # near-flat, overhanging
    def plank_door(seg,w,h0,h1):
        # Plain plank door: wood panel + vertical plank grooves, NO transom
        a,b=seg
        s.B.poly(s.T(*a),s.T(*b),0.5,w+0.22,[(-.5,h0-0.05),(.5,h0-0.05),(.5,h1+0.08),(-.5,h1+0.08)],"wall",0.055)
        s.B.poly(s.T(*a),s.T(*b),0.5,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"roof",0.08)
        for t in (0.28,0.5,0.72):
            s.B.poly(s.T(*a),s.T(*b),t,0.055,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],"accent",0.1)
        s.B.poly(s.T(*a),s.T(*b),0.5,w,[(-.5,(h0+h1)/2-0.09),(.5,(h0+h1)/2-0.09),
                 (.5,(h0+h1)/2+0.09),(-.5,(h0+h1)/2+0.09)],"wall",0.1)  # ledge brace
    def small_win(seg,h0=1.15,h1=2.42):
        s.win(seg,0.5,0.72,h0,h1,"rect")  # smaller, multi-pane via mullions
        a,b=seg
        for hh in (h0+(h1-h0)/3,h0+2*(h1-h0)/3):
            s.B.poly(s.T(*a),s.T(*b),0.5,0.72,[(-.5,hh-0.03),(.5,hh-0.03),(.5,hh+0.03),(-.5,hh+0.03)],"trim",0.1)
    for u in (-2.6,2.6):
        small_win(((u+0.36,4.4),(u-0.36,4.4)))
        small_win(((u-0.36,-0.5),(u+0.36,-0.5)))
    small_win(((-0.74,4.6),(-1.46,4.6)),3.85,5.12)
    small_win(((-1.46,0.0),(-0.74,0.0)),3.85,5.12)
    plank_door(((4.7,1.45),(4.7,2.45)),0.95,0.38,2.5)
    plank_door(((-4.7,2.45),(-4.7,1.45)),0.95,0.38,2.5)
    plank_door(((1.2,1.82),(1.2,2.78)),0.92,3.08,5.28)
    plank_door(((-3.4,2.78),(-3.4,1.82)),0.92,3.08,5.28)
    # Visible log coursing: chink lines every ~0.34 m (12-15 in logs), both stories
    h=0.62
    while h<2.9:
        s.band(-4.7,4.7,-0.5,4.4,h,h+0.085,mat="accent",off=0.055); h+=0.34
    h=3.34
    while h<5.55:
        s.band(-3.4,1.2,0.0,4.6,h,h+0.085,mat="accent",off=0.055); h+=0.34
    # Corner log ends aligned with courses, alternating protrusion
    for i,h in enumerate([0.45+0.34*k for k in range(8)]):
        for u in (-4.82,4.82):
            for v in (-0.5,4.4):
                du=0.3 if i%2==0 else 0.18
                s.box(u-du/2,u+du/2,v-0.17,v+0.17,h,h+0.27,"wall")
    for i,h in enumerate([3.18+0.34*k for k in range(7)]):
        for u in (-3.52,1.32):
            for v in (0.0,4.6):
                du=0.28 if i%2==0 else 0.16
                s.box(u-du/2,u+du/2,v-0.16,v+0.16,h,h+0.26,"wall")
    # Roof-deck railing around exposed lower roof at BOTH ends
    s.rail(((4.85,-0.35),(4.85,4.25)),3.18,4.02,n=9)   # east end
    s.rail(((1.35,4.42),(4.85,4.42)),3.1,3.94,n=7)     # east deck north edge
    s.rail(((4.85,-0.52),(1.35,-0.52)),3.24,4.08,n=7)  # east deck south edge
    s.rail(((-4.85,4.25),(-4.85,-0.35)),3.18,4.02,n=9)  # west end
    s.rail(((-4.85,4.42),(-3.55,4.42)),3.1,3.94,n=3)   # west deck north edge
    s.rail(((-3.55,-0.52),(-4.85,-0.52)),3.24,4.08,n=3)  # west deck south edge
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 2.9 m, total 6.2 m estimated from nomination/photos (see README).")
SPEC5=ModelSpec(REF,NAME,GERS,[0.59,0.51,0.42,1],[0.43,0.4,0.37,1],ACCENT,TEXTURE,2.92,6.0,
 "Stage 5: eave 2.92 m, total 6.0 m, near-flat upper roof per judge/photos (see README).")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5-fix-pending-rejudge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
