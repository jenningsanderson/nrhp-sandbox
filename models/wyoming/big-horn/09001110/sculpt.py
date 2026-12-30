#!/usr/bin/env python3
"""Evidence: nomination Section 7 + exterior photos in Text PDF viewed
(Photos PDF not digitized). 1916 reinforced-concrete/red-brick Commercial
block, NW corner Greybull Ave (south) + N Sixth St (east); original
two-storey portion 75x80 ft, parapet + nearly flat roof, brick piers/bays,
cornice band at window heads, projecting sheet-metal cornice, diamond
brick band, contrasting coping; corner bays filled glass block/concrete
with aluminium door; Greybull Ave storefronts (show windows in thirds,
doors east side, transom panels), hotel entrance + perpendicular/diagonal
Historic Greybull Hotel signs; upper double-hung sash single/pair/tripartite;
west/north walls rock-faced concrete block, stepped parapet, punched sash;
one-storey north wing (1933 garage) brick Sixth-St facade two bays, signband,
canopy, infilled garage bay, concrete-block N/W walls, vehicle door north.
Match: NRHP point in matches file is ~260 m NW of building; named Overture
footprint 'Carey Block' 17c21fff at published coords 44.489115,-108.055554
accepted on identity. Footprint is a merged 32.9x25.1 m rectangle; Stage 5 (judge fix): main lengthened to 22.9x19.5 m, one-storey wing NORTH
only (full width to west lot line), west wing/south storefront removed;
75x80 ft main + north wing cannot both fit the 32.9x25.1 m merged footprint,
so split remains estimated. South 6 bays (tripartite/single), east 8 narrow
paired bays, diamond band, diagonal corner sign, pale concrete-block W/N.
u east, v north; sculpt origin = ring vertex-mean.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '17c21fff-eefc-49ca-a87e-275154e4482a', 'version': 1, 'outline': [[-108.0557268, 44.4892349], [-108.0558092, 44.4892356], [-108.0558089, 44.4890139], [-108.0553957, 44.4890115], [-108.0553953, 44.4892356], [-108.0554225, 44.4892367], [-108.0557268, 44.4892349]]},
]
import math, sys
from pathlib import Path

REF = "09001110"; NAME = "Carey Block"
GERS = "17c21fff-eefc-49ca-a87e-275154e4482a"
ANG = 0; EAVE = 8.2; TOTAL = 9.0
WALL = [0.52, 0.3, 0.24, 1]; ROOF = [0.32, 0.3, 0.28, 1]
ACCENT = [0.16, 0.18, 0.2, 1]; TEXTURE = "brick"
ANCHOR = (-108.05559307, 44.48916137)
WKB = "01030000000100000007000000b0e0230791035bc0eac7cb3f9f3e46403834c06092035bc0fc04ab459f3e4640d9147e5f92035bc00ce5e901983e4640b3f5679a8b035bc017efc7ed973e46408976ba988b035bc0fc04ab459f3e46409b3dd00a8c035bc06140e54e9f3e4640b0e0230791035bc0eac7cb3f9f3e4640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    # Stage 5 re-split: two-storey main SE (22.9 m = 75 ft Greybull frontage,
    # 19.5 m deep) + one-storey garage wing at the NORTH end only, extending
    # west to the lot line. No west wing, no west Greybull storefront.
    s.walls(-7.2, 15.7, -16.6, 5.3, 0, EAVE)
    s.box(-7.2, 15.7, -16.6, 5.3, EAVE-0.15, EAVE+0.1, "roof")
    s.walls(-17.2, 15.7, 5.3, 8.3, 0, 4.6)          # north garage wing
    s.box(-17.2, 15.7, 5.3, 8.3, 4.45, 4.68, "roof")
    # pale rock-faced concrete block: main west wall, main north return,
    # wing north/west walls (trim material = pale concrete)
    s.seg((-7.2, 5.3), (-7.2, -16.6), 0, EAVE, "trim", 0.04)
    s.seg((-7.2, 5.3), (2.0, 5.3), 4.6, EAVE, "trim", 0.04)
    s.seg((-17.2, 8.3), (15.7, 8.3), 0, 4.6, "trim", 0.04)
    s.seg((-17.2, 8.3), (-17.2, 5.3), 0, 4.6, "trim", 0.04)

    south=((15.7,-16.6),(-7.2,-16.6))   # Greybull Ave facade
    east=((15.7,-16.6),(15.7,5.3))      # N Sixth St facade, main
    def t_of(seg, coord):
        a,b=seg; return (coord-a[0])/(b[0]-a[0]) if abs(b[0]-a[0])>abs(b[1]-a[1]) else (coord-a[1])/(b[1]-a[1])
    # south upper: six bays, tripartite sash, one narrow single bay (photo)
    for cu in (-5.3,-1.5,2.3,6.1,12.9):
        for d in (-0.78,0,0.78):
            s.win(south,t_of(south,cu+d),0.62,4.9,7.1)
    s.win(south,t_of(south,9.5),0.75,4.9,7.1)
    # east upper: eight narrow bays, paired sash, piers between (photo)
    for cv in (-15.2,-12.5,-9.8,-7.0,-4.3,-1.6,1.1,3.9):
        for d in (-0.42,0.42):
            s.win(east,t_of(east,cv+d),0.62,4.9,7.1)
    # south ground: two storefronts (show windows in thirds, door east side),
    # hotel entrance at the narrow bay, dark storefront, corner glass block
    for cu in (-3.4,2.3):
        s.win(south,t_of(south,cu),4.4,0.6,3.2)
        s.win(south,t_of(south,cu+2.6),1.05,0,2.9,"door")
        s.win(south,t_of(south,cu),4.4,3.35,3.95)    # transom panel band
    s.win(south,t_of(south,9.5),1.15,0,3.0,"door")   # hotel entrance
    s.win(south,t_of(south,12.4),3.2,0.6,3.2)        # east storefront
    s.seg((15.7,-16.6),(14.2,-16.6),0.5,3.4,"trim",0.10)  # corner glass block
    s.win(south,t_of(south,15.0),0.95,0,2.8,"door")  # aluminium corner door
    # east ground: glass-block corner bays (south), storefront at north end
    for cv in (-14.6,-11.9,-9.2,-6.5):
        s.seg((15.7,cv-1.05),(15.7,cv+1.05),0.55,3.35,"trim",0.10)
        for d in (-0.5,0,0.5):
            s.box(15.78,15.92,cv+d-0.05,cv+d+0.05,0.6,3.3,"accent")
    s.win(east,t_of(east,0.2),3.6,0.6,3.2)
    s.win(east,t_of(east,3.6),1.05,0,2.9,"door")
    s.seg((15.7,-1.8),(15.7,5.3),3.3,3.62,"trim",0.10)  # storefront cornice, N bays
    # wing east facade (Sixth): two bays - infilled garage bay (south, glazed
    # door under transom) + wide north bay (bulkhead, six infill panels/windows)
    weast=((15.7,5.3),(15.7,8.3))
    s.seg((15.7,5.3),(15.7,6.7),0,3.4,"wall",0.06)
    s.win(weast,t_of(weast,6.0),1.0,0,2.5,"door")
    s.win(weast,t_of(weast,6.0),1.0,2.6,3.1)
    s.seg((15.7,6.9),(15.7,8.3),0,0.85,"trim",0.08)   # low brick bulkhead
    for i in range(3):
        s.win(weast,t_of(weast,7.15+i*0.48),0.4,1.0,3.2)
    s.box(15.55,15.95,5.4,8.2,3.45,3.62,"trim")       # projecting canopy/signband
    s.box(15.5,15.9,6.7,6.95,0,4.6,"wall")            # pier between wing bays
    # wing north wall: vehicle door at west end, display window near street,
    # paired sash between; wing west wall paired sash
    north=((-17.2,8.3),(15.7,8.3))
    s.win(north,t_of(north,-14.5),3.4,0,3.4,"door")   # vehicle door, west end
    for cu in (-8.0,-2.0,4.0,9.0):
        for d in (-0.42,0.42):
            s.win(north,t_of(north,cu+d),0.62,1.4,3.0)
    s.win(north,t_of(north,13.8),2.6,0.7,3.1)         # display window near street
    westwing=((-17.2,8.3),(-17.2,5.3))
    for d in (-0.42,0.42):
        s.win(westwing,0.5+d/3.0,0.62,1.4,3.0)
    # main west wall: punched single sash in concrete block, stepped parapet
    west=((-7.2,5.3),(-7.2,-16.6))
    for cv in (-13.5,-9.5,-5.5,-1.5,2.5):
        s.win(west,t_of(west,cv),0.85,5.0,7.0)
        s.win(west,t_of(west,cv),0.85,1.5,3.1)
    for i,cv in enumerate((-14.5,-8.5,-2.5,3.5)):
        s.box(-7.45,-6.95,cv-2.6,cv+2.6,EAVE,EAVE+0.3+0.18*(i%2),"trim")
    # main north wall above wing: punched windows + door to wing roof
    mnorth=((-7.2,5.3),(15.7,5.3))
    for cu in (-4.0,0.0,6.0,11.0):
        s.win(mnorth,t_of(mnorth,cu),0.85,5.0,7.0)
    s.win(mnorth,t_of(mnorth,13.8),1.0,4.6,6.9,"door")
    # perpendicular HOTEL sign above hotel entrance + diagonal corner sign
    s.box(8.9,9.15,-18.3,-16.5,4.3,5.5,"trim")
    for i in range(5):
        s.box(8.82,9.23,-18.05+i*0.32,-17.85+i*0.32,4.75,5.15,"accent")
    s.prism([(13.2,-16.75),(16.9,-13.05),(17.05,-13.2),(13.35,-16.9)],4.55,5.35,mat="trim",cap="trim")
    for i in range(6):
        u=13.7+i*0.52; v=-16.25+i*0.52
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,4.8,5.1,"accent")
    # brick piers between bays, watertable, cornice band, diamond brick band,
    # projecting sheet-metal cornice, parapet + contrasting coping
    for u in (-7.2,-3.4,0.4,4.2,8.0,10.9,15.7):
        s.box(u-0.32,u+0.32,-16.85,-16.5,0,EAVE,"wall")
    for v in (-16.6,-13.85,-11.1,-8.4,-5.65,-2.95,-0.25,2.5,5.3):
        s.box(15.5,15.92,v-0.3,v+0.3,0,EAVE,"wall")
    s.seg((15.7,-16.6),(-7.2,-16.6),0,0.75,"trim",0.07)
    s.seg((15.7,-16.6),(15.7,5.3),0,0.75,"trim",0.07)
    s.seg((15.7,-16.6),(-7.2,-16.6),7.25,7.55,"trim",0.10)   # cornice band
    s.seg((15.7,-16.6),(15.7,5.3),7.25,7.55,"trim",0.10)
    # diamond brick band between cornice band and sheet-metal cornice
    s.seg((15.7,-16.6),(-7.2,-16.6),7.55,7.9,"wall",0.09)
    s.seg((15.7,-16.6),(15.7,5.3),7.55,7.9,"wall",0.09)
    for i in range(16):
        u=-6.5+i*1.42
        s.B.g.quad("trim",P(s.T(u,-16.86),7.72),P(s.T(u+0.16,-16.86),7.88),P(s.T(u+0.32,-16.86),7.72),P(s.T(u+0.16,-16.86),7.57))
    for i in range(15):
        v=-15.9+i*1.42
        s.B.g.quad("trim",P(s.T(15.86,v),7.72),P(s.T(15.86,v+0.16),7.88),P(s.T(15.86,v+0.32),7.72),P(s.T(15.86,v+0.16),7.57))
    s.band(-7.2,15.7,-16.6,5.3,7.9,8.15,"trim",0.22)         # sheet-metal cornice
    s.band(-7.2,15.7,-16.6,5.3,EAVE,EAVE+0.42,"wall",0.06)  # parapet
    s.band(-7.2,15.7,-16.6,5.3,EAVE+0.42,EAVE+0.58,"trim",0.12)  # coping
    # wing stepped parapet (steps up toward street/north corners)
    for i,(a,b) in enumerate([(-17.2,-8.0),(-8.0,2.0),(2.0,10.0),(10.0,15.7)]):
        s.seg((a,8.3),(b,8.3),4.6,4.85+0.14*i,"wall",0.06)
        s.seg((a,8.3),(b,8.3),4.85+0.14*i,4.97+0.14*i,"trim",0.10)
    s.seg((15.7,5.3),(15.7,8.3),4.6,5.15,"wall",0.06)
    s.seg((15.7,5.3),(15.7,8.3),5.15,5.27,"trim",0.10)
    s.seg((-17.2,8.3),(-17.2,5.3),4.6,4.85,"wall",0.06)
    s.chimney(6,-6,EAVE,EAVE+1.6,w=0.9)                          # chimney (photo)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Two-storey main parapet ~8.2 m, cornice/coping to 9.0 m; one-storey wing 4.6 m (photo proportion; no Overture height).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"stage": 5, "status": "pending-rejudge",
                              "heldReason": "stage 3 HELD (mean 3.0); stage 5 judge-fix candidate pending re-judge; merged-footprint split estimated, anchor unverified"}))
