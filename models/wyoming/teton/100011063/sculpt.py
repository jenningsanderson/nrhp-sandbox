#!/usr/bin/env python3
"""Coe Cabin, 85 S King St, Jackson (100011063). NPS Text/Photos not digitized (pdfhost 500/placeholder 2026-12-31; substitute sources): c.1915 single-story log cabin, wide log building, white-trimmed windows, shingled roof, small gabled entrance at centre; rehabilitated original 2,100 sq ft log cabin (logs dismantled/reassembled, new foundation/roof/windows) plus 600 sq ft modern addition with rooftop dining deck (Dubbe Moulder Architects). Footprint 230.1 m2 L: main cabin N block + south modern addition merged. footprintProblem merged-with-noncontributing. Stage-5 fix (judge mean 2.60): modern addition differentiated in pale cladding/glazing so log cabin is primary, centred enlarged gabled entrance with stoop, lighter log/stronger coursing/white trim/stone foundation. Pending re-judge; still substitute-source, not photo-reviewed."""
FOOTPRINTS=[
 {'gersId': 'e9a97d7c-5e11-419d-b756-dbcccd1570b3', 'version': 1, 'outline': [[-110.760788, 43.4787963], [-110.760943, 43.4787961], [-110.760943, 43.4786836], [-110.760888, 43.4786837], [-110.760888, 43.4786032], [-110.760788, 43.4786033], [-110.760788, 43.4787963]]},
]
import math, sys
from pathlib import Path
REF="100011063"; NAME="Coe Cabin"
GERS="e9a97d7c-5e11-419d-b756-dbcccd1570b3"
ANG=0; EAVE=3.2; TOTAL=5.6
WALL=[0.56, 0.41, 0.27, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-110.760873, 43.478694366666666)
WKB="010300000001000000070000001dcc26c0b0b05bc010f9783249bd4540b0c7444ab3b05bc0e679cb3049bd4540b0c7444ab3b05bc0d690138145bd4540cefa9463b2b05bc06b50ea8145bd4540cefa9463b2b05bc067e1a1de42bd45401dcc26c0b0b05bc0fca078df42bd45401dcc26c0b0b05bc010f9783249bd4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Local m about anchor: main log cabin x -5.65..6.87, y -1.19..11.27
# (12.5x12.5 m, King St east facade); modern addition x -1.21..6.87,
# y -10.08..-1.19 (south, flat roof + rooftop deck).
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism(PTS,0,3.2,mat="wall")                            # log cabin + addition outline
    s.roof_gable(-5.65,6.87,-1.19,11.27,3.2,5.6,axis="v",over=0.55)
    # Stage-5: non-contributing addition in pale modern cladding (trim)
    # over the log prism, so the historic cabin reads as primary mass.
    for a,b in (((-1.21,-10.08),(6.87,-10.08)),((6.87,-10.08),(6.87,-1.19)),
                ((-1.21,-1.19),(-1.21,-10.08))): s.seg(a,b,0,3.2,"trim",off=0.07)
    s.box(-1.35,7.0,-10.22,-1.05,3.2,3.45,"roof")            # addition flat roof/deck
    s.box(-1.0,6.65,-9.85,-1.45,3.45,3.52,"trim")            # rooftop deck boards
    # Enlarged gabled entrance centred on cabin east front (y=5.04 centre)
    s.roof_gable(6.8,8.75,3.35,6.75,2.65,3.85,axis="u",over=0.3)
    s.box(6.8,8.7,3.45,6.65,0,0.32,"trim")                   # entrance stoop
    E=((6.87,-1.19),(6.87,11.27)); N=((6.87,11.27),(-5.65,11.27))
    W=((-5.65,11.27),(-5.65,-1.19)); EA=((6.87,-10.08),(6.87,-1.19))
    SA=((-1.21,-10.08),(6.87,-10.08))
    s.win(E,0.5,1.45,0.1,2.55,"door")
    for t in (0.13,0.29,0.71,0.88): s.win(E,t,1.45,0.85,2.45,"rect")  # white-trimmed windows, enlarged stage-5
    for t in (0.25,0.5,0.75): s.win(N,t,1.35,0.85,2.45,"rect")
    s.win(N,0.5,0.85,3.7,4.9,"rect")                                # north gable window
    for t in (0.2,0.45,0.7,0.9): s.win(W,t,1.3,0.85,2.4,"rect")
    for t in (0.28,0.6,0.88): s.win(EA,t,2.0,0.55,2.75,"rect")      # addition modern glazing
    s.win(SA,0.42,2.6,0.55,2.75,"rect"); s.win(SA,0.82,1.15,0.1,2.55,"door")
    s.steps(((8.7,3.45),(8.7,6.65)),0.5,w=2.2,top=0.32,n=2)
    for h in (0.6,1.15,1.7,2.25,2.8):                               # log coursing, stronger
        s.band(-5.65,6.87,-1.19,11.27,h,h+0.16,mat="trim",off=0.06)
    for (u,v) in ((-5.65,-1.19),(-5.65,11.27),(6.87,11.27)):         # log corner posts
        s.column(u,v,0,3.2,r=0.2,mat="wall")
    s.band(-5.65,6.87,-1.19,11.27,0,0.45,mat="trim",off=0.09)       # stone foundation
    for u in range(-5,7,2):                                          # foundation stone joints
        s.box(u-0.04,u+0.04,11.27,11.42,0.03,0.42,"roof")
    s.band(-1.21,6.87,-10.08,-1.19,2.9,3.2,mat="roof",off=0.08)     # modern addition fascia
    for v in (-8.5,-6.0,-3.5):                                       # modern panel joints, E
        s.box(6.87,7.0,v-0.04,v+0.04,0.1,2.9,"roof")
    for v in (3.65,6.45): s.column(8.5,v,0.32,2.65,r=0.19,mat="wall")  # log entrance posts
    s.rail(((6.7,-9.9),(6.7,-1.4)),3.52,4.4,n=13)                  # rooftop deck rail
    s.rail(((-1.0,-9.9),(6.7,-9.9)),3.52,4.4,n=11)
    for v in (-8.5,-6.0,-3.5): s.column(6.7,v,3.52,4.4,r=0.06,mat="trim")
    s.chimney(0.6,5.0,4.4,6.35,w=0.95,mat="trim")
    s.box(6.87,7.02,7.6,10.2,2.55,3.0,"trim")                        # sign band zone, E
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,"clapboard",3.2,5.6,
 "Heights estimated single-story log cabin; modern addition differentiated pale + rooftop deck; stage-5 pending re-judge (judge mean 2.60), substitute sources.", photo_credit="Substitute sources (NPS nomination not digitized)")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"status":"pending-rejudge","footprintProblem":"merged-with-noncontributing",
                "heldReason":"pending-rejudge after stage-5 fix (judge mean 2.60); NPS nomination not digitized, substitute sources; modern addition merged in footprint, differentiated pale; anchor unverified"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
