#!/usr/bin/env python3
"""Mt. Zion Methodist Church (100001029), 11191 Cty. Rd. 741, Philadelphia.
Evidence: 1966/1971 L-shaped one-story brick-veneer concrete-block church, cross-gable asphalt-shingle roof, soldier-course eave band, three-bay east sanctuary facade with tall central aluminum window in white stucco band, aluminum pyramid spire on square base at ridge, fellowship/office wing. Section 7 + exterior photos in Text PDF viewed (Photos PDF not digitized separately).
MATCH: NPS point ~3.7 km SW; nomination coords 32.781389,-88.991389 give OSM footprint named 'Mount Zion Church' at point, area ~542 m2. Fresh Overture fetch, flagged reassigned. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at -90deg, +v toward front (0deg from east). Blocks (ou,ov,W,D,eave,roof): [(10, -6, 20, 13, 5.2, 'gable_u'), (-8, 0, 16, 16, 3.8, 'gable_u')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='100001029'; NAME='Mt. Zion Methodist Church'; GERS='46e19e0d-8a82-4cba-a366-eb69f39e7c5e'
ANG=-90; EAVE=5.2; TOTAL=13.2; W=20; D=13
WALL=[0.62, 0.3, 0.24, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE='brick'  # dark glass
ANCHOR=(-88.9915379,32.7816519)
FOOTPRINTS=[
 {'gersId': '46e19e0d-8a82-4cba-a366-eb69f39e7c5e', 'version': 1, 'outline': [[-88.9916659, 32.7817845], [-88.9917295, 32.7814991], [-88.9915081, 32.7814642], [-88.9914889, 32.7815501], [-88.9915794, 32.7815644], [-88.9915564, 32.7816676], [-88.9915088, 32.7816601], [-88.9914982, 32.781708], [-88.991471, 32.7817038], [-88.9914652, 32.7817298], [-88.991494, 32.7817344], [-88.9914891, 32.7817566], [-88.9916659, 32.7817845]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000bd434074773f56c08602b683116440409f3e027f783f56c03d2d9a290864404006ce63de743f56c056ffd6040764404035f6db8d743f56c0bfd76bd509644040ca987109763f56c0e3db604d0a644040ed88f9a8753f56c0e12b15af0d6440408f6c53e1743f56c0470b2b700d644040bec2ddb4743f56c0c382fb010f644040adfbc742743f56c05814c0de0e644040d047742a743f56c081a7dab80f644040890b40a3743f56c03f1471df0f644040cab5b28e743f56c05137ab9910644040bd434074773f56c08602b68311644040',-88.9915379,32.7816519)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (footprint-rooted documented blocks)
    s.walls(0.0,20.0,-12.5,0.5,0,5.2)
    s.roof_gable(0.0,20.0,-12.5,0.5,5.2,8.8,axis='u',over=0.35)
    s.walls(-16.0,0.0,-8.0,8.0,0,3.8)
    s.roof_gable(-16.0,0.0,-8.0,8.0,3.8,6.0,axis='u',over=0.35)
    # Openings/features (bay rhythm from nomination/photos)
    F=((0.0,0.5),(20.0,0.5)); Bk=((20.0,-12.5),(0.0,-12.5))
    Lf=((0.0,-12.5),(0.0,0.5)); Rt=((20.0,0.5),(20.0,-12.5))
    for t in [0.167, 0.833]: s.win(F,t,1.1,0.9,4.7)  # sanctuary side bays
    s.box(8.55,11.45,0.5,0.6,0.55,5.05,mat="trim")  # white stucco band (photo p.37)
    s.win(((8.55,0.62),(11.45,0.62)),0.5,1.75,0.9,4.85)  # tall central aluminium window, dark glass
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        s.win(Lf,t,0.95,0.90,4.70,'rect'); s.win(Rt,t,0.95,0.90,4.70,'rect')
        s.win(Bk,t,0.95,0.90,4.70,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((-16.0,8.0),(0.0,8.0)),t,0.8,1.45,2.9)  # smaller wing windows
    s.win(((-16.0,8.0),(0.0,8.0)),0.5,1.3,0.15,2.55,"door")
    # Details (porch, chimneys, documented features)
    s.box(9.25,10.75,-4.65,-3.15,6.6,7.5,mat="trim")  # square spire base at ridge
    s.pyramid(10,-3.9,0.82,0.82,7.5,13.2,mat="trim")  # Stage-5: tall thin pyramid spire, not a short cone
    s.box(9.93,10.07,0.5,0.64,5.7,7.0,mat="trim")  # cross in sanctuary gable
    s.box(9.58,10.42,0.5,0.64,6.45,6.62,mat="trim")
    s.band(0.0,20.0,-12.5,0.5,4.8500000000000005,5.15,mat="trim",off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
