#!/usr/bin/env python3
"""Gen. Nathanael Greene Homestead (71000014), Coventry, Kent County, RI.
Evidence: 1774 (nomination) 2.5-storey five-bay rectangular clapboard farmhouse, two interior brick chimneys, random granite ashlar foundation, centre-hall four-room plan (Section 7).
Evidence: Facing east (front NE in footprint frame): central entrance eight-panel door+transom, fluted pilasters, triangular pediment dentils+fan motif; 12-light sash, second-storey windows capped by broken-out main cornice front/rear.
Evidence: Photo: white clapboard, chimneys near both ridge ends, gable end three bays + two attic windows, stone foundation. Also known as Spell Hall.
Match: Chosen cae454ce named 'Spell Hall' in Overture (= Greene Homestead's historic name), score 30.0 polygon-overlap 1.00 area 127.7m2 (11.7x11.0m in rotated frame, 5 bays x 2 deep); margin by name identity over 3b20c550 ML blob south (77.9m2, irregular, too small) and named barn e9d583ea. Identity: confident by name, flagged polygon-match (117.4m from NRHP point, inside nominated polygon).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 115 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials,
stage-5 judge fixes (candidate; stage-4 was the judge gate)."""
import sys
from pathlib import Path
REF="71000014"; NAME="Gen. Nathanael Greene Homestead"; GERS="cae454ce-40ed-4563-ac6d-927c0044d5ce"
ANG=115; EAVE=6.1; TOTAL=9.9
WALL=[0.93, 0.91, 0.86]; ROOF=[0.37, 0.35, 0.33]; ACCENT=[0.42, 0.31, 0.25]; TEXTURE="clapboard"
ANCHOR=(-71.5440491, 41.69427335)
FOOTPRINTS=[
 {'gersId': 'cae454ce-40ed-4563-ac6d-927c0044d5ce', 'version': 2, 'outline': [[-71.5439591, 41.6942463], [-71.5440188, 41.6943422], [-71.5441391, 41.6943004], [-71.5440794, 41.6942045], [-71.5439591, 41.6942463]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002437d439d0e251c03cef1010ddd84440309a3a34d1e251c0c99d8834e0d8444064becd2cd3e251c0c4cce3d5ded84440595b6732d2e251c0361e6cb1dbd844402437d439d0e251c03cef1010ddd84440",-71.5440491,41.69427335)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing (u NW along front, v SW inward; front face v=-5.5)
    # footprint is genuinely near-square (11.7x11.0 m, name-confirmed); sharpen
    # gable (steeper ridge, tight overhang, ridge cap) so it cannot read as hip
    s.walls(-5.85,5.85,-5.5,5.5,0,6.1); s.roof_gable(-5.85,5.85,-5.5,5.5,6.1,9.9,axis="u",over=0.16)
    s.box(-6.0,6.0,-0.14,0.14,9.82,10.02,mat="trim")
    # stage-2 identity/openings: 5-bay front
    for u in (-4.6,-2.3,2.3,4.6):
        s.win(((-5.85,-5.5),(5.85,-5.5)),(u+5.85)/11.7,1.05,1.25,3.45); s.win(((-5.85,-5.5),(5.85,-5.5)),(u+5.85)/11.7,1.05,4.05,5.95)
        s.win(((-5.85,5.5),(5.85,5.5)),(u+5.85)/11.7,1.05,1.25,3.45); s.win(((-5.85,5.5),(5.85,5.5)),(u+5.85)/11.7,1.05,4.05,5.95)
    s.win(((-5.85,-5.5),(5.85,-5.5)),0.5,1.05,4.05,5.95); s.win(((-5.85,5.5),(5.85,5.5)),0.5,1.05,1.25,3.45)
    s.win(((-5.85,-5.5),(5.85,-5.5)),0.5,1.35,0.15,2.9,"door")
    s.win(((-5.85,-5.5),(5.85,-5.5)),0.5,1.15,2.9,3.5,"arch")  # fan-motif transom
    for du in (-0.28,0,0.28): s.box(du-0.035,du+0.035,-5.62,-5.48,2.92,3.42,mat="trim")  # fan rays
    for du in (-1.02,1.02):  # fluted pilasters + capitals
        for f in (-0.1,0,0.1): s.box(du+f-0.045,du+f+0.045,-5.68,-5.5,0.15,3.5,mat="trim")
        s.box(du-0.2,du+0.2,-5.72,-5.48,3.5,3.68,mat="trim")
    for i in range(11): s.box(-1.05+i*0.21-0.06,-1.05+i*0.21+0.06,-5.78,-5.52,3.68,3.84,mat="trim")  # dentils
    s.box(-1.25,1.25,-5.82,-5.48,3.84,3.96,mat="trim")
    s.roof_gable(-1.25,1.25,-5.95,-5.45,3.96,4.55,axis="v",over=0.06)
    s.steps(((-5.85,-5.5),(5.85,-5.5)),0.5,w=2.0,top=0.5,n=3)
    for v in (-3.4,0,3.4):
        s.win(((5.85,-5.5),(5.85,5.5)),(v+5.5)/11,0.95,1.25,3.45); s.win(((5.85,-5.5),(5.85,5.5)),(v+5.5)/11,0.95,4.05,5.95)
        s.win(((-5.85,-5.5),(-5.85,5.5)),(v+5.5)/11,0.95,1.25,3.45); s.win(((-5.85,-5.5),(-5.85,5.5)),(v+5.5)/11,0.95,4.05,5.95)
    for v in (-1.4,1.4):
        s.win(((5.85,-5.5),(5.85,5.5)),(v+5.5)/11,0.75,6.8,8.15); s.win(((-5.85,-5.5),(-5.85,5.5)),(v+5.5)/11,0.75,6.8,8.15)
    s.chimney(-3.9,0,8.5,10.2,w=1.0,mat="accent"); s.chimney(3.9,0,8.5,10.2,w=1.0,mat="accent")
    s.band(-5.85,5.85,-5.5,5.5,0,0.85,mat="accent",off=0.09)  # granite ashlar foundation
    for u in (-5.85,5.85):
        for v in (-5.5,5.5): s.box(u-0.14,u+0.14,v-0.14,v+0.14,0.85,5.85,mat="trim")  # cornerboards
    for u in (-5.85,5.85): s.box(u-0.1,u+0.1,-5.65,-5.35,5.55,6.1,mat="trim")  # cornice returns
    s.band(-5.85,5.85,-5.5,5.5,5.85,6.1,mat="trim",off=0.1)
    for u in (-4.6,-2.3,0,2.3,4.6): s.box(u-0.68,u+0.68,-5.66,-5.48,5.95,6.12,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.1m/ridge 9.3m from 2.5 storeys in nomination/photo; Overture height 5.67m close to eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
