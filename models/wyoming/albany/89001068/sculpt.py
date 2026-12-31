#!/usr/bin/env python3
"""Brooklyn Lodge (Brooklyn Lake Lodge), WY 130 W of Centennial (89001068).
Evidence read/seen: NPS nomination Section 7 + Photos from shared Wyoming
NPS cache 2026-12-30 (S+E elevations with porch, rear kitchen addition,
west/rear stone chimney, north rear elevation). 1922-23 log lodge, two
wings each 20x40 ft in an L plan, wooden porch along both axes of the
inside of the L on the south, log piers + stacked-rock foundation, cross
gables, weathered asphalt shingles, two exterior native-stone chimneys
(north and west), square-cut vertical corner logs, grout chinking,
horizontally sliding 4-pane windows in plain surrounds with fold-up
exterior shutters, symmetrically placed either side of doors/fireplace,
similar windows in dining/lobby end walls (east and south), 1947 kitchen
in the NW corner between wings (tar-paper walls, asphalt shingle roof,
windows west+north, exterior door NW corner of north wall).
Match: top candidate e0e0a7bf v1 named 'Brooklyn Lake Lodge', 28.0 m from
NRHP point, 304.4 m2, score 33.2 (Overture 2026-12-16.0, OSM).
footprintProblem: too-big (single value) -- outline 23.0x20.7 m / 304 m2
vs documented L of two 6.1x12.2 m wings (~112 m2 + porch/kitchen);
identity firm by name, model follows the outline's L extent with
documented ~6.5 m wing widths and the porch recessed inside the L.
Frame u east, v north; origin = footprint ring vertex-mean, never NRHP
point. No arguments; writes rounds/stage-1..3.gltf retained; candidate.gltf (= stage 5 fix). No generic generator, no photo textures, no Mapillary.
Pending-judge, publishable false."""
FOOTPRINTS=[{'gersId':'e0e0a7bf-22f2-439c-b237-09cddbd2e027','version':1,'outline':[[-106.2332663,41.355529],[-106.2332564,41.3556504],[-106.2334144,41.3556577],[-106.2334167,41.3556292],[-106.2335272,41.3556343],[-106.2335319,41.3555758],[-106.2334772,41.3555733],[-106.2334853,41.3554745],[-106.2334063,41.3554708],[-106.2334011,41.3555352],[-106.2332663,41.355529]]}]
import sys
from pathlib import Path
REF="89001068"; NAME="Brooklyn Lodge"
GERS="e0e0a7bf-22f2-439c-b237-09cddbd2e027"
ANG=0; EAVE=2.9; TOTAL=5.3
WALL=[0.46,0.33,0.22,1]; ROOF=[0.37,0.35,0.32,1]; ACCENT=[0.13,0.17,0.21,1]  # stage5: weathered asphalt/stone roof-mat vs log wall (clapboard texture carries WALL), dark glass accent
TEXTURE="clapboard"
ANCHOR=(-106.23341828,41.35557302)
WKB="0103000000010000000b0000009270c6d5ed8e5ac0c9e369f981ad44404b6540aced8e5ac09867caf385ad4440979af342f08e5ac00909073186ad4440c735994cf08e5ac057c0f34185ad44407eae111cf28e5ac0fdeabb6c85ad4440a844c82ff28e5ac0e01f008283ad444025975a4af18e5ac0586a076d83ad444031e6536cf18e5ac0ee073c3080ad44408b4bfa20f08e5ac06b57321180ad44406dd62a0bf08e5ac0d5496c2d82ad44409270c6d5ed8e5ac0c9e369f981ad4440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Dining wing E-W north bar; lobby wing N-S west leg; kitchen NW segment.
DIN=(-5.5,13.0,2.5,9.0); LOB=(-5.5,1.0,-11.0,2.5); KIT=(-9.5,-5.5,2.8,9.3)
def build5(s):
    # Stage 5 (judge fix, HELD 2.70): documented plan inside too-big
    # outline. Two 20x40 ft (6.1x12.2 m) wings overlapping at NW corner
    # (dining E-W v2.7..8.8, lobby N-S u-5.5..0.6), NW corner/north and
    # west walls kept on outline; east end inset ~6.8 m and south end
    # inset ~7.9 m from outline tips (documented inset, not stretched).
    DIN5=(-5.5,6.7,2.7,8.8); LOB5=(-5.5,0.6,-3.4,8.8); KIT5=(-9.4,-5.5,2.3,8.8)
    for (u0,u1,v0,v1),ax in ((DIN5,"u"),(LOB5,"v")):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall")
        # Cross-gable roofs with outer gable only (inner ends merge in
        # the NW overlap; no spurious north/west gable triangles).
        from sculpt_lib import P as _P
        if ax=="u":
            vm=(v0+v1)/2
            s.B.roof_quad("roof",(s.T(u0-0.42,v0-0.42),EAVE),(s.T(u1+0.42,v0-0.42),EAVE),(s.T(u1+0.42,vm),4.55),(s.T(u0-0.42,vm),4.55))
            s.B.roof_quad("roof",(s.T(u1+0.42,v1+0.42),EAVE),(s.T(u0-0.42,v1+0.42),EAVE),(s.T(u0-0.42,vm),4.55),(s.T(u1+0.42,vm),4.55))
            s.B.g.triangle("wall",_P(s.T(u1,v0),EAVE),_P(s.T(u1,v1),EAVE),_P(s.T(u1,vm),4.55))
        else:
            um=(u0+u1)/2
            s.B.roof_quad("roof",(s.T(u1+0.42,v0-0.42),EAVE),(s.T(u1+0.42,v1+0.42),EAVE),(s.T(um,v1+0.42),4.55),(s.T(um,v0-0.42),4.55))
            s.B.roof_quad("roof",(s.T(u0-0.42,v1+0.42),EAVE),(s.T(u0-0.42,v0-0.42),EAVE),(s.T(um,v0-0.42),4.55),(s.T(um,v1+0.42),4.55))
            s.B.g.triangle("wall",_P(s.T(u0,v0),EAVE),_P(s.T(u1,v0),EAVE),_P(s.T(um,v0),4.55))
        s.band(u0,u1,v0,v1,0,0.45,mat="roof",off=0.12)  # stacked-rock skirt
        for h in (0.68,1.28,1.88,2.48):  # grout chinking, all walls
            s.band(u0,u1,v0,v1,h,h+0.07,mat="trim",off=0.055)
    # 1947 NW kitchen: tar-paper walls (roof mat), asphalt shed roof.
    s.prism([(KIT5[0],KIT5[2]),(KIT5[1],KIT5[2]),(KIT5[1],KIT5[3]),(KIT5[0],KIT5[3])],0,2.55,mat="roof")
    s.roof_shed_v(KIT5[0],KIT5[1],KIT5[2],KIT5[3],2.65,3.25,over=0.28)
    for h in (0.65,1.35,2.05):
        s.band(KIT5[0],KIT5[1],KIT5[2],KIT5[3],h,h+0.09,mat="accent",off=0.06)
    # Porch inside L: decks, distinct shed roofs, posts, trim fascia.
    s.box(0.6,6.7,0.8,2.7,0,0.24,"trim"); s.box(0.6,2.5,-3.4,0.8,0,0.24,"trim")
    s.roof_shed_v(0.5,6.8,0.65,2.85,2.28,2.86,over=0.18)
    s.roof_shed_u(0.45,2.65,-3.5,0.85,2.86,2.28,over=0.18)
    s.box(0.5,6.8,0.58,0.78,2.12,2.32,"trim"); s.box(2.48,2.68,-3.5,0.85,2.12,2.32,"trim")
    for u in (1.0,2.8,4.6,6.4): s.column(u,0.95,0.24,2.28,r=0.10,mat="trim")
    for v in (-3.1,-1.5,0.1): s.column(2.35,v,0.24,2.28,r=0.10,mat="trim")
    # Massive battered native-stone chimneys (roof-mat stone, trim coursing).
    def chimney_north(cu):
        s.box(cu-0.95,cu+0.95,8.65,9.85,0,1.15,"roof")
        s.box(cu-0.80,cu+0.80,8.72,9.68,1.15,3.15,"roof")
        s.box(cu-0.64,cu+0.64,8.78,9.52,3.15,4.95,"roof")
        s.box(cu-0.74,cu+0.74,8.70,9.62,4.95,5.18,"trim")
        s.box(cu-0.28,cu+0.28,8.95,9.35,5.18,5.30,"accent")
        for h,w,front in ((0.55,0.95,9.85),(1.85,0.80,9.68),(2.55,0.80,9.68),(3.85,0.64,9.52),(4.45,0.64,9.52)):
            s.box(cu-w,cu+w,front-0.04,front+0.05,h,h+0.07,"trim")
    def chimney_west(cv):
        s.box(-6.65,-5.35,cv-0.95,cv+0.95,0,1.15,"roof")
        s.box(-6.48,-5.42,cv-0.80,cv+0.80,1.15,3.15,"roof")
        s.box(-6.32,-5.48,cv-0.64,cv+0.64,3.15,4.95,"roof")
        s.box(-6.42,-5.40,cv-0.74,cv+0.74,4.95,5.18,"trim")
        s.box(-6.15,-5.75,cv-0.28,cv+0.28,5.18,5.30,"accent")
        for h,w,front in ((0.55,0.95,-6.65),(1.85,0.80,-6.48),(2.55,0.80,-6.48),(3.85,0.64,-6.32),(4.45,0.64,-6.32)):
            s.box(front-0.05,front+0.04,cv-w,cv+w,h,h+0.07,"trim")
    chimney_north(3.4); chimney_west(0.4)
    # Square-cut corner logs in log tone at exposed corners.
    for u,v in ((6.7,8.8),(6.7,2.7),(-5.5,-3.4),(0.6,-3.4),(-5.5,8.8)):
        s.box(u-0.19,u+0.19,v-0.19,v+0.19,0,EAVE,"wall")
    # Sliding four-pane windows, plain surrounds, fold-up shutters below sill.
    def win_s(u,v,shutter=True):
        s.win(((u-0.75,v),(u+0.75,v)),0.5,1.5,1.08,2.28,"rect")
        s.box(u-0.05,u+0.05,v-0.30,v-0.20,1.08,2.28,"trim")
        if shutter:
            s.box(u-0.82,u+0.82,v-0.20,v-0.08,0.52,1.00,"wall")
            s.box(u-0.82,u+0.82,v-0.24,v-0.16,0.72,0.80,"trim")
    def win_n(u,v):
        s.win(((u+0.75,v),(u-0.75,v)),0.5,1.5,1.08,2.28,"rect")
        s.box(u-0.05,u+0.05,v+0.20,v+0.30,1.08,2.28,"trim")
    def win_e(u,v,shutter=True):
        s.win(((u,v+0.75),(u,v-0.75)),0.5,1.5,1.08,2.28,"rect")
        s.box(u+0.20,u+0.30,v-0.05,v+0.05,1.08,2.28,"trim")
        if shutter:
            s.box(u+0.08,u+0.20,v-0.82,v+0.82,0.52,1.00,"wall")
            s.box(u+0.16,u+0.24,v-0.82,v+0.82,0.72,0.80,"trim")
    def win_w(u,v):
        s.win(((u,v-0.75),(u,v+0.75)),0.5,1.5,1.08,2.28,"rect")
        s.box(u-0.30,u-0.20,v-0.05,v+0.05,1.08,2.28,"trim")
    # Dining south (porch): door centred, windows symmetric either side.
    s.win(((2.85,2.7),(3.95,2.7)),0.5,1.1,0.24,2.34,"door")
    win_s(1.7,2.7); win_s(5.1,2.7)
    # Lobby east (porch): solid door, windows symmetric either side.
    s.win(((0.6,0.15),(0.6,-0.95)),0.5,1.1,0.24,2.34,"door")
    win_e(0.6,-2.3); win_e(0.6,1.5)
    win_e(6.7,5.75,shutter=False)   # dining east end wall
    win_s(-2.45,-3.4,shutter=False) # lobby south end wall
    win_n(1.2,8.8); win_n(5.6,8.8)  # north, either side chimney
    win_w(-5.5,-2.3); win_w(-5.5,1.85)  # west, either side chimney
    win_w(-9.4,5.5); win_n(-6.7,8.8)    # kitchen west + north
    s.win(((-8.15,8.8),(-9.15,8.8)),0.5,1.0,0.2,2.3,"door")  # kitchen NW door
    return s
