#!/usr/bin/env python3
"""Friday's Station (US 50 between Kingsbury Grade and Loop Rd., Stateline).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1860 Friday's Station 2.5-story frame Greek Revival inn, horizontal siding cornerboards, shingled gable boxed cornice eave returns, 2 interior wood chimneys, two-tier verandah shed roof full length square posts criss-cross balustrade 2nd, 6/6 sash shutters, central entry sidelights pilasters cornice. Log blacksmith/stable rear not modelled (Photo 1).
MATCH: NAME-EXACT reassignment: 92a1e00e 'Friday's Station' 196.8m2 at 186.2m; NRHP point offset, all other candidates score 0. Chosen GERS 92a1e00e-6b91-4329-8337-87756ea04104 v1, 196.8 m2,
dist 186.2 m, score 25.0, sources ['OpenStreetMap'], evidence ["name-sim 1.00 'Friday's Station'"].
Anchor = footprint ring vertex-mean (-119.935805775, 38.96566305), never NRHP point.
Frame u at 57 deg (footprint long axis), front -v. Heights eave 6.6 /
total 9.4 m from text/photos/Overture height None.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="86003259"; NAME="Friday's Station"; GERS="92a1e00e-6b91-4329-8337-87756ea04104"
ANG=57; EAVE=6.6; TOTAL=9.4
WALL=[0.92, 0.88, 0.8, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.45, 0.34, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-119.935805775, 38.96566305)
FOOTPRINTS=[
 {'gersId': '92a1e00e-6b91-4329-8337-87756ea04104', 'version': 1, 'outline': [[-119.9356952, 38.965688], [-119.935823, 38.9657516], [-119.9359163, 38.9656381], [-119.9357886, 38.9655745], [-119.9356952, 38.965688]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008cc11e6ee2fb5dc0e01115aa9b7b43400ef62686e4fb5dc0a30799bf9d7b4340c6127b0de6fb5dc0c3a27d079a7b43400e3edef5e3fb5dc000adf9f1977b43408cc11e6ee2fb5dc0e01115aa9b7b4340",-119.935805775,38.96566305)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: two-tier verandah. Anchor note: name-exact match 186 m from
    # NRHP point; anchor = footprint vertex-mean, offset documented in README.
    s.box(-7.17,7.17,-6.30,6.31,0,0.35,mat='trim')
    s.walls(-6.92,6.92,-6.05,6.06,0.35,6.60)
    s.roof_gable(-6.92,6.92,-6.05,6.06,6.60,9.40,axis='u',over=0.45)
    for cx,cy in [(-6.92,-6.05),(6.92,-6.05),(6.92,6.06),(-6.92,6.06)]:
        s.box(cx-0.16,cx+0.16,cy-0.16,cy+0.16,0.35,6.60,mat='trim')  # cornerboards
    s.band(-6.92,6.92,-6.05,6.06,6.15,6.60,mat='trim',off=0.11)  # boxed cornice
    for u in [-6.92,6.92]: s.box(u-0.55,u+0.55,-6.45,-5.65,6.15,6.60,mat='trim')  # eave returns
    for t in [0.14,0.32,0.68,0.86]:
        for h0,h1 in [(0.95,2.85),(3.95,5.85)]:
            s.win(((6.92,-6.05),(-6.92,-6.05)),t,1.05,h0,h1,'rect')  # 6/6 sash
            u=6.92-13.84*t
            s.box(u-0.85,u-0.58,-6.22,-6.08,h0,h1,mat='accent'); s.box(u+0.58,u+0.85,-6.22,-6.08,h0,h1,mat='accent')  # shutters
    for t in [0.3,0.7]:
        s.win(((-6.92,-6.05),(-6.92,6.06)),t,1.05,1.0,2.85,'rect')
        s.win(((6.92,6.06),(6.92,-6.05)),t,1.05,1.0,2.85,'rect')
    s.win(((6.92,-6.05),(-6.92,-6.05)),0.5,1.35,0.35,2.85,'door')
    for du in [-1.05,1.05]: s.win(((6.92,-6.05),(-6.92,-6.05)),0.5-du/13.84,0.42,0.95,2.85,'rect')  # sidelights
    for du in [-1.45,1.45]: s.box(du-0.14,du+0.14,-6.30,-6.05,0.35,3.15,mat='trim')  # entry pilasters
    s.box(-1.75,1.75,-6.38,-6.05,3.15,3.45,mat='trim')  # entry cornice
    # two-tier verandah full length
    s.box(-6.92,6.92,-8.45,-6.05,0.30,0.55,mat='trim')  # lower deck
    s.box(-6.92,6.92,-8.45,-6.05,3.45,3.70,mat='trim')  # balcony floor (tier break)
    s.roof_shed_v(-6.92,6.92,-8.45,-6.05,6.05,6.60,over=0.3)  # verandah shed roof
    for u in [-6.6,-3.3,0.0,3.3,6.6]:
        s.box(u-0.14,u+0.14,-8.34,-8.06,0.55,3.45,mat='trim')  # square posts lower
        s.box(u-0.14,u+0.14,-8.34,-8.06,3.70,6.05,mat='trim')  # square posts upper
    s.rail(((-6.92,-8.30),(6.92,-8.30)),3.70,4.65,n=28)  # criss-cross balustrade (dense rail)
    s.rail(((-6.92,-8.30),(6.92,-8.30)),0.55,1.40,n=20)
    s.chimney(-5.12,0.0,6.60,10.15,0.8,mat='accent'); s.chimney(5.12,0.0,6.60,10.15,0.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6/total 9.4 m from Section 7/photos; Overture height None. Match: NAME-EXACT reassignment: 92a1e00e 'Friday's Station' 196.8m2 at 186.2m; NRHP point offset, all other candidates score 0",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
