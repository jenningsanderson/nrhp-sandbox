#!/usr/bin/env python3
"""Wyoming Army National Guard Cavalry Stable, 401 Delaware St, Newcastle
(94000680), now Anna Miller Museum. Evidence: nomination Section 7 + Photos
(1994/1985, west side, east side+north rear, south entry detail).
Long narrow one-story rock-faced native sandstone, documented 31.5 ft wide
x 168 ft long (9.6 x 51.2 m), walls ~18 in thick, gable roof (tan asphalt
shingle) lower over stables than over caretaker residence at south end
(roofline changes after 25 ft); south facade symmetrical, central door with
transom, stone/concrete steps, porch roof, 1 double-hung 6-over-1 window
each side, parapet/false-front obscuring gable; long west side few windows,
double barn doors, new museum entrance; east side 2 sets barn doors, 3
stationary windows, caretaker windows 7-over-1; north tack-room door, covered
entry, 7 concrete steps; exposed eaves painted green on stable portion.
Match: top candidate 1461c782 (33x15 m E-W, unnamed, 25 m) REJECTED - wrong
orientation/size; reassigned to 2d8fd9dd named 'Anna Miller Museum',
52.3 m N-S x ~11.6 m, length matches documented 168 ft, name = current use
in nomination. Width modelled at documented 9.6 m (footprint ~2 m wider,
likely eaves/ML outline). Local u north along length, v west. Origin =
footprint vertex-mean. No arguments; writes candidate.gltf beside itself."""
FOOTPRINTS=[
 {'gersId': '2d8fd9dd-dc30-468b-9531-72cbb610ad81', 'version': 2, 'outline': [[-104.1928643, 43.8499391], [-104.1930061, 43.8499391], [-104.1929999, 43.849468], [-104.192852, 43.8494658], [-104.1928643, 43.8499391]]},
]
import math, sys
from pathlib import Path
REF="94000680"; NAME="Wyoming Army National Guard Cavalry Stable"
GERS="2d8fd9dd-dc30-468b-9531-72cbb610ad81"
ANG=91.0; EAVE=3.7; TOTAL=7.4
WALL=[0.70,0.60,0.46,1]; ROOF=[0.58,0.50,0.40,1]  # sandstone / tan asphalt shingle
ACCENT=[0.30,0.27,0.21,1]; TEXTURE="stone"  # weathered wood / dark glass; green eaves band below
ANCHOR=(-104.192930575,43.849703)
WKB="01030000000100000005000000384481e3570c5ac0bc0befcdcaec45406ddb41365a0c5ac0bc0befcdcaec454067a8401c5a0c5ac0d07f0f5ebbec4540f73deaaf570c5ac005099b4bbbec4540384481e3570c5ac0bc0befcdcaec4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# documented 51.2 long (u, south -25.6 .. north +25.6) x 9.6 wide (v, west +4.8)
U0,U1,V0,V1=-25.6,25.6,-4.8,4.8
RES=-18.0  # residence/stable break, 25 ft from south end

