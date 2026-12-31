#!/usr/bin/env python3
"""US Post Office--Hettinger (89001751), Hettinger, Adams County, ND.
Evidence: Starved Classicism, 1938-39; dark red wire-faced brick American bond, minimal limestone coping, poured-concrete foundation, composition (flat) roof.
Evidence: Main building nearly foursquare 60ft front x 58.5ft deep, loading dock extending north; wood double-hung 8/12 windows painted white, gently arched heads, limestone sills.
Evidence: Front very plain: fanlight over entry with keystone and header arch; granite entry steps, original light standards (site, not modelled).
Evidence: Rear photo: tall brick chimney, dock, tall side windows.
Match: Chosen 942e631c score48, 6.3m, name 'United States Post Office'; footprint 19.5x18.4m main + north dock, matching 60x58.5ft+dock.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="89001751"; NAME="US Post Office--Hettinger"; GERS="942e631c-499c-4928-9c18-c1e3b7d61cce"
ANG=0; EAVE=5.6; TOTAL=6.0
WALL=[0.27, 0.11, 0.09]; ROOF=[0.3, 0.28, 0.27]; ACCENT=[0.15, 0.16, 0.18]; TEXTURE="brick"
ANCHOR=(-102.6364121, 46.0014932125)
FOOTPRINTS=[
 {'gersId': '942e631c-499c-4928-9c18-c1e3b7d61cce', 'version': 2, 'outline': [[-102.6362911, 46.0013519], [-102.6362917, 46.0015182], [-102.6363654, 46.0015181], [-102.6363657, 46.0015853], [-102.6364475, 46.0015852], [-102.6364472, 46.0015179], [-102.6365444, 46.0015177], [-102.6365438, 46.0013514], [-102.6362911, 46.0013519]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000184f4efeb8a859c0cc248f4c2c004740d78dd200b9a859c0a5ac95bf310047409553f135baa859c010edbebe31004740f4723337baa859c0c2d375f233004740be874b8ebba859c02d149ff1330047405f68098dbba859c0e76d11bd31004740ed1cb924bda859c0bdee63bb310047402ede3422bda859c0e3665d482c004740184f4efeb8a859c0cc248f4c2c004740",-102.6364121,46.0014932125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing / stage-2 identity / stage-3 materials (folded final)

    s.walls(-10.2,9.35,-15.65,2.75,0,5.6); s.walls(-2.7,3.6,2.75,10.18,0,4.1)
    s.box(-10.35,9.5,-15.8,2.9,5.6,5.78,mat="roof")  # flat composition roof (stage-5); s.box(-2.95,3.85,2.6,10.4,4.1,4.4,mat="roof")
    s.band(-10.2,9.35,-15.65,2.75,5.25,5.6,mat="trim",off=0.1); s.band(-10.2,9.35,-15.65,2.75,0,0.85,mat="trim",off=0.05)

    for u in (-7.4,-3.9,3.1,6.6): s.win(((-10.2,-15.65),(9.35,-15.65)),(u+10.2)/19.55,1.25,1.5,4.15,"arch")
    s.win(((-10.2,-15.65),(9.35,-15.65)),( -0.4+10.2)/19.55,1.7,0.7,3.1,"door")
    s.win(((-10.2,-15.65),(9.35,-15.65)),(-0.4+10.2)/19.55,1.7,3.25,4.35,"arch")
    for v in (-12,-8,-4,0): s.win(((-10.2,-15.65),(-10.2,2.75)),(v+15.65)/18.4,1.25,1.5,4.15)
    for v in (-12,-8,-4): s.win(((9.35,2.75),(9.35,-15.65)),(2.75-v)/18.4,1.25,1.5,4.15)
    for u in (-7.5,6.8): s.win(((-10.2,2.75),(9.35,2.75)),(u+10.2)/19.55,1.25,1.5,4.15)
    s.win(((-2.7,10.18),(3.6,10.18)),0.5,2.6,0.5,3.2,"door")
    s.win(((-2.7,2.75),(-2.7,10.18)),0.5,2.2,0.5,3.0,"door")

    s.chimney(6.6,1.2,5.6,9.6,w=1.15,mat="wall")
    s.box(-0.75,-0.05,-15.95,-15.6,4.35,4.85,mat="trim")
    s.steps(((-10.2,-15.65),(9.35,-15.65)),(-0.4+10.2)/19.55,w=2.8,top=0.7,n=4)
    s.rail(((-2.2,-16.5),(1.4,-16.5)),0.7,1.6,n=7)
    s.band(-2.7,3.6,2.75,10.18,3.8,4.1,mat="trim",off=0.08)
    # stage-5 fix round (judge largest discrepancy; regression-checked vs stage-3)
    s.band(-10.2,9.35,-15.65,2.75,5.55,5.85,mat="trim",off=0.16)  # limestone coping
    for v in (-11.0,-6.5,-2.0,1.5):                         # flat-roof panel seams (not a hip)
        s.box(-10.1,9.25,v-0.09,v+0.09,5.78,5.86,mat="trim")
    for u in (-7.4,-3.9,3.1,6.6):                           # limestone sills
        s.box(u-0.8,u+0.8,-15.85,-15.6,1.28,1.5,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m from photo/Overture height 5.65m; parapet 6.0m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
