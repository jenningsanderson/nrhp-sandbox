#!/usr/bin/env python3
"""MANUAL bespoke: Dokken-Nelson Funeral Home (87001833), Bozeman, 1936, Fred F. Willson.
Read nomination text (Physical Description) + Photos PDF p.1 (caption p.2:
'113 S. Willson, looking W', Apr 1987). Evidence: one-story rectangular plan,
projecting entry bay, oval-transomed recessed front entrance, carved relief
limestone surround, symmetrical facade, casement/fixed leaded-glass windows
with wooden sashes, limestone surrounds, turreted coping, simulated
buttresses, running-bond brick header course every seven courses, concrete
foundation, flat built-up roof; noncontributing red-brick garage attached on
north. Photo p.1: east facade to Willson, central projecting entry with
stepped raised parapet + sign panel (no lettering modeled), paired tall
casements with transoms in each wing, buttress piers flanking entry and at
corners with turreted caps, lower wing parapets stepping up to centre,
south side wall with smaller windows receding west, taller block behind.
Principal facade = east footprint edge (Willson frontage, photo looking W),
not longest edge. Footprint 32.7x22.9m L: east facade 16.1m fits photo;
westward depth + NW block likely include later additions and the north
garage merged into one OSM polygon - modeled as lower rear/garage massing
and flagged, historic core is the east portion. Heights by photo proportion:
wing parapet 4.6m, entry parapet 5.9m (manifest area-default 5.0m)."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'c8cde62c-ae1c-4cd3-879b-ff362de2d947','version':1,
  'outline':[[-111.0393812,45.677673],[-111.0389643,45.6776687],[-111.0389612,45.6778143],[-111.0391312,45.677816],[-111.03913,45.6778729],[-111.0393769,45.6778755],[-111.0393812,45.677673]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001833", "c8cde62c-ae1c-4cd3-879b-ff362de2d947"
# footprint pts approx: (-15.12,-9.93)(17.3,-10.41)(17.55,5.69)(4.32,5.88)(4.42,12.17)(-14.79,12.45)
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # --- main historic block: east facade x=17.45, y -10.3..5.8, depth west to x=-6
    B.c = (5.0, -2.25)
    B.box("wall", -6.0, 17.45, -10.3, 5.8, 0, 4.6)
    # rear/west lower massing (later additions within footprint, flagged)
    B.box("wall", -15.0, -6.0, -10.0, 5.8, 0, 4.15)
    # NW garage block (noncontributing, red brick - same wall mat, lower)
    B.box("wall", -14.85, 4.4, 5.8, 12.35, 0, 3.7)
    # flat built-up roofs set behind parapets
    for (x0,x1,y0,y1,h) in [(-6,17.2,-10.05,5.55,4.62),(-14.8,-6,-9.8,5.55,4.17),(-14.6,4.15,6.05,12.1,3.72)]:
        g.quad("roof", P([x0,y0],h), P([x1,y0],h), P([x1,y1],h), P([x0,y1],h), u=6, v=4, normal=[0,1,0])
    # concrete foundation strip around main + garage
    for seg in [([17.45,-10.3],[17.45,5.8]), ([17.45,-10.3],[-15.0,-10.0]),
                ([-15.0,-10.0],[-14.85,12.35]), ([-14.85,12.35],[4.4,12.35]),
                ([4.4,12.35],[4.4,5.8]), ([4.4,5.8],[17.45,5.8])]:
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.06)
    # --- east facade (principal): segment south->north
    E = ([17.45,-10.3],[17.45,5.8]); B.c = (5.0,-2.25)
    def ey(y): return (y+10.3)/16.1
    # corbelled parapet coping strips on wings
    B.strip(E[0],E[1],4.28,4.6,"wall",0.16)
    B.strip(E[0],E[1],4.6,4.78,"trim",0.10)
    # projecting central entry bay: y -3.6..-0.9 (centre -2.25), proud 0.85m, raised parapet
    B.c = (17.9,-2.25)
    B.box("wall", 17.45, 18.3, -3.6, -0.9, 0, 5.55)
    B.box("trim", 17.35, 18.42, -3.75, -0.75, 5.55, 5.9)          # stepped cap
    B.box("trim", 17.5, 18.25, -3.35, -1.15, 5.9, 6.15)           # sign panel (no lettering)
    B.box("wall", 17.45, 18.05, -4.55, -3.6, 4.6, 5.15)           # stepped parapet shoulder S
    B.box("wall", 17.45, 18.05, -0.9, 0.05, 4.6, 5.15)            # stepped parapet shoulder N
    EB = ([18.3,-3.6],[18.3,-0.9])
    # limestone surround + recessed door + oval transom
    B.rect(EB[0],EB[1],0.5,1.9,0.25,3.95,mat="trim",trim=False,mullions=0)
    B.door(EB[0],EB[1],0.5,w=1.25,h0=0.3,h1=2.75,double=False,transom=False)
    # oval transom: flattened disc approximated by disc + trim ring
    B.rect(EB[0],EB[1],0.5,1.45,3.18,3.72,mat="trim",trim=False,mullions=0)
    B.disc(EB[0],EB[1],0.5,1.25,3.45,"accent",0.10,ring=True,seg=18)
    B.steps(EB[0],EB[1],0.5,w=2.2,top=0.3,n=2)
    # simulated buttresses: flanking entry + facade corners, turreted caps
    B.c = (5.0,-2.25)
    for y in (-9.85,-4.15, -0.35, 5.35):
        B.box("wall", 17.45, 17.95, y-0.42, y+0.42, 0, 4.95)
        B.box("trim", 17.4, 18.02, y-0.5, y+0.5, 4.95, 5.22)       # turreted coping cap
        B.box("wall", 17.55, 17.9, y-0.26, y+0.26, 5.22, 5.62)    # small turret pinnacle
        B.box("trim", 17.5, 17.95, y-0.32, y+0.32, 5.62, 5.78)
    # wing windows: paired tall casements w/ leaded transoms, limestone surrounds
    for yc in (-7.6,-5.9, 1.6, 3.4):   # two pairs flanking entry (photo)
        B.rect(E[0],E[1],ey(yc),1.05,1.05,3.35,mullions=1)
        B.rect(E[0],E[1],ey(yc),1.05,3.42,3.95,mat="accent",trim=True,mullions=2)  # leaded transom
    # three-part casement near each corner (text)
    for yc in (-8.9, 4.55):
        B.rect(E[0],E[1],ey(yc),0.8,1.15,3.2,mullions=0)
    # --- south side elevation: smaller casements receding west (photo left)
    S = ([17.45,-10.3],[-15.0,-10.0]); B.c = (1.0,0.0)
    for t in (0.12,0.26,0.42,0.58,0.74,0.88):
        B.rect(S[0],S[1],t,0.95,1.35,3.15,mullions=1)
    B.strip(S[0],S[1],4.28,4.6,"wall",0.14)
    # --- north side of main block + garage: garage doors north, small windows
    N = ([4.4,5.8],[17.45,5.8]); B.c = (10.0,0.0)
    for t in (0.25,0.55,0.82):
        B.rect(N[0],N[1],t,1.0,1.4,3.2,mullions=1)
    GN = ([-14.85,12.35],[4.4,12.35]); B.c = (-5.0,6.0)
    for t in (0.22,0.5,0.78):   # overhead garage doors (inferred, noncontributing)
        B.rect(GN[0],GN[1],t,3.2,0.15,2.75,mat="accent",trim=True,mullions=3)
    GE = ([4.4,12.35],[4.4,5.8])
    B.door(GE[0],GE[1],0.5,w=1.0,h0=0.15,h1=2.4,transom=False)
    # west rear: plain, few windows + service door
    W = ([-15.0,-10.0],[-14.85,12.35]); B.c = (0.0,1.0)
    for t in (0.2,0.45,0.7):
        B.rect(W[0],W[1],t,0.95,1.4,3.0,mullions=0)
    B.door(W[0],W[1],0.88,w=1.1,h0=0.15,h1=2.5,transom=False)
    # small roof vents / chimney behind parapet
    B.chimney(2.0, 2.0, 4.6, 5.9, w=0.75)
    B.box("accent", -10.5,-9.7, 0.0,0.8, 4.15, 4.95)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Dokken--Nelson Funeral Home", GERS, B,
      [0.52,0.33,0.26,1],[0.34,0.33,0.32,1],[0.16,0.20,0.24,1],4.6,6.15,
      "Manual bespoke from nomination text + Photos p.1 viewed (looking W). Neo-Gothic Revival brick, flat built-up roof, projecting entry bay with oval transom + limestone surround, buttresses with turreted coping, paired leaded casements, wing parapet 4.6m entry 6.15m by photo proportion (area-default 5.0m superseded). Footprint L 32.7x22.9m includes west additions + NW noncontributing garage merged; modeled lower and flagged. No generator, no photo textures, sign lettering omitted.",
      texture="brick")