def build(stage=5):
    s=UVSculptor(PTS,T,_th)
    s.B.c=s.T(0,0)
    if stage>=5: return build5(s)
    # Stage 1: L massing, cross gables, kitchen block, inside-L porch
    # (shed roofs + posts along south of dining and east of lobby),
    # exterior stone chimneys north + west.
    for (u0,u1,v0,v1),ax in ((DIN,"u"),(LOB,"v")):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],0,EAVE,mat="wall")
        s.roof_gable(u0,u1,v0,v1,EAVE,4.7,axis=ax,over=0.45)
    s.prism([(KIT[0],KIT[2]),(KIT[1],KIT[2]),(KIT[1],KIT[3]),(KIT[0],KIT[3])],
            0,2.6,mat="wall")
    s.roof_shed_v(KIT[0],KIT[1],KIT[2],KIT[3],3.4,2.7,over=0.3)
    # porch decks + shed roofs inside the L
    s.box(1.0,13.0,0.2,2.5,0,0.25,"trim"); s.box(1.0,3.4,-11.0,0.2,0,0.25,"trim")
    s.roof_shed_v(1.0,13.0,0.0,2.6,2.45,3.15,over=0.25)
    s.roof_shed_u(0.9,3.6,-11.0,0.2,3.15,2.45,over=0.25)
    for u in (1.6,4.6,7.6,10.6,12.7):
        s.column(u,0.45,0.25,2.5,r=0.09,mat="trim")
    for v in (-10.6,-7.6,-4.6,-1.6):
        s.column(3.25,v,0.25,2.5,r=0.09,mat="trim")
    s.box(7.4,8.6,9.0,9.9,0,5.0,"trim")    # north stone chimney
    s.box(-6.4,-5.5,-5.6,-4.4,0,5.0,"trim")  # west stone chimney
    s.box(7.3,8.7,8.9,10.0,5.0,5.3,"trim"); s.box(-6.5,-5.4,-5.7,-4.3,5.0,5.3,"trim")
    if stage<2: return s
    # Stage 2: sliding windows + doors. South dining wall (to porch),
    # east lobby wall (to porch), end walls east (dining) + south (lobby),
    # north/west outer walls, kitchen windows/door.
    def south(u,v,w=1.5,h0=1.05,h1=2.25,kind="rect"):
        s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,kind)
    def north(u,v,w=1.5,h0=1.05,h1=2.25,kind="rect"):
        s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,kind)
    def east(u,v,w=1.5,h0=1.05,h1=2.25,kind="rect"):
        s.win(((u,v+w/2),(u,v-w/2)),0.5,w,h0,h1,kind)
    def west(u,v,w=1.5,h0=1.05,h1=2.25,kind="rect"):
        s.win(((u,v-w/2),(u,v+w/2)),0.5,w,h0,h1,kind)
    south(6.0,DIN[2],1.1,0.25,2.35,"door")       # dining entry (boarded pane)
    for u in (3.2,9.0,11.6): south(u,DIN[2])
    east(LOB[1],-4.2,1.1,0.25,2.35,"door")       # lobby entry, solid wood
    for v in (-8.6,-1.2,1.2): east(LOB[1],v)
    east(DIN[1],5.75,1.6)                        # dining east end wall
    south(-2.25,LOB[2],1.6)                      # lobby south end wall
    for u in (0.5,4.5,10.8): north(u,DIN[3])     # north outer (chimney at 8)
    for v in (-9.0,-1.0): west(LOB[0],v)         # west outer (chimney at -5)
    west(KIT[0],6.0,1.2); north(-8.6,KIT[3],1.0,0.25,2.3,"door")
    north(-6.6,KIT[3],1.2)
    if stage<3: return s
    # Stage 3: log/chinking read -- horizontal chink bands, square corner
    # logs, fold-up shutters under porch windows, stone foundation skirt,
    # tar-paper kitchen skin (dark accent overlay bands).
    for (u0,u1,v0,v1) in (DIN,LOB):
        for h in (0.55,1.15,1.75,2.35):
            s.band(u0,u1,v0,v1,h,h+0.09,mat="trim",off=0.05)
        s.band(u0,u1,v0,v1,0,0.4,mat="trim",off=0.1)  # stacked-rock skirt
        for u in (u0,u1):
            for v in (v0,v1):
                s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,EAVE,"trim")  # corner logs
    for u in (3.2,9.0,11.6):  # shutters folded up below sills
        s.box(u-0.8,u+0.8,DIN[2]-0.14,DIN[2]-0.02,0.55,1.0,"trim")
    for v in (-8.6,-1.2,1.2):
        s.box(LOB[1]+0.02,LOB[1]+0.14,v-0.8,v+0.8,0.55,1.0,"trim")
    for h in (0.7,1.5,2.3):   # tar-paper courses on kitchen
        s.band(KIT[0],KIT[1],KIT[2],KIT[3],h,h+0.1,mat="accent",off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Stage5: two documented 20x40 ft (6.1x12.2 m) log wings inside too-big outline, NW corner kept, east/south inset; eave 2.9 m, cross-gable ridge 4.55 m, battered stone chimneys 5.3 m. Pending re-judge.")
if __name__=="__main__":
    import shutil
    # Stage 5 fix round: stages 1-3 retained untouched on disk;
    # candidate == rounds/stage-5.gltf. Pending re-judge.
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build(5).B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"footprintProblem":"too-big","status":"pending-re-judge",
                "heldReason":"Stage-5 fix of HELD 2.70: rebuilt to documented two 6.1x12.2 m wings inside too-big outline (NW corner kept, east/south inset documented), porch inside L with distinct shed roofs, massive battered stone chimneys, log/chink all walls, sliding windows with fold-up shutters below sills; pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
