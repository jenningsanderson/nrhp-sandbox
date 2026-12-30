#!/usr/bin/env python3
"""First Bank of Hilo, Ltd. (100001916). Evidence: Section 7 + 12 photos in Text PDF viewed (Photos PDF placeholder). Single-story wood false-front bank 1910, 4 bays (fixed windows end bays, double+single doors center), modillion cornice, green corrugated pent awning on brackets, front-facing gable behind false front, shed rear addition, post-and-pier understory with slat apron, hitching rail, mint/aqua shiplap, dark-green trim. MATCH: queue-top c174096f is a MERGED footprint (Botelho main + infill + First Bank, 28.2m front); plot plan + photos place First Bank as its east ~10m strip, modeled here u=4.0..14.1 only, shared-GERS flagged. Garage d92c059d west is Botelho's, rejected for this ref. u along Mamane front (-23 deg), front v=-9.25."""
import math, sys
from pathlib import Path
REF = "100001916"; NAME = "First Bank of Hilo, Ltd."
GERS = "c174096f-366a-4207-9306-c0ae7941f4df"
FOOTPRINTS=[
 {'gersId': 'c174096f-366a-4207-9306-c0ae7941f4df', 'version': 1, 'outline': [[-155.4659256, 20.0785909], [-155.4659961, 20.0784377], [-155.4657481, 20.0783371], [-155.4656777, 20.0784903], [-155.4659256, 20.0785909]]},
]
ANG = -23; EAVE = 3.6; TOTAL = 5.4
WALL = [0.62, 0.78, 0.72, 1]; ROOF = [0.16, 0.42, 0.3, 1]
ACCENT = [0.1, 0.22, 0.18, 1]; TEXTURE = "clapboard"
ANCHOR = (-155.465836875, 20.078464)
WKB = "01030000000100000005000000d0cbcddce86e63c0614381881e1434400932a770e96e63c001463c7e1414344093358f68e76e63c0409072e60d1434403f7febd4e66e63c0a08db7f017143440d0cbcddce86e63c0614381881e143440"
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
    # Massing: east strip of merged footprint; main block + shed rear addition.
    # Raised post-and-pier section (judge stage-5): Mamane front flush to
    # grade, but side/rear walls start at the raised floor (1.05 m main,
    # 1.35 m rear addition) over a recessed slat-apron understory, so the
    # makai elevation reads as the documented ~7 ft understory, not slab.
    s.walls(4.0,14.1,-9.25,3.0,0,3.6,sides="S")
    s.walls(4.0,14.1,-9.25,3.0,1.05,3.6,sides="NEW")
    s.roof_gable(4.0,14.1,-9.25,3.0,3.6,5.15,axis="v",over=0.35)  # front-facing gable
    s.walls(4.3,13.8,3.0,9.25,1.35,2.9,mat="trim")  # shed rear addition, weathered paler than mint facade
    s.roof_shed_v(4.3,13.8,3.0,9.25,3.35,2.9,over=0.3)
    s.box(4.05,14.05,-9.2,2.95,0.92,1.08,"trim")  # raised main floor slab edge
    s.box(4.35,13.75,3.05,9.2,1.22,1.38,"trim")  # rear addition floor slab
    # Recessed vertical slat apron + posts on the three non-street sides
    for v in [x * 0.55 - 8.8 for x in range(34)]:
        if v < 2.9: s.box(13.86,13.94,v,v+0.3,0,1.05,"accent")  # Hilo slats
        if v < 2.9: s.box(4.16,4.24,v,v+0.3,0,1.05,"accent")  # Waipio slats
    for v in [3.3 + x * 0.55 for x in range(11)]:
        s.box(13.56,13.64,v,v+0.3,0,1.35,"accent"); s.box(4.46,4.54,v,v+0.3,0,1.35,"accent")
    for u in [4.7 + x * 0.55 for x in range(17)]:
        s.box(u,u+0.3,9.01,9.09,0,1.35,"accent")  # makai slat apron
    for u,v in [(4.2,-9.0),(14.0,-9.0),(4.2,2.8),(14.0,2.8),(4.55,9.05),(13.55,9.05),(9.05,9.05)]:
        s.box(u-0.11,u+0.11,v-0.11,v+0.11,0,1.35 if v > 3 else 1.05,"trim")  # piers/posts
    # Hilo-side rear stair + landing (Photo #8) and Waipio lanai + stair
    s.box(14.1,15.05,7.4,9.1,1.18,1.35,"trim")
    for u,v in [(14.95,7.55),(14.95,8.95)]: s.box(u-0.09,u+0.09,v-0.09,v+0.09,0,1.2,"trim")
    for i in range(5): s.box(14.25,14.95,7.05-i*0.34,7.4-i*0.34,0,1.08-i*0.22,"trim")
    s.rail(((15.0,5.6),(15.0,9.05)),1.35,2.2,n=8)
    s.box(3.05,4.0,4.6,7.2,0.9,1.05,"trim")  # Waipio lanai deck at main floor level
    for u,v in [(3.2,4.8),(3.2,7.0)]: s.box(u-0.09,u+0.09,v-0.09,v+0.09,0,0.92,"trim")
    for i in range(4): s.box(3.2,3.9,4.25-i*0.34,4.6-i*0.34,0,0.82-i*0.21,"trim")
    s.rail(((3.12,3.2),(3.12,7.15)),1.05,1.9,n=8)
    # Hilo-side wood ramp rising along the side wall to the raised floor
    s.B.roof_quad("trim",(s.T(14.15,-8.6),0.08),(s.T(15.0,-8.6),0.08),
                  (s.T(15.0,-2.2),1.02),(s.T(14.15,-2.2),1.02))
    s.box(4.0,14.1,-9.5,-9.05,0,5.3,"wall")  # false front parapet
    s.box(3.85,14.25,-9.65,-8.95,5.3,5.45,"trim")  # cornice cap
    s.roof_shed_v(3.8,14.3,-11.7,-9.2,2.72,3.38,over=0.05)  # green pent awning over sidewalk
    # Openings/features
    front=((4.0,-9.25),(14.1,-9.25))
    s.win(front,0.16,1.7,0.85,2.65)  # Waipio end bay fixed window, 2 horizontal panes
    s.win(front,0.40,1.55,0.25,2.65,"door")  # center double doors
    s.win(front,0.62,1.0,0.25,2.65,"door")  # Hilo center single door
    s.win(front,0.86,1.9,0.85,2.65)  # Hilo end bay fixed window
    east=((14.1,-9.25),(14.1,9.25)); west=((4.0,9.25),(4.0,-9.25)); rear=((13.8,9.25),(4.3,9.25))
    for t in (0.30,0.52): s.win(east,t,1.15,1.45,2.75)  # Hilo-side awning windows above raised floor
    east_rear=((13.8,3.0),(13.8,9.25))
    for t in (0.28,0.44): s.win(east_rear,t,0.55,1.6,2.6)  # louvered pair in shed extension
    s.win(east_rear,0.78,0.9,1.65,2.6)  # six-pane sash by the rear stair
    west_main=((4.0,3.0),(4.0,-9.25))
    for t in (0.25,0.55,0.82): s.win(west_main,t,1.05,1.45,2.7)  # Waipio-side apertures
    s.win(((4.3,9.25),(4.3,3.0)),0.5,0.95,1.6,2.6)  # Waipio lanai-side rear window
    s.win(rear,0.16,0.95,1.35,2.65,"door")  # rear door onto Hilo landing level
    for t in (0.44,0.56):  # two jalousie columns at center makai wall
        s.win(rear,t,0.55,1.55,2.7)
        u = 13.8 - 9.5 * t
        for h in (1.85,2.15,2.45): s.box(u-0.3,u+0.3,9.26,9.34,h,h+0.07,"trim")
    s.win(((5.2,3.0),(12.9,3.0)),0.5,0.8,3.95,4.75)  # rear gable air vent (green louver, photo)
    s.rail(((4.4,-12.15),(13.7,-12.15)),0.15,0.95,n=4)  # four ohia hitching posts
    s.steps(front,0.10,w=1.6,top=0.32,n=2)
    # Materials/refinement + painted sign field on the false front
    s.box(5.1,13.0,-9.62,-9.48,4.1,4.95,"accent")  # 'First Bank of Hilo Ltd. 1910' sign field (dark band; no text geometry)
    s.box(5.0,13.1,-9.64,-9.5,4.02,4.12,"trim"); s.box(5.0,13.1,-9.64,-9.5,4.93,5.03,"trim")
    s.brackets(((4.2,-9.55),(13.9,-9.55)),5.3,n=11)  # modillion-like cornice brackets
    s.brackets(((4.2,-9.45),(13.9,-9.45)),3.35,n=6)  # six awning brackets
    for u in (4.05,14.05): s.box(u-0.14,u+0.14,-9.42,-9.08,0,5.3,"trim")  # corner boards
    s.box(4.0,14.1,-9.38,-9.18,2.68,2.82,"trim")  # awning mounting band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.6 / false-front total 5.4 m from photos; east strip of merged c174 footprint.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "held; stage-5 judge fixes applied, re-judge pending; merged shared footprint c174096f (east strip modeled)"}))
