#!/usr/bin/env python3
"""Union Pacific Railroad Depot, N Front and Fourth Sts, Rawlins (93000883).
Evidence: NPS Section 7 continuation + Photos in shared Wyoming cache
2026-12-30 (NW front, main entrance, stepped-gable detail, track side,
east end). One-story red battered-brick Richardsonian Romanesque depot,
1901 original 74x28 ft, west baggage/telegraph extension, east Eating
House joined by 16 ft concourse; granite foundation painted white,
stone belt course/sills/lintels, 1/1 sash with transoms, hip roof with
flared eaves ~6 ft on wooden brackets (asphalt shingles ex-slate),
central north entrance under round stone arch with square pavilion-
roofed tower, finial, 3 round-head upper windows, 16 ft squared bays
either side, track-side telegraph bay rising above roof with dual
gables, Eating House stepped brick kitchen gable with central chimney
and round false window, circular east bay.
Match: top candidate d06e5a39 v2 named 'Union Pacific Railroad Depot',
4.2 m, 704.5 m2, score 60.8, name-sim 1.00; 70x9.5 m outline = whole
complex incl flared eaves, north bay/tower notches track the plan.
footprintProblem: none. Frame u east-northeast along depot / v north
(front v>0, track v<0); origin footprint ring vertex-mean, never NRHP
point. No args; candidate = stage 5 (stage-3 judge fix round),
rounds/stage-1..3 retained, stage-5 copy written. No generic
generator, no photo textures, no Mapillary. Pending re-judge."""
FOOTPRINTS=[{'gersId': 'd06e5a39-dd56-40cf-a6fe-037f888e90fc', 'version': 2, 'outline': [[-107.2388787, 41.786819], [-107.2388455, 41.7867371], [-107.238034, 41.7869201], [-107.2380672, 41.787002], [-107.2384107, 41.7869245], [-107.2384175, 41.7869414], [-107.2385006, 41.7869226], [-107.2384937, 41.7869058], [-107.2385036, 41.7869036], [-107.2385103, 41.78692], [-107.2385293, 41.7869157], [-107.2385734, 41.7869058], [-107.2385667, 41.7868893], [-107.2385817, 41.786886], [-107.238588, 41.7869016], [-107.2386535, 41.7868868], [-107.2386471, 41.7868712], [-107.2388787, 41.786819]]}]
REF="93000883"
GERS="d06e5a39-dd56-40cf-a6fe-037f888e90fc"
ANCHOR=(-107.2385177, 41.7868972)
WKB="01030000000100000012000000810de3c949cf5ac08b6f287cb6e44440fed2a23e49cf5ac0638621cdb3e444408255f5f23bcf5ac054083fccb9e444400590357e3ccf5ac07cf1457bbce444400ee1f31e42cf5ac0e8f527f1b9e44440d252793b42cf5ac02a6fec7ebae44440e344059843cf5ac0dcbd37e1b9e444405573147b43cf5ac030044a54b9e444409c7e9aa443cf5ac0668dd541b9e444409690b4c043cf5ac0bf4868cbb9e44440d1a8651044cf5ac0bf1a56a7b9e4444084ac5dc944cf5ac030044a54b9e444408a9a43ad44cf5ac04289e0c9b8e4444024bb2dec44cf5ac013d731aeb8e44440f44d9a0645cf5ac0c5950e31b9e44440dc64541946cf5ac0b9d3e7b4b8e4444041727cfe45cf5ac007150b32b8e44440810de3c949cf5ac08b6f287cb6e44440"
NAME="Union Pacific Railroad Depot"; ANG=17; EAVE=4.9; TOTAL=11.4
WALL=[0.52,0.26,0.20,1]; ROOF=[0.30,0.28,0.27,1]; ACCENT=[0.17,0.20,0.24,1]; TEXTURE="brick"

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

