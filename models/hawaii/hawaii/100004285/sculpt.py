#!/usr/bin/env python3
"""Fujino, Matsujiro, Property (100004285). Evidence: Section 7 + photos in Text PDF viewed (Photos PDF placeholder). L-shaped commercial/residential: 7-bay Mamane commercial front, modest false front with modillion cornice over center+Hilo spaces, lower single-story shed-roofed former barber shop Waipio side, totan pent awning full facade, transom bank, shiplap/clapboard pale-green walls, front-facing totan gable; residential section behind (makai) parallel to Hilo-side access road, post-and-pier + excavated basement level, lanai with X-pattern railing, 2x2 double-hung sash, hip/gable totan roof. MATCH reassigned from queue-top 5d1a5940 (that is the residential wing) to commercial footprint 85db8210 (15.7m front); residential 5d1a5940 included in FOOTPRINTS and modeled behind. Total stated 2,810 sq ft vs 85db+5d1a ~2,930 sq ft footprint. u along Mamane (-24 deg), front v=-5.85, residence v=10..22.5."""
import math, sys
from pathlib import Path
REF = "100004285"; NAME = "Fujino, Matsujiro, Property"
GERS = "85db8210-4736-4a2e-b358-c844d26ff786"
FOOTPRINTS=[
 {'gersId': '85db8210-4736-4a2e-b358-c844d26ff786', 'version': 1, 'outline': [[-155.4629791, 20.077258], [-155.4631162, 20.0773154], [-155.463162, 20.0772187], [-155.463025, 20.0771614], [-155.4629791, 20.077258]]},
 {'gersId': '5d1a5940-acf2-4827-92b2-898a37841dee', 'version': 1, 'outline': [[-155.4629592, 20.0774213], [-155.4630233, 20.0774371], [-155.4630541, 20.0773265], [-155.46299, 20.0773107], [-155.4629592, 20.0774213]]},
]
ANG = -24; EAVE = 4.0; TOTAL = 6.2
# Grey/brown totan roofs (judge stage-5: green is the pent awning only,
# carried by ACCENT); pale-green shiplap walls
WALL = [0.72, 0.82, 0.67, 1]; ROOF = [0.45, 0.4, 0.35, 1]
ACCENT = [0.2, 0.44, 0.32, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.463070575, 20.077238375)
WKB = "0103000000010000000500000069a78bb9d06e63c0b85a272ec7133440eea710d9d16e63c0277a2af1ca13344000581d39d26e63c0bf23cf9ac41334405f07ce19d16d16e63c0a8379d9c013344069a78bb9d06e63c0b85a272ec7133440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th)
    # Massing: commercial front block (barber shed west, false-front main east) + residential wing behind
    s.walls(-7.85,-4.5,-5.85,5.85,0,3.55)  # Waipio barber-shop shed section, lower
    s.roof_shed_v(-7.85,-4.5,-5.85,5.85,3.55,4.15,over=0.3)
    s.walls(-4.5,7.85,-5.85,5.85,0,4.0)  # center+Hilo commercial
    s.roof_gable(-4.5,7.85,-5.85,5.85,4.0,5.65,axis="v",over=0.35)  # front-facing gable
    s.box(-4.5,7.85,-6.1,-5.65,0,5.35,"wall")  # false front over center+Hilo only
    s.box(-4.65,8.0,-6.25,-5.55,5.35,5.52,"trim")  # cornice cap
    s.box(-7.85,-4.5,-6.05,-5.7,0,4.05,"wall")  # lower barber front, no false front
    s.roof_shed_v(-8.05,8.05,-8.15,-5.8,2.95,3.65,over=0.05,mat="accent")  # green totan pent awning, full facade
    # Residential L leg re-massed to its footprint (judge stage-5): footprint
    # 5d1a5940 spans u=-4.42..4.44, v=9.6..23.2 in this frame; modeled
    # u=-4.3..4.3, v=10.2..22.8 (was 7.0x12.5 m), lower apparent height —
    # main level 1.7..5.0 over a basement exposed only at rear/Waipio slope
    # sides, wide-eaved grey/brown hip roof to 6.2 m (was 6.1 m walls +
    # green hip to 7.4 m reading as a separate tall house)
    s.walls(-4.3,4.3,10.2,22.8,1.7,5.0)
    s.walls(-4.18,4.18,10.32,22.68,0,1.7,mat="trim",sides="NW")  # exposed basement, slope sides only
    s.box(-4.35,4.35,10.15,22.85,1.58,1.74,"trim")  # main floor band over basement
    s.roof_hip(-4.3,4.3,10.2,22.8,5.0,6.2,inset=3.4,over=0.7)  # wide eaves, grey/brown
    s.box(-5.3,-4.3,10.7,22.3,1.55,1.72,"trim")  # lanai deck, Waipio side of residence
    s.roof_shed_u(-5.4,-4.2,10.7,22.3,3.95,4.5,over=0.1)  # lanai roof
    for v in (11.0,14.0,17.0,20.0,22.0): s.box(-5.32,-5.16,v-0.08,v+0.08,1.72,3.98,"trim")
    s.walls(-1.2,2.6,5.85,10.2,0,3.3)  # hallway/lanai link, attaching residence as L leg
    s.roof_shed_v(-1.2,2.6,5.85,10.2,3.3,3.65,over=0.2)
    # Openings/features
    front=((-7.85,-5.85),(7.85,-5.85))
    s.win(front,0.07,0.95,0.25,2.75,"door"); s.win(front,0.17,1.5,0.85,2.75)  # barber door + 4-pane window
    s.win(front,0.38,1.7,0.25,2.85,"door")  # center recessed double doors (beauty salon)
    s.win(front,0.27,1.6,0.85,2.85); s.win(front,0.52,1.9,0.85,2.85)
    s.win(front,0.72,1.7,0.25,2.85,"door")  # Hilo restaurant double door
    s.win(front,0.90,2.0,0.85,2.85)
    # Transom bank over center+Hilo only (not the barber shed)
    for t in (0.38,0.52,0.72,0.90): s.win(front,t,1.5,3.0,3.45)
    # Recessed doorways (2nd and 5th bays from Hilo) + kick plates under displays
    for u in (-1.88,3.46):  # t=0.38 / 0.72 door centres in u
        s.box(u-1.0,u-0.82,-6.12,-5.82,0.1,3.0,"accent"); s.box(u+0.82,u+1.0,-6.12,-5.82,0.1,3.0,"accent")
        s.box(u-1.0,u+1.0,-6.12,-5.82,2.85,3.0,"accent")
    for u,w in ((-3.61,1.6),(0.31,1.9),(6.28,2.0),(-5.18,1.5)):
        s.box(u-w/2,u+w/2,-5.96,-5.84,0.22,0.8,"trim")  # kick plate
    s.box(-2.2,5.2,-6.22,-6.08,4.5,5.12,"accent")  # 'M. Fujino 1925' sign field
    east=((7.85,-5.85),(7.85,5.85))
    for t in (0.30,0.65): s.win(east,t,1.05,1.5,2.8)  # Hilo-side awning windows
    # Residence openings per Section 7 (not generic sash on every elevation):
    # 2x2 sash on lanai/Hilo sides, rear sliding window + sash, basement small
    rwest=((-4.3,22.8),(-4.3,10.2)); reast=((4.3,10.2),(4.3,22.8)); rrear=((4.3,22.8),(-4.3,22.8))
    for t in (0.22,0.50,0.78): s.win(rwest,t,1.05,2.65,4.3)
    for t in (0.35,0.72): s.win(reast,t,1.05,2.65,4.3)
    s.win(rrear,0.32,2.2,2.45,4.2)  # rear sliding window
    s.win(rrear,0.75,1.05,2.65,4.3)
    s.win((( -4.3,10.2),(4.3,10.2)),0.72,1.0,1.72,3.9,"door")  # residence entry from link/court
    s.win(rwest,0.55,0.9,0.5,1.3); s.win(rrear,0.55,0.9,0.5,1.3)  # basement windows
    # Lanai X-pattern railing: crossed diagonal rails per bay (judge stage-5)
    s.box(-5.34,-5.2,10.7,22.3,2.58,2.68,"trim"); s.box(-5.34,-5.2,10.7,22.3,1.78,1.88,"trim")
    for i in range(8):
        v0 = 10.85 + i * 1.42; v1 = v0 + 1.42
        for (a,b) in (((v0,1.88),(v1,2.58)),((v0,2.58),(v1,1.88))):
            s.B.g.quad("trim",P(s.T(-5.27,a[0]),a[1]-0.04),P(s.T(-5.27,b[0]),b[1]-0.04),
                       P(s.T(-5.27,b[0]),b[1]+0.04),P(s.T(-5.27,a[0]),a[1]+0.04))
        s.box(-5.33,-5.21,v0-0.05,v0+0.05,1.72,2.68,"trim")
    # Materials/refinement
    s.brackets(((-4.3,-6.15),(7.65,-6.15)),5.35,n=8)  # modillion-like cornice brackets
    s.band(-7.85,7.85,-5.85,5.85,0,0.45,mat="trim",off=0.05)
    for u in (-4.45,7.8): s.box(u-0.14,u+0.14,-6.02,-5.68,0,5.35,"trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Commercial eave 4.0 / false-front 5.4 m; residential wing total 6.2 m, grey/brown roofs, green awning.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "held; stage-5 judge fixes applied, re-judge pending; reassigned commercial footprint + residential wing"}))
