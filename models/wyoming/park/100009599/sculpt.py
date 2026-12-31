#!/usr/bin/env python3
"""Sage Creek Community Club, 5677 Greybull Highway, Cody (100009599). NPS pdfhost returned a placeholder image (nomination not posted online, checked 2026-12-30); form from Alliance for Historic Wyoming Aug 2024 photo viewed in shared cache (white clapboard gable end, 'SAGE CREEK COMMUNITY CLUB EST. CA. 1924' sign over one tall double-hung window, bracketed eaves, raised concrete basement with water table, side entry platform with metal railing) plus listing notices (club formed 1922, cornerstone 1924, basement kitchen/dining, stage at one end). Top match candidate 52e7acca v2 accepted: polygon-overlap 1.00, 11.2x18.8 m rectangle. Mapillary: no panoramas within 400 m. Side/rear window rhythm inferred - flagged in README. No generic generator, no photo textures. Held, pending judge."""
FOOTPRINTS=[
 {'gersId': '52e7acca-19b2-4a75-83cd-de19df3b74b4', 'version': 2, 'outline': [[-108.9852238, 44.5119325], [-108.9852253, 44.5121015], [-108.9853655, 44.5121009], [-108.9853641, 44.5119319], [-108.9852238, 44.5119325]]},
]
import math, sys
from pathlib import Path
REF="100009599"; NAME="Sage Creek Community Club"
GERS="52e7acca-19b2-4a75-83cd-de19df3b74b4"
ANG=0; EAVE=4.4; TOTAL=8.1
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.42, 0.43, 0.44, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-108.985294675, 44.512016700000004)
WKB="010300000001000000050000006a0f20e80d3f5bc038a110018741464046ac6aee0d3f5bc0c45dbd8a8c414640d446753a103f5bc047e0b4858c414640c2099634103f5bc0bb2308fc864146406a0f20e80d3f5bc038a1100187414640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Local metres: rectangle x -5.6..5.6, y -9.41..9.41, long axis N-S,
# gable ends N/S (photo: gable end, sign, one tall double-hung window,
# bracketed eaves, raised concrete basement, side platform with railing).
def build(stage=3):
    if stage>=5: return build5()
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism([(-5.6,-9.41),(5.6,-9.41),(5.6,9.41),(-5.6,9.41)],0,EAVE,mat="wall")
    s.roof_gable(-5.6,5.6,-9.41,9.41,EAVE,TOTAL,axis="v",over=0.55)
    s.box(5.6,7.3,4.6,8.6,0,1.15,"trim")  # side entry platform (photo, right)
    if stage<2: return s
    N=((-5.6,9.41),(5.6,9.41)); S=((5.6,-9.41),(-5.6,-9.41))
    E=((5.6,-9.41),(5.6,9.41)); W=((-5.6,9.41),(-5.6,-9.41))
    s.win(N,0.5,1.35,1.9,4.0,"rect")                    # gable-end tall window (photo)
    s.win(N,0.5,2.7,4.65,5.45,"rect")                   # sign band above it (photo)
    s.win(S,0.5,1.35,1.9,4.0,"rect")
    for t in (0.16,0.38,0.62,0.84): s.win(W,t,1.25,1.9,4.0,"rect")
    for t in (0.16,0.38,0.58): s.win(E,t,1.25,1.9,4.0,"rect")
    s.win(E,0.86,1.15,1.15,3.6,"door")                  # side door to platform
    for t in (0.25,0.5,0.75):                           # basement windows
        s.win(E,t,0.9,0.35,1.0,"rect"); s.win(W,t,0.9,0.35,1.0,"rect")
    s.steps(((7.3,5.6),(7.3,7.6)),0.5,w=1.8,top=1.15,n=4)
    s.rail(((7.25,4.65),(7.25,8.55)),1.15,2.05,n=8)
    s.rail(((5.65,8.55),(7.25,8.55)),1.15,2.05,n=4)
    if stage<3: return s
    # Stage 3: white corner boards, eave brackets, water table, foundation.
    s.band(-5.6,5.6,-9.41,9.41,0,1.15,mat="trim",off=0.07)       # concrete basement
    s.band(-5.6,5.6,-9.41,9.41,1.15,1.42,mat="trim",off=0.12)    # water table (photo)
    s.band(-5.6,5.6,-9.41,9.41,EAVE-0.22,EAVE,mat="trim",off=0.1)
    for u,v in ((-5.6,-9.41),(5.6,-9.41),(5.6,9.41),(-5.6,9.41)):
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,1.15,EAVE,"trim")
    s.brackets(N,EAVE-0.1,n=5); s.brackets(S,EAVE-0.1,n=5)
    s.brackets(E,EAVE-0.1,n=9); s.brackets(W,EAVE-0.1,n=9)
    s.chimney(0,-6.5,6.6,8.1,w=0.65,mat="trim")
    return s