def barn_door(s,cu,v,sgn):
    """Wooden double barn doors: arched accent leaves + trim stiles/rails
    (not a black slab). sgn=+1 west face (v=V1), -1 east face (v=V0)."""
    seg=((cu-2.2,v),(cu+2.2,v)) if sgn>0 else ((cu+2.2,v),(cu-2.2,v))
    s.win(seg,0.5,3.1,0.1,3.25,"arch",mat="accent")
    vo=v+sgn*0.16
    for du in (-1.5,-0.75,0.0,0.75,1.5):  # vertical plank stiles
        s.box(cu+du-0.06,cu+du+0.06,min(v,vo),max(v,vo),0.15,3.0,"trim")
    for h in (0.55,1.65,2.75):            # horizontal rails
        s.box(cu-1.55,cu+1.55,min(v,vo),max(v,vo),h,h+0.14,"trim")

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    # Massing: residence (south, taller) + stable (north, lower),
    # gable roofs along u, south parapet false front, chimney.
    s.walls(U0,RES,V0,V1,0,4.5)
    s.roof_gable(U0,RES,V0,V1,4.5,6.9,axis="u",over=0.35,gable="wall")
    s.walls(RES,U1,V0,V1,0,EAVE)
    s.roof_gable(RES,U1,V0,V1,EAVE,6.0,axis="u",over=0.4,gable="wall")
    # South parapet false front, STEPPED as photographed (stage-5 largest
    # discrepancy): lower side sections, raised centre section.
    s.box(U0-0.35,U0+0.15,V0-0.25,-1.9,0,6.55,"wall")
    s.box(U0-0.35,U0+0.15,1.9,V1+0.25,0,6.55,"wall")
    s.box(U0-0.35,U0+0.15,-1.9,1.9,0,TOTAL,"wall")
    s.chimney(-21.5,0,6.2,8.0,w=1.0,mat="wall")   # stone chimney, residence (west photo)
    s.cyl(8.0,0,0.09,6.0,6.95,"accent",seg=8)     # thin metal flue, mid-stable (east photo)
    # Openings/features.
    # South facade (u=U0 face, parapet front): central door, window each side
    s.win(((U0-0.35,V1),(U0-0.35,V0)),0.5,1.15,0.55,3.15,"door")
    for v in (-2.9,2.9):
        s.win(((U0-0.35,v+1.4),(U0-0.35,v-1.4)),0.5,1.05,1.55,3.35,"rect")
    s.steps(((U0-0.35,V1),(U0-0.35,V0)),0.5,w=2.2,top=0.55,n=4)
    # No south porch roof in photos (only its wooden supports remain):
    # diagonal brackets flanking the door instead of slab+columns.
    for v in (-1.55,1.55):
        _a=s.T(U0-0.4,v); _b=s.T(U0-1.7,v)
        s.B.g.quad("accent",[_a[0],3.95,-_a[1]],[_b[0],3.3,-_b[1]],[_b[0],3.45,-_b[1]],[_a[0],4.1,-_a[1]])
    # West side (v=V1): residence windows, museum entry, barn doors, stable windows
    for u in (-23.5,-20.5):
        s.win(((u-1.3,V1),(u+1.3,V1)),0.5,1.0,1.6,3.4,"rect")
    s.win(((-16.5,V1),(-13.5,V1)),0.5,1.7,0.15,2.9,"door")       # new museum entrance
    barn_door(s,-3.5,V1,1)                                       # west double barn doors, wooden
    for u in (-11,2,12,21):                                      # 4 of 7 stationary windows (west)
        s.win(((u-1.1,V1),(u+1.1,V1)),0.5,1.05,2.15,3.15,"rect")
    # East side (v=V0): residence windows, 2 barn-door sets, 3 stationary windows
    for u in (-23.5,-20.5):
        s.win(((u+1.3,V0),(u-1.3,V0)),0.5,1.0,1.6,3.4,"rect")
    for u in (-8,8):
        barn_door(s,u,V0,-1)                                     # east 2 barn-door sets, wooden
    for u in (-13,0,16):                                         # 3 of 7 stationary windows (east)
        s.win(((u+1.1,V0),(u-1.1,V0)),0.5,1.05,2.15,3.15,"rect")
    # North tack-room door, covered entry, 7 steps
    s.win(((U1,V0),(U1,V1)),0.5,1.15,0.75,3.0,"door")
    s.box(U1,U1+1.9,-1.7,1.7,3.25,3.45,"roof")
    for v in (-1.55,1.55):
        s.column(U1+1.75,v,0.75,3.25,r=0.07,mat="trim")
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.0,top=0.75,n=7)
    # Materials/refinement: stone coping on parapet, lintel/sill
    # bands, green exposed-eave trim on stable, quarter-circle ornaments
    # flanking south door (discs), foundation plinth.
    s.box(U0-0.5,U0+0.3,-2.05,2.05,TOTAL-0.25,TOTAL,"trim")       # coping, raised centre
    s.box(U0-0.5,U0+0.3,V0-0.4,-1.75,6.3,6.55,"trim")            # coping, side sections
    s.box(U0-0.5,U0+0.3,1.75,V1+0.4,6.3,6.55,"trim")
    s.band(U0,U1,V0,V1,0,0.45,mat="trim",off=0.07)
    s.band(RES,U1,V0,V1,EAVE-0.28,EAVE,mat="accent",off=0.16)  # green eaves
    s.band(U0,RES,V0,V1,4.22,4.5,mat="trim",off=0.10)
    for v in (-1.6,1.6):  # quarter-circle ornaments flanking south door
        s.win(((U0-0.36,v+0.7),(U0-0.36,v-0.7)),0.5,0.7,3.55,4.25,"disc",mat="trim")
    for v in (-2.9,2.9):  # rock-faced lintels + lugsills, south windows
        s.box(U0-0.55,U0-0.3,v-0.7,v+0.7,3.35,3.58,"trim")
        s.box(U0-0.55,U0-0.3,v-0.7,v+0.7,1.32,1.55,"trim")
    for u in (-23.5,-20.5):  # rock-faced lintels, west residence windows
        s.box(u-0.75,u+0.75,V1,V1+0.12,3.4,3.62,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Stable eave 3.7 m/ridge 6.0 m, residence eave 4.5 m/ridge 6.9 m, south parapet 7.4 m, chimney 7.9 m; from Photos (documented plan 31.5x168 ft, no heights).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"heldReason":"pending-rejudge after stage-5 fix round; reassigned from 1461c782 to name-matched Anna Miller Museum 2d8fd9dd; footprint width exceeds documented 31.5ft; anchor unverified"}))
