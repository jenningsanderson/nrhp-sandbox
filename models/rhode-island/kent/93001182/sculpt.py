#!/usr/bin/env python3
"""Wilson--Winslow House (93001182), Coventry, Kent County, RI.
Evidence: Wilson-Winslow ca.1812: 2.5-story wood clapboard post-and-beam, granite ashlar foundation, facing south, main five bays x two bays, 1-story two-bay west addition (1950s bow/screened porch rear), 1.5-story ell east approx20x17ft, attached outbuildings/barn east, pedimented centre entrance fluted pilasters semicircular fanlight dentils, 12/12 sash splayed lintels first floor, dentil eaves cornice mitred around 2nd windows, centre chimney. Photo ph-01 south front+west side: paired windows, dark door, large chimney, west addition left, barn right.
Match: Chosen dccdcf7d score90 point-in-footprint dist0 area241.8, long string main+west addition+east ell+barn converges. Identity: confident, merged complex; barn modelled lower east.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="93001182"; NAME="Wilson--Winslow House"; GERS="dccdcf7d-1184-4750-b72b-5087f8c4d463"
ANG=2; EAVE=6.1; TOTAL=8.8
WALL=[0.9, 0.88, 0.82]; ROOF=[0.27, 0.26, 0.25]; ACCENT=[0.50, 0.42, 0.36]; TEXTURE="clapboard"
ANCHOR=(-71.67845455, 41.68602048)
FOOTPRINTS=[
 {'gersId': 'dccdcf7d-1184-4750-b72b-5087f8c4d463', 'version': 4, 'outline': [[-71.6786855, 41.6859558], [-71.6784927, 41.6859616], [-71.6784946, 41.6859976], [-71.678275, 41.6860043], [-71.6782768, 41.6860363], [-71.6783758, 41.6860333], [-71.6783775, 41.6860633], [-71.6784391, 41.6860614], [-71.6784384, 41.6860494], [-71.6786901, 41.6860418], [-71.6786855, 41.6859558]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000003eb14e956feb51c032c04f66cdd74440c944a56c6ceb51c0ea27f796cdd74440ce609d746ceb51c03791f4c4ced7444071ac8bdb68eb51c02bb528fdced74440ad6818e368eb51c0362f9809d0d7444076d954826aeb51c0c5bb6df0cfd74440e73576896aeb51c0303e16ecd0d74440f9b4d48b6beb51c0240626dcd0d744407016e5886beb51c060387c77d0d744409de799a86feb51c03058bb37d0d744403eb14e956feb51c032c04f66cdd74440",-71.67845455,41.68602048)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing: main, west addition, east ell, attached barn
    # stage-5 main shortened to footprint step u=-3.4; east ell reassigned
    s.walls(-12.5,-3.4,-6.5,3.1,0,6.1); s.roof_gable(-12.5,-3.4,-6.5,3.1,6.1,8.8,axis="u")
    s.walls(-19.5,-12.5,-6.5,3.0,0,3.3); s.roof_hip(-19.5,-12.5,-6.5,3.0,3.3,4.5,2.2)
    s.walls(-3.4,6.6,-2.4,3.1,0,4.4); s.roof_gable(-3.4,6.6,-2.4,3.1,4.4,6.4,axis="u")
    s.walls(1.5,6.6,3.1,4.5,0,4.4); s.box(1.4,6.7,3.0,4.6,4.4,4.65,mat="roof")
    s.walls(6.6,14.9,-2.3,1.2,0,4.0); s.roof_gable(6.6,14.9,-2.3,1.2,4.0,6.4,axis="u")
    # STAGE2
    for u in (-11.35,-9.95,-5.95,-4.55):  # five bays: paired windows + centre door u=-7.95
        s.win(((-12.5,-6.5),(-3.4,-6.5)),(u+12.5)/9.1,0.9,1.05,3.15,mat="roof")
        s.win(((-12.5,-6.5),(-3.4,-6.5)),(u+12.5)/9.1,0.9,3.85,5.85,mat="roof")
    s.win(((-12.5,-6.5),(-3.4,-6.5)),0.5,1.2,0.4,2.8,"door",mat="roof"); s.win(((-12.5,-6.5),(-3.4,-6.5)),0.5,1.05,2.9,3.6,"arch",mat="roof")
    for v in (-4.5,-1.7,1.1):
        s.win(((-12.5,3.1),(-12.5,-6.5)),(v+6.5)/9.6,0.9,3.85,5.85,mat="roof"); s.win(((-3.4,-6.5),(-3.4,3.1)),(v+6.5)/9.6,0.9,3.85,5.85,mat="roof")
    for u in (-17.8,-15.2,-13.6): s.win(((-19.5,-6.5),(-12.5,-6.5)),(u+19.5)/7.0,1.15,0.8,2.9,mat="roof")
    for u in (-1.8,0.6,3.6,5.6):
        s.win(((-3.4,-2.4),(6.6,-2.4)),(u+3.4)/10.0,0.9,0.9,2.8,mat="roof"); s.win(((-3.4,-2.4),(6.6,-2.4)),(u+3.4)/10.0,0.8,3.35,4.25,mat="roof")
    for u in (2.8,5.2):
        s.win(((1.5,4.5),(6.6,4.5)),(u-1.5)/5.1,0.9,0.9,2.8,mat="roof"); s.win(((1.5,4.5),(6.6,4.5)),(u-1.5)/5.1,0.8,3.35,4.25,mat="roof")
    s.win(((-3.4,-2.4),(6.6,-2.4)),0.62,1.0,0.3,2.5,"door",mat="roof")
    for u in (8.5,11.0,13.5): s.win(((6.6,-2.3),(14.9,-2.3)),(u-6.6)/8.3,0.95,1.0,2.7,mat="roof")
    s.win(((14.9,-2.3),(14.9,1.2)),0.5,1.8,0.2,2.8,"door",mat="roof")
    s.chimney(-7.95,-1.7,7.8,9.7,w=1.15,mat="accent")
    s.steps(((-12.5,-6.5),(-3.4,-6.5)),0.5,w=1.9,top=0.4,n=3)
    # STAGE3
    s.band(-12.5,-3.4,-6.5,3.1,5.82,6.12,mat="trim",off=0.09); s.band(-12.5,-3.4,-6.5,3.1,0,0.55,mat="accent",off=0.07)
    s.brackets(((-12.5,-6.5),(-3.4,-6.5)),5.82,n=12)
    for u in (-8.85,-7.05): s.box(u-0.13,u+0.13,-6.72,-6.48,0.4,3.2,mat="trim")
    s.pyramid(-7.95,-6.9,1.1,0.45,3.65,4.3,mat="trim")
    # stage-5 west bow/screened porch (rear), splayed lintels, granite bands
    s.cyl(-16.0,3.0,1.6,0,0.7,mat="wall",seg=14); s.cyl(-16.0,3.0,1.55,0.7,2.6,mat="roof",seg=14)
    s.cyl(-16.0,3.0,1.75,2.6,2.85,mat="roof",seg=14)
    for u in (-17.2,-16.0,-14.8): s.box(u-0.06,u+0.06,4.42,4.62,0.7,2.6,mat="trim")
    for u in (-11.35,-9.95,-5.95,-4.55): s.box(u-0.68,u+0.68,-6.7,-6.44,3.18,3.42,mat="trim")
    s.band(-19.5,-12.5,-6.5,3.0,0,0.5,mat="accent",off=0.06); s.band(-3.4,6.6,-2.4,3.1,0,0.5,mat="accent",off=0.06)
    for u in (9.5,12.5): s.win(((6.6,-2.3),(14.9,-2.3)),(u-6.6)/8.3,0.8,3.3,4.6,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.1m/ridge 8.8m 2.5 stories; Overture h4.70 under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