# Stage 5 (judge HELD 2.90 fix): gable ridge 7.6 m (not 8.1 chimney-top),
# wider eave overhang, light sign board with dark border over a single
# tall one-over-one double-hung window, dark metal platform railing,
# grey concrete basement separated from clapboard, legible rafter tails /
# gable knee braces, unevidenced chimney removed (total = ridge 7.6 m).
def build5():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism([(-5.6,-9.41),(5.6,-9.41),(5.6,9.41),(-5.6,9.41)],0,EAVE,mat="wall")
    s.roof_gable(-5.6,5.6,-9.41,9.41,EAVE,7.6,axis="v",over=0.75)
    s.box(5.6,7.3,4.6,8.6,0,1.15,"trim")  # side entry platform (photo)
    N=((-5.6,9.41),(5.6,9.41)); S=((5.6,-9.41),(-5.6,-9.41))
    E=((5.6,-9.41),(5.6,9.41)); W=((-5.6,9.41),(-5.6,-9.41))
    # single tall double-hung, one-over-one (no vertical mullion), both gables
    s.B.rect(s.T(*N[0]),s.T(*N[1]),0.5,1.25,1.9,4.0,"accent",mullions=0)
    s.B.rect(s.T(*S[0]),s.T(*S[1]),0.5,1.25,1.9,4.0,"accent",mullions=0)
    # light sign board with dark border over the north window (photo)
    s.box(-2.0,2.0,9.41,9.59,4.72,5.62,"trim")
    s.box(-2.0,2.0,9.59,9.65,5.5,5.62,"accent"); s.box(-2.0,2.0,9.59,9.65,4.72,4.84,"accent")
    s.box(-2.0,-1.88,9.59,9.65,4.72,5.62,"accent"); s.box(1.88,2.0,9.59,9.65,4.72,5.62,"accent")
    s.box(-1.55,1.55,9.59,9.64,5.28,5.35,"accent")  # sign lettering lines (no text)
    s.box(-1.1,1.1,9.59,9.64,5.0,5.06,"accent")
    for t in (0.16,0.38,0.62,0.84): s.win(W,t,1.25,1.9,4.0,"rect")  # inferred rhythm
    for t in (0.16,0.38,0.58): s.win(E,t,1.25,1.9,4.0,"rect")
    s.win(E,0.86,1.15,1.15,3.6,"door")
    for t in (0.25,0.5,0.75):  # basement windows (inferred)
        s.win(E,t,0.9,0.35,1.0,"rect"); s.win(W,t,0.9,0.35,1.0,"rect")
    s.steps(((7.3,5.6),(7.3,7.6)),0.5,w=1.8,top=1.15,n=4)
    # dark simple metal railing (photo), not white
    s.box(7.2,7.3,4.65,8.55,1.97,2.05,"accent"); s.box(5.65,7.3,8.45,8.55,1.97,2.05,"accent")
    s.box(7.2,7.3,4.65,8.55,1.55,1.61,"accent")
    for i in range(7):
        y=4.75+i*0.62; s.box(7.21,7.29,y,y+0.07,1.15,2.05,"accent")
    for i in range(3):
        x=5.85+i*0.62; s.box(x,x+0.07,8.46,8.54,1.15,2.05,"accent")
    s.band(-5.6,5.6,-9.41,9.41,0,1.15,mat="roof",off=0.07)       # grey concrete basement
    s.band(-5.6,5.6,-9.41,9.41,1.15,1.42,mat="trim",off=0.12)    # projecting water table
    s.band(-5.6,5.6,-9.41,9.41,EAVE-0.22,EAVE,mat="trim",off=0.1)
    for u,v in ((-5.6,-9.41),(5.6,-9.41),(5.6,9.41),(-5.6,9.41)):
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,1.15,EAVE,"trim")
    for i in range(12):  # exposed rafter tails under side eaves
        y=-8.55+i*1.55
        s.box(5.55,6.28,y,y+0.15,EAVE-0.24,EAVE-0.04,"trim")
        s.box(-6.28,-5.55,y,y+0.15,EAVE-0.24,EAVE-0.04,"trim")
    for sgn in (1,-1):  # gable knee braces at both ends, legible scale
        for cx in (-4.95,4.95):
            y0,y1=(9.41,10.02) if sgn>0 else (-10.02,-9.41)
            s.box(cx-0.11,cx+0.11,y0,y1,EAVE-0.72,EAVE+0.02,"trim")
    return s

SPEC5=ModelSpec(REF,NAME,GERS,WALL,[0.56,0.57,0.58,1],ACCENT,TEXTURE,EAVE,7.6,
 "Stage-5 fix: eave 4.4 m / ridge 7.6 m photo-estimated; 8.1 m was chimney-top and the unevidenced chimney is removed, so total = ridge; held pending re-judge.")

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); held pending independent judge.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import json, shutil
    # Stages 1-3 are frozen (judged); no-arg run writes stage 5 = candidate.
    print(write_model(SPEC5,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":None,
                "heldReason":'pending-rejudge after stage-5 fix (judge 2.90 HELD); provisional: nomination not posted online, form from Alliance for Historic Wyoming 2024 photo + listing notices; side/rear bays inferred'}))
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim": m["pbrMetallicRoughness"]["baseColorFactor"]=[0.94,0.93,0.90,1]
    p.write_text(json.dumps(d,separators=(",",":")))
    shutil.copyfile(p,HERE/"rounds"/"stage-5.gltf")
