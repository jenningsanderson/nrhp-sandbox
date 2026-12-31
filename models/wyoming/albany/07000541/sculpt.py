#!/usr/bin/env python3
"""Mountain View Hotel, 2747 WY 130, Centennial (07000541). Section 7 read, photos in Text PDF viewed 2026-12-30 (Photos PDF is placeholder): c.1906 two-story Folk Victorian hotel, footprint approx 46x75 ft, granite/limestone foundation, stucco over clapboard (1950s), gabled asphalt roof, wide fascia, modern wraparound porch S+E on 12-in wood columns, south facade to Hwy 130 (east 2-story part: main entrance flanked by 5x5.5 ft fixed windows, 4 double-hung above, attic window; west 1-story addition), east elevation 3 lower/7 upper windows + gabled side entrance, west 4 lower+2 doors/6 upper, north utilitarian kitchen addition, 2 original brick chimneys. Second contributing building: 12x15 ft clapboard icehouse at NE corner -- UNMODELLED (no identifiable footprint; complex flagged). MATCH SCRUTINY: two Overture footprints named 'Mountain View Hotel': f432fb8b at 207 m from NRHP point is 15.9x31.6 m (too deep vs documented 14.0x22.9 m); 3c625747 at 148 m is 14.7x23.5 m, matching 46x75 ft -- chosen. NRHP point sits ~150 m west in town grid, not on either. footprintProblem one-of-several. No generator/textures. Pending judge."""
FOOTPRINTS=[
 {'gersId': '3c625747-2e59-467f-8d63-56e82187713d', 'version': 1, 'outline': [[-106.1387439, 41.2979277], [-106.138918, 41.2979269], [-106.1389165, 41.297717], [-106.1387423, 41.2977177], [-106.1387439, 41.2979277]]},
]
import math, sys
from pathlib import Path
REF="07000541"; NAME="Mountain View Hotel"
GERS="3c625747-2e59-467f-8d63-56e82187713d"
ANG=0; EAVE=7.0; TOTAL=9.8
WALL=[0.84,0.78,0.66,1]; ROOF=[0.36,0.33,0.3,1]; ACCENT=[0.25,0.3,0.26,1]; TEXTURE="stucco"
ANCHOR=(-106.138830175, 41.297822325)
WKB="010300000001000000050000003f41182ee1885ac04809b07e22a64440d9b45208e4885ac0a10cfa7722a64440fc170802e4885ac04b3b35971ba6444099446227e1885ac05d78149d1ba644403f41182ee1885ac04809b07e22a64440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Local m: rect x -7.3..7.3 (E-W 14.6), y -11.7..11.7 (N-S 23.4).
# Main 2-story block east/centre x -4.5..7.3, gable ridge N-S; west 1-story addition strip.
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.prism(PTS,0,3.6,mat="wall")                                   # first story + additions
    s.box(-4.5,7.3,-11.7,11.7,3.6,EAVE,"wall")                      # second story main block
    s.roof_gable(-4.5,7.3,-11.7,11.7,EAVE,TOTAL,axis="v",over=0.6)  # normal-pitch gable, 2ft eaves
    s.roof_shed_u(-7.3,-4.5,-11.7,11.7,4.3,3.8,over=0.3)            # west 1-story addition roof
    s.box(-7.3,8.9,-13.3,-11.7,3.15,3.4,"roof")                     # south porch roof
    s.box(7.3,8.9,-11.7,1.5,3.15,3.4,"roof")                        # east porch roof (wraparound)
    s.roof_gable(7.3,9.3,-3.5,0.5,3.4,4.6,axis="u",over=0.25)       # east entrance gable
    if stage<2: return s
    S=((-7.3,-11.7),(7.3,-11.7)); E=((7.3,-11.7),(7.3,11.7))
    W=((-7.3,11.7),(-7.3,-11.7)); N=((7.3,11.7),(-7.3,11.7))
    s.win(S,0.68,1.3,0.2,2.9,"door")                                # main south entrance (cafe)
    for t in (0.52,0.84): s.win(S,t,1.6,0.9,2.6,"rect")             # 5x5.5ft fixed windows
    s.win(S,0.18,1.2,0.2,2.8,"door")                                # west guest-room entrance
    s.win(S,0.06,1.3,1.0,2.5,"rect"); s.win(S,0.32,1.1,1.0,2.5,"rect")
    for t in (0.45,0.6,0.75,0.9): s.win(S,t,1.0,4.3,6.2,"rect")     # 4 upper double-hung
    s.win(S,0.68,0.9,7.6,9.0,"rect")                                # attic window in gable
    s.win(E,0.43,1.3,0.2,2.9,"door")                                # east side entrance
    for t in (0.18,0.58,0.8): s.win(E,t,1.5,1.0,2.6,"rect")         # east lower (3)
    for t in (0.12,0.3,0.45,0.6,0.75,0.88,0.97): s.win(E,t,0.95,4.3,6.2,"rect")  # east upper (7)
    for t in (0.35,0.55): s.win(W,t,1.1,0.2,2.8,"door")             # west guest entrances
    for t in (0.12,0.25,0.72,0.9): s.win(W,t,1.1,1.0,2.5,"rect")
    for t in (0.15,0.3,0.45,0.6,0.8,0.92): s.win(W,t,0.95,4.3,6.2,"rect")  # west upper (6)
    s.win(N,0.15,1.1,0.2,2.8,"door"); s.win(N,0.85,1.1,0.2,2.8,"door")
    for t in (0.35,0.55): s.win(N,t,1.2,1.2,2.4,"rect")
    s.win(N,0.6,0.9,7.6,9.0,"rect")                                 # north attic window
    s.steps(((0,-13.3),(4,-13.3)),0.5,w=2.6,top=0.4,n=3)
    if stage<3: return s
    for u in (-6.5,-3.5,-0.5,2.5,5.5,8.2): s.column(u,-12.9,0,3.15,r=0.15,mat="trim")  # porch columns S
    for v in (-9,-6,-3,0.8): s.column(8.5,v,0,3.15,r=0.15,mat="trim")                  # porch columns E
    s.band(-4.5,7.3,-11.7,11.7,6.65,EAVE,mat="trim",off=0.1)        # wide fascia
    s.band(-7.3,7.3,-11.7,11.7,0,0.55,mat="accent",off=0.07)        # stone foundation
    s.chimney(1.4,8.5,8.6,10.6,w=0.8,mat="accent")                  # original brick chimneys
    s.chimney(1.4,-6.5,8.6,10.6,w=0.8,mat="accent")
    s.box(-2,6,-13.45,-13.25,2.7,3.15,"trim")                       # porch sign band zone
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (2-story + attic gable); icehouse unmodelled; pending judge.")
if __name__=="__main__":
    (HERE/"rounds").mkdir(exist_ok=True)
    import shutil
    for stage in (1,2,3):
        print(write_model(SPEC,build(stage).B.g,HERE,f"rounds/stage-{stage}",stage=stage))
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"stage":3,"footprintProblem":'one-of-several',
                "heldReason":'two named Mountain View Hotel footprints; chose 14.7x23.5m matching documented 46x75ft over 207m 15.9x31.6m; icehouse unmodelled; pending judge'}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-3.gltf")