def build(stage=5):
    fix=stage>=5  # stage-5 judge fix; stages 1-3 values retained below
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(4,-3.5)
    # 1 massing. Stage 5 (judge fix 1): four ranges differentiated in
    # eave/ridge height so roofs no longer merge into one plane, and
    # overhang pulled 1.55 -> 0.65 m so roof width = 9.5 m footprint
    # width (8.2 m walls + 2x0.65). Concourse recessed + lowered.
    if fix:
        ranges=((-30.5,-11,4.35,6.55,-7.8,0.4),   # west baggage ext.
                (-11,11,EAVE,7.55,-7.8,0.4),      # original depot
                (11,16,3.9,5.35,-6.9,-0.6),       # recessed concourse
                (16,38.5,4.65,7.15,-7.8,0.4))     # Eating House
        over=0.65
    else:
        ranges=tuple((u0,u1,ev,top,-7.8,0.4) for u0,u1,ev,top in
                     ((-30.5,-11,4.55,7.0),(-11,11,EAVE,7.6),
                      (11,16,4.3,6.2),(16,38.5,4.7,7.3)))
        over=1.55
    for u0,u1,ev,top,v0,v1 in ranges:
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,ev,mat="wall")
        s.roof_hip(u0,u1,v0,v1,ev,top,3.4,over=over)
    # squared bays either side of tower (strengthened at stage 5)
    bw=2.35 if fix else 2.15
    for u0,u1 in ((-10.4,-5.6),(5.6,10.4)):
        s.prism([(u0,0.4),(u1,0.4),(u1,bw),(u0,bw)],0,4.7 if fix else 4.55,mat="wall")
        s.roof_hip(u0,u1,0.4,bw,4.7 if fix else 4.55,6.35 if fix else 6.1,1.6,over=0.45 if fix else 0.7)
    if fix:
        # Enlarged entrance tower standing clear of ridge (fix 2):
        # wider/taller shaft, bigger pyramid cap, taller finial.
        s.prism([(-2.7,0.4),(2.7,0.4),(2.7,2.75),(-2.7,2.75)],0,9.15,mat="wall")
        s.pyramid(0,1.55,3.35,1.85,9.15,10.75,mat="roof")
        s.cone(0,1.55,0.20,10.75,11.4,mat="trim",seg=8)
        s.box(-2.85,2.85,2.45,2.9,8.75,9.15,"trim")  # stone sill/bar band
    else:
        s.prism([(-2.3,0.4),(2.3,0.4),(2.3,2.3),(-2.3,2.3)],0,8.3,mat="wall")
        s.pyramid(0,1.35,2.9,1.55,8.3,10.1,mat="roof")
        s.cone(0,1.35,0.16,10.1,10.6,mat="trim",seg=8)
    # track-side telegraph bay, dual-gable read kept
    s.prism([(-2.2,-9.15),(2.2,-9.15),(2.2,-7.8),(-2.2,-7.8)],0,7.9,mat="wall")
    s.roof_gable(-2.2,2.2,-9.15,-7.8,7.9,8.9,axis="v",over=0.45)
    # stepped kitchen gable on Eating House north face; stage 5 taller/
    # wider to photo prominence (fix 2), chimney clear above it
    steps=((8.4,6.4),(6.6,7.5),(4.8,8.6),(3.0,9.7)) if fix else \
          ((7.2,6.0),(5.6,6.9),(4.0,7.8),(2.4,8.7))
    for w,h in steps:
        s.box(24-w/2,24+w/2,0.35,1.05 if fix else 0.95,4.4,h,"wall")
        if fix:  # pale stone coping on each step shoulder
            s.box(24-w/2-0.12,24-w/2+0.35,0.3,1.1,h-0.18,h,"trim")
            s.box(24+w/2-0.35,24+w/2+0.12,0.3,1.1,h-0.18,h,"trim")
    s.chimney(24,0.7,9.2 if fix else 8.2,10.8 if fix else 9.7,w=1.05 if fix else 0.95,mat="wall")
    s.cyl(38.5,-3.7,1.55,0,4.7,mat="wall",seg=14)
    if fix:
        # readable concourse arcade (fix 3): columns on the north line
        # in front of the recessed concourse wall, under its low roof
        for u in (11.4,13.5,15.6):
            s.column(u,0.25,0,3.9,r=0.16,mat="trim")
        s.box(11,16,0.05,0.45,3.62,3.9,"trim")
    if stage<2: return s
    # 2 openings: north front rhythm, tower arch + round-head windows,
    # bay triple windows, track side doors/windows, Eating House.
    # Stage 5 tower/bay/concourse openings follow enlarged geometry;
    # baggage sliding door + Eating House arch checked vs Section 7.
    tv=2.75 if fix else 2.3
    s.win(((-1.35,tv),(1.35,tv)),0.5,2.45 if fix else 2.1,0.25,4.3 if fix else 3.9,"arch")
    for u in ((-1.5,0,1.5) if fix else (-1.25,0,1.25)):
        s.win(((u-0.38,tv),(u+0.38,tv)),0.5,0.7 if fix else 0.62,
              6.4 if fix else 5.9,8.45 if fix else 7.7,"arch")
    for u in ((-2.7,2.7) if fix else (-2.3,2.3)):
        s.win(((u,1.15 if fix else 0.95),(u,2.0 if fix else 1.75)),0.5,0.78 if fix else 0.72,
              6.4 if fix else 5.9,8.45 if fix else 7.7,"arch")
        s.win(((u,1.0 if fix else 0.85),(u,1.9 if fix else 1.65)),0.5,0.78 if fix else 0.72,1.5,3.3,"rect")
    for c in (-8,8):
        for du in (-1.55,0,1.55):
            s.win(((c+du-0.5,bw),(c+du+0.5,bw)),0.5,0.95,1.35,3.95 if fix else 3.85,"rect")
    for u in (-27,-23.5,-19,-15.5,19,29.5,33,36):
        s.win(((u-0.52,0.4),(u+0.52,0.4)),0.5,1.0,1.35,3.85,"rect")
    if fix:
        # concourse arcade arches on recessed wall
        for u in (12.45,14.55):
            s.win(((u-0.7,-0.6),(u+0.7,-0.6)),0.5,1.3,0.25,3.35,"arch")
        # wide baggage sliding door, west range north face
        s.win(((-26.6,0.4),(-23.8,0.4)),0.5,2.6,0.25,3.7,"door")
    else:
        s.win(((12.98,0.4),(14.02,0.4)),0.5,1.0,1.35,3.85,"rect")
    for u in (-13.8,21.5,31.2) if fix else (-25.2,-13.8,21.5,31.2):
        s.win(((u-0.75,0.4),(u+0.75,0.4)),0.5,1.45,0.3,3.6,"door")
    if fix:  # Eating House arched entrance beside stepped gable
        s.win(((17.3,0.4),(19.1,0.4)),0.5,1.65,0.25,3.8,"arch")
    gv=1.05 if fix else 0.95
    for u in (22.6,25.4):
        s.win(((u-0.55,gv),(u+0.55,gv)),0.5,1.05,1.5,3.9,"arch")
    s.win(((23.35,gv),(24.65,gv)),0.5,1.2 if fix else 1.0,5.6 if fix else 5.0,6.8 if fix else 6.0,"disc")
    # track (south) side
    for u in (-27,-19,-8.5,-5,5,8.5,18.5,21,29,32,35.5):
        s.win(((u-0.52,-7.8),(u+0.52,-7.8)),0.5,1.0,1.35,3.85,"rect")
    for u in (-23,-14,24,30.5) if fix else (-23,-14,13.5,24,30.5):
        s.win(((u-0.8,-7.8),(u+0.8,-7.8)),0.5,1.55,0.3,3.6,"door")
    if fix:  # concourse track-side arches on recessed wall
        for u in (12.45,14.55):
            s.win(((u-0.65,-6.9),(u+0.65,-6.9)),0.5,1.2,0.25,3.3,"arch")
    s.win(((-0.55,-9.15),(0.55,-9.15)),0.5,1.05,1.5,3.7,"rect")
    for u in (-1.35,0,1.35):
        s.win(((u-0.32,-9.15),(u+0.32,-9.15)),0.5,0.58,5.7,7.3,"arch")
    for u in (-30.5,38.5):
        s.win(((u,-4.25),(u,-3.15)),0.5,1.05,1.5,3.7,"rect")
    if stage<3: return s
    # 3 materials: granite foundation + stone belt course, visible eave
    # brackets under flared eaves, tower corner piers, steps
    s.band(-30.5,38.5,-7.8,0.4,0,0.95,mat="trim",off=0.1)
    s.band(-30.5,38.5,-7.8,0.4,1.15,1.38,mat="trim",off=0.11)
    if fix:
        # brackets tight under each range eave, inside footprint width
        s.brackets(((-30,-8.28),(10.5,-8.28)),4.72,n=30)
        s.brackets(((16.5,-8.28),(38,-8.28)),4.5,n=16)
        s.brackets(((38,0.88),(-30,0.88)),4.72,n=46)
        s.brackets(((15.8,-0.15),(11.2,-0.15)),3.75,n=4)
    else:
        s.brackets(((-30,-6.35),(38,-6.35)),4.75,n=34)
        s.brackets(((38,1.85),(-30,1.85)),4.75,n=34)
    for u in ((-2.85,2.85) if fix else (-2.45,2.45)):
        s.box(u-0.3,u+0.3,2.3 if fix else 1.95,2.95 if fix else 2.55,0,5.6 if fix else 5.2,"trim")
    s.steps(((-1.7,tv),(1.7,tv)),0.5,w=3.4 if fix else 3.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "One-story depot 132x28 ft original+extensions; eave 4.9 m, hip ridge 7.55 m, enlarged tower finial 11.4 m from photos (see README).")

if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    # stages 1-3 retained as judged; candidate = stage-5 fix round
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,extras={"held":True,"heldReason":"pending-rejudge after stage-5 fix; footprint none"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
