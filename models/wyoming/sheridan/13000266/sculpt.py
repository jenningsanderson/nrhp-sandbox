#!/usr/bin/env python3
"""St. Peter's Episcopal Church, 1 S Tschirgi St, Sheridan (13000266).

Stage 5 fix round (HELD stage 3, mean 3.10, wrong-shape/merged).
Evidence (NPS Text Sec.7 + photos in Text PDF viewed: west front/tower,
chapel/hall entry, parish hall west/south; Photos PDF not digitized):
1912 Gothic Revival brick church ~37x100 ft, 25 ft high, NW tower
22x22 ft rising 75 ft, stone coping/battlements, engaged buttresses,
arched west entry with concrete stairs, central pilaster, paired arched
second-floor windows and arched louvers either side of pilaster, lancet/
stained-glass windows with brick voussoirs/hood moldings, four large
north stained-glass units between buttresses, east transept + parapet
gable with stone cross and large arched window, sandstone foundation,
white membrane roof, 1981 north ramp to tower east-face entry; 1958
one-story chapel (west arched entry, brick cross above, flanking
casements, south five bays with paired casements, parapet/stone coping)
and two-story parish hall (seven bays E/W separated by engaged
buttresses, paired windows both floors, basement glass-block pairs,
parapet coping, south single window), 45-degree entry bay between
chapel south elevation and hall west elevation with arched double doors.
Match: named candidate 7888f1d5 v2, point-in-footprint, name-sim 1.00,
881 m2 merged church+chapel+parish hall. footprintProblem: merged
complex footprint; zone boundaries inferred from outline steps + Sec.7
(1912 church north, chapel SW, hall SE) and remain unverified - no site
plan in cached nomination. Stage 5 clips all foundation/parapet boxes
inside the stepped outline (stage-3 rectangular slabs overshot it),
adds the 45-degree entry bay, and strengthens tower/nave/chapel/hall
openings per Sec.7. Overture height 6.04 m understates 75-ft tower;
documented heights used. Anchor = footprint ring vertex-mean, never
NRHP point. No arguments; builds stage 5 exactly. No photo textures."""
FOOTPRINTS=[{'gersId':'7888f1d5-3ac2-4409-a4fe-d4cd926c1dbc','version':2,'outline':[[-106.9582622,44.7971985],[-106.9583391,44.7971977],[-106.9583379,44.797137],[-106.9582741,44.7971376],[-106.958271,44.7969826],[-106.9580561,44.7969848],[-106.9580513,44.7967459],[-106.9578923,44.7967475],[-106.9579003,44.7971404],[-106.9582609,44.7971367],[-106.9582622,44.7971985]]}]
import sys
from pathlib import Path
REF="13000266"; NAME="St. Peter's Episcopal Church"; GERS="7888f1d5-3ac2-4409-a4fe-d4cd926c1dbc"
EAVE=7.6; TOTAL=22.9
WALL=[0.55,0.32,0.24,1]; ROOF=[0.78,0.76,0.72,1]; ACCENT=[0.25,0.32,0.45,1]; TEXTURE="brick"
ANCHOR=(-106.95816452,44.79704087)
WKB="0103000000010000000b0000008d7ffa2a54bd5ac0cbf5b6990a664640993e856d55bd5ac024f900930a6646401cc17c6855bd5ac03db7d09508664640a506e45c54bd5ac0ba34d99a08664640226de34f54bd5ac0933d9d8603664640ee4e88ca50bd5ac05db4119903664640fa5866b650bd5ac06ddc07c5fb654640c665811b4ebd5ac0bbd573d2fb65464008550f3d4ebd5ac0022956b20866464046a2862554bd5ac07f784c93086646408d7ffa2a54bd5ac0cbf5b6990a664640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR); T,_th=uv_transform(0)
# Footprint u -13.8..21.5, v -32.6..17.4, stepped: tower NW u -13.7..-7
# v 10.6..17.35; nave u -7..20.9 v 6..17.35; chapel u -8.4..8.6
# v -6.2..6; hall u 8.6..21.4 v -32.5..6. Every box is clipped inside
# its zone/outline; only evidenced steps/ramp/eaves project.
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(3,-7)
    # Massing with inset foundations and parapets (no overshoot slabs).
    s.walls(-13.7,-7.0,10.6,17.35,0,21.6)                 # NW tower, 75 ft
    s.box(-13.72,-6.98,10.58,17.37,21.6,22.2,"wall")      # battlement base
    s.band(-13.7,-7.0,10.6,17.35,21.3,21.6,mat="trim",off=0.05)  # stone coping
    s.walls(-7.0,20.9,6.0,17.35,0,7.6)                    # 1912 nave
    s.roof_gable(-7.0,20.9,6.0,17.35,7.6,11.2,axis="u",over=0.3,mat="roof",gable="wall")
    s.box(-6.9,20.8,11.45,11.9,11.2,11.38,"trim")         # ridge cap
    s.walls(-8.4,8.6,-6.2,6.0,0,4.2)                      # 1958 chapel
    s.box(-8.42,8.62,-6.22,6.02,4.2,4.55,"roof")
    s.band(-8.4,8.6,-6.2,6.0,4.2,4.55,mat="trim",off=0.04)
    s.walls(8.6,21.4,-32.5,6.0,0,7.4)                     # 1958 parish hall
    s.box(8.58,21.42,-32.52,6.02,7.4,7.85,"roof")
    s.band(8.6,21.4,-32.5,6.0,7.4,7.85,mat="trim",off=0.04)
    for u0,u1,v0,v1 in ((-13.68,-7.02,10.62,17.33),(-6.98,20.88,6.02,17.33),
                        (-8.38,8.58,-6.18,5.98),(8.62,21.38,-32.48,5.98)):
        s.box(u0,u1,v0,v1,0,0.75,"trim")                  # clipped foundations
    # 45-degree entry bay at chapel SE / hall west junction (Sec.7).
    s.prism([(8.6,-6.2),(12.1,-6.2),(8.6,-2.7)],0,4.85,mat="wall",cap="roof")
    s.win(((8.6,-2.7),(12.1,-6.2)),0.5,1.7,0.35,3.5,"gothic")
    # Tower: corner buttresses flush, central pilasters W/N, battlements.
    for u0,u1,v0,v1 in ((-13.72,-12.85,16.5,17.37),(-7.85,-6.98,16.5,17.37),
                        (-13.72,-12.85,10.58,11.45)):
        s.box(u0,u1,v0,v1,0,12.0,"wall"); s.box(u0,u1,v0,v1,12.0,17.0,"wall")
    s.box(-13.78,-13.68,13.72,14.22,4.6,21.6,"wall")      # west pilaster
    s.box(-10.6,-10.1,17.33,17.43,4.6,21.6,"wall")        # north pilaster
    for i in range(4):
        u=-13.65+i*1.72; s.box(u,u+0.9,16.75,17.4,22.2,22.9,"wall")
        s.box(u,u+0.9,10.55,11.2,22.2,22.9,"wall")
        v=10.65+i*1.72; s.box(-13.75,-13.1,v,v+0.9,22.2,22.9,"wall")
        s.box(-7.6,-6.95,v,v+0.9,22.2,22.9,"wall")
    # Tower west: arched entry, paired windows/louvers either side pilaster.
    s.win(((-13.7,17.35),(-13.7,10.6)),0.5,2.2,0.85,4.35,"gothic")
    s.steps(((-13.7,17.35),(-13.7,10.6)),0.5,w=3.0,top=0.9,n=5)
    for vc in (12.15,15.8):
        s.win(((-13.7,vc-0.9),(-13.7,vc+0.9)),0.5,0.95,7.6,10.6,"gothic")
        s.win(((-13.7,vc-0.9),(-13.7,vc+0.9)),0.5,0.95,16.6,20.1,"gothic",mat="trim")
    # Tower north: two small arched first-floor, paired upper/louvers.
    for uc in (-12.05,-8.65):
        s.win(((uc-0.85,17.35),(uc+0.85,17.35)),0.5,0.95,1.9,4.5,"gothic")
        s.win(((uc-0.85,17.35),(uc+0.85,17.35)),0.5,0.95,7.6,10.6,"gothic")
        s.win(((uc-0.85,17.35),(uc+0.85,17.35)),0.5,0.95,16.6,20.1,"gothic",mat="trim")
    # North ramp to tower east-face entry (evidenced projection, slim).
    s.box(-7.0,3.5,17.35,18.35,0,0.5,"trim")
    s.rail(((-7.0,18.3),(3.5,18.3)),0.5,1.35,n=12)
    s.win(((-7.0,13.2),(-7.0,15.2)),0.5,1.05,0.55,3.1,"door")
    # Nave north: four large stained units between engaged buttresses,
    # east transept small pair + large unit, foundation windows.
    for uc in (-3.2,3.4,10.0,15.6):
        s.win(((uc-1.6,17.35),(uc+1.6,17.35)),0.5,2.75,2.15,6.85,"gothic")
    for u in (-6.6,0.1,6.7,13.0,18.4,20.75):
        s.box(u-0.42,u+0.42,16.85,17.38,0,6.5,"wall")
    s.win(((18.6,17.35),(20.8,17.35)),0.5,1.7,4.6,7.3,"gothic")
    for uc in (19.15,20.25):
        s.win(((uc-0.5,17.35),(uc+0.5,17.35)),0.5,0.75,1.7,3.9,"gothic")
    for uc in (-3.2,3.4,10.0,15.6):
        s.win(((uc-0.9,17.35),(uc+0.9,17.35)),0.5,1.5,0.18,0.72)
    # Nave west front (south of tower): paired arched lower, lancets upper.
    for vc in (7.6,9.3,11.0,12.7,14.4,16.1):
        s.win(((-7.0,vc-0.65),(-7.0,vc+0.65)),0.5,0.85,1.6,4.1,"gothic")
    for vc in (8.6,11.65,14.7):
        s.win(((-7.0,vc-0.9),(-7.0,vc+0.9)),0.5,1.15,4.9,7.3,"gothic")
    # East gable: parapet coping steps, large arched + small pair, cross.
    s.win(((20.9,6.0),(20.9,17.35)),0.5,3.0,3.9,8.9,"gothic")
    for vc in (8.3,15.0):
        s.win(((20.9,vc-0.8),(20.9,vc+0.8)),0.5,1.05,1.6,4.1,"gothic")
    for i in range(4):
        v0=6.0+i*1.42; s.box(20.82,21.02,v0,v0+1.45,7.6+i*0.9,7.95+i*0.9,"trim")
        v1=17.35-(i+1)*1.42; s.box(20.82,21.02,v1,v1+1.45,7.6+i*0.9,7.95+i*0.9,"trim")
    s.box(20.72,21.02,11.5,11.82,11.2,12.85,"trim")
    s.box(20.72,21.02,11.02,12.3,12.05,12.38,"trim")
    s.band(-7.0,20.9,6.0,17.35,7.25,7.6,mat="trim",off=0.05)  # eave rowlock band
    # Chapel west entry + brick cross + flanking casements; south bays.
    s.win(((-8.4,6.0),(-8.4,-6.2)),0.5,1.65,0.35,3.45,"gothic")
    s.box(-8.52,-8.4,-0.22,0.02,3.62,4.18,"accent")
    s.box(-8.52,-8.4,-0.42,0.22,3.82,4.0,"accent")
    for vc in (3.6,-3.8):
        s.win(((-8.4,vc-0.8),(-8.4,vc+0.8)),0.5,1.05,1.35,3.35,"gothic")
    s.steps(((-8.4,6.0),(-8.4,-6.2)),0.5,w=2.4,top=0.4,n=3)
    for i in range(5):                                    # south five bays
        uc=-6.7+i*3.4
        s.box(uc-1.95,uc-1.25,-6.24,-5.75,0,2.9,"wall")   # engaged buttress
        if i>0:
            for du in (-0.62,0.62):
                s.win(((uc+du-0.55,-6.2),(uc+du+0.55,-6.2)),0.5,0.82,1.35,3.35,"gothic")
    s.band(-8.4,8.6,-6.2,6.0,1.05,1.28,mat="accent",off=0.05)  # soldier course
    # Parish hall: seven paired bays E/W, basement pairs, buttresses.
    for i in range(7):
        vc=-29.75+i*5.5
        for du in (-0.62,0.62):
            s.win(((21.4,vc+du-0.55),(21.4,vc+du+0.55)),0.5,0.85,1.55,3.55)
            s.win(((21.4,vc+du-0.55),(21.4,vc+du+0.55)),0.5,0.85,4.55,6.55)
            s.win(((21.4,vc+du-0.5),(21.4,vc+du+0.5)),0.5,0.72,0.16,0.68,mat="trim")
            if i<5:  # west bays north of chapel/45deg bay partly obstructed
                s.win(((8.6,vc+du-0.55),(8.6,vc+du+0.55)),0.5,0.85,1.55,3.55)
            s.win(((8.6,vc+du-0.55),(8.6,vc+du+0.55)),0.5,0.85,4.55,6.55)
        if i<6:
            vb=vc+2.75
            s.box(20.9,21.44,vb-0.4,vb+0.4,0,5.1,"wall")
            s.box(8.56,9.1,vb-0.4,vb+0.4,0,5.1,"wall")
    s.band(8.6,21.4,-32.5,6.0,6.85,7.12,mat="accent",off=0.05)  # rowlock course
    s.win(((13.2,-32.5),(14.8,-32.5)),0.5,1.15,4.55,6.55)       # south window
    s.win(((8.6,-31.3),(8.6,-29.7)),0.5,1.1,0.35,2.9,"door")    # SW door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Brick walls, white membrane roofs/parapets, blue-grey stained glass, stone coping/trim/foundation. Nave eave 7.6 m ridge 11.2 m, tower 22.9 m (75 ft).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
      extras={"held":True,"heldReason":"HELD stage3 mean 3.10; stage5 PENDING-REJUDGE; merged footprint zones inferred, foundations clipped, 45deg entry bay added; see README"}))
