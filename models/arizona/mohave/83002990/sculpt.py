#!/usr/bin/env python3
"""Mohave County Courthouse and Jail (83002990), 310 N. 4th St., Kingman.
Evidence: 1915 Neo-Classical two-story courthouse, rough-textured stone on smooth concrete foundation/plinth half-basement, pedimented Tuscan portico dominating facade, flat roof parapet, grouped windows each bay (3 double-hung 1-light, wide flanked by narrow), entry 3 bays flanked by 2-bay wings, small balcony iron railing over entry, central domed skylight. Jail (1909, east) is second contributing building, not in this footprint. Photos 1+3 viewed.
MATCH: Named 'Mohave County Court House' point-in score110.7 area658.8m2. Complex: courthouse modelled; jail east not modelled (separate footprint). Superior Court candidates rejected (later building). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24.2m at 83.6deg, v depth 32.8m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002990"; NAME="Mohave County Courthouse and Jail"; GERS="b856bdbc-1c76-4808-9851-27edd2d7f020"
ANG=83.6; EAVE=8.2; TOTAL=10.6; W=24.2; D=32.8
WALL=[0.7, 0.64, 0.55, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="stone"
ANCHOR=(-114.05267313,35.19209323)
FOOTPRINTS=[
 {'gersId': 'b856bdbc-1c76-4808-9851-27edd2d7f020', 'version': 1, 'outline': [[-114.0527456, 35.1921804], [-114.0528396, 35.192189], [-114.0528604, 35.1920368], [-114.0527639, 35.192028], [-114.0527699, 35.1919838], [-114.0526013, 35.1919684], [-114.0525948, 35.1920166], [-114.0525016, 35.1920081], [-114.0524818, 35.1921543], [-114.0525896, 35.1921641], [-114.0525864, 35.1921875], [-114.0527427, 35.1922018], [-114.0527456, 35.1921804]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000081c0142f60835cc052770a5e99984140c27b58b961835cc052d32ea6999841403950961062835cc072d06fa994984140343ad67b60835cc049f59d5f94984140a5ad009560835cc0502ed7ec9298414089ced7d15d835cc0c7eea76b92984140237c94b65d835cc002a5fcff9398414036bfab2f5c835cc09708afb893984140a7a89fdc5b835cc094241983989841400607c5a05d835cc08e7b4ed598984140b80d59935d835cc09a9999999998414093e6ea2260835cc0bd9d8e119a98414081c0142f60835cc052770a5e99984140",-114.05267313,35.19209323)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.18,EAVE,mat='roof'); s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat='wall',off=0.06)  # flat roof + parapet
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.18,1.3,1.4,3.4,'rect')
    s.win(F,0.35,1.3,1.4,3.4,'rect')
    s.win(F,0.65,1.3,1.4,3.4,'rect')
    s.win(F,0.82,1.3,1.4,3.4,'rect')
    s.win(F,0.18,1.3,4.8,7.2,'rect')
    s.win(F,0.35,1.3,4.8,7.2,'rect')
    s.win(F,0.65,1.3,4.8,7.2,'rect')
    s.win(F,0.82,1.3,4.8,7.2,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.2,1.3,1.4,3.4,'rect')
    s.win(Lf,0.4,1.3,1.4,3.4,'rect')
    s.win(Lf,0.6,1.3,1.4,3.4,'rect')
    s.win(Lf,0.8,1.3,1.4,3.4,'rect')
    s.win(Lf,0.2,1.3,4.8,7.2,'rect')
    s.win(Lf,0.4,1.3,4.8,7.2,'rect')
    s.win(Lf,0.6,1.3,4.8,7.2,'rect')
    s.win(Lf,0.8,1.3,4.8,7.2,'rect')
    s.win(Rt,0.2,1.3,1.4,3.4,'rect')
    s.win(Rt,0.4,1.3,1.4,3.4,'rect')
    s.win(Rt,0.6,1.3,1.4,3.4,'rect')
    s.win(Rt,0.8,1.3,1.4,3.4,'rect')
    s.win(Rt,0.2,1.3,4.8,7.2,'rect')
    s.win(Rt,0.4,1.3,4.8,7.2,'rect')
    s.win(Rt,0.6,1.3,4.8,7.2,'rect')
    s.win(Rt,0.8,1.3,4.8,7.2,'rect')
    s.win(Bk,0.25,1.3,1.4,3.4,'rect')
    s.win(Bk,0.5,1.3,1.4,3.4,'rect')
    s.win(Bk,0.75,1.3,1.4,3.4,'rect')
    s.win(Bk,0.25,1.3,4.8,7.2,'rect')
    s.win(Bk,0.5,1.3,4.8,7.2,'rect')
    s.win(Bk,0.75,1.3,4.8,7.2,'rect')
    # Stage 3: materials/refinement + documented features
    # pedimented Tuscan portico at -v front end
    for i in range(4): s.column(-4.5+i*3.0,-D2-1.9,0.8,7.4,0.42,mat='trim')
    s.box(-6.2,6.2,-D2-2.6,-D2+0.2,7.4,8.1,mat='trim')
    s.prism([(-6.2,-D2-2.6),(6.2,-D2-2.6),(0,-D2-2.6)],8.1,8.1,mat='trim')  # pediment base line
    s.roof_gable(-6.2,6.2,-D2-2.6,-D2+0.2,8.1,10.3,axis='v',over=0.15,gable='trim')
    s.win(Bk,0.5,2.0,0.8,3.6,'door'); s.win(Bk,0.3,1.4,1.4,3.4); s.win(Bk,0.7,1.4,1.4,3.4)
    s.win(Bk,0.3,1.4,4.8,7.2); s.win(Bk,0.7,1.4,4.8,7.2)
    s.steps(Bk,0.5,w=4.5,top=0.8,n=4)
    s.cyl(0,2,2.6,8.2,9.0,mat='trim'); s.cone(0,2,2.9,9.0,10.6,mat='roof')  # domed skylight
    s.band(-W2,W2,-D2,D2,7.85,8.2,mat='trim',off=0.12)
    # Stage 5 fix: portico dominates; flat roof; grouped bays; plinth
    for i in range(6): s.column(-6.25+i*2.5,-D2-2.7,0.8,7.9,0.5,mat='trim')  # Tuscan columns, enlarged
    s.box(-7.6,7.6,-D2-3.5,-D2+0.2,7.9,8.55,mat='trim')  # entablature
    s.roof_gable(-7.6,7.6,-D2-3.5,-D2+0.2,8.55,10.45,axis='v',over=0.12,gable='trim')  # pediment
    s.box(-7.6,7.6,-D2-3.5,-D2+0.2,0,0.8,mat='trim')  # portico podium
    s.steps(Bk,0.5,w=6.5,top=0.8,n=5)
    s.band(-W2,W2,-D2,D2,0,1.15,mat='trim',off=0.14)  # smooth plinth vs rough stone above
    for h in (2.2,4.0,5.8): s.band(-W2,W2,-D2,D2,h,h+0.14,mat='accent',off=0.04)  # stone coursing
    s.box(-W2+1.2,W2-1.2,-D2+1.2,D2-1.2,EAVE,EAVE+0.22,mat='roof')  # recessed flat roof behind parapet
    for seg in (Lf,Rt):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.5,1.5,3.6); s.win(seg,t,1.5,4.9,7.3)  # grouped bay rhythm
    s.rail(((-2.2,-D2-0.55),(2.2,-D2-0.55)),4.35,5.15,n=9)  # balcony iron railing over entry
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 10.6m from nomination form stories + photo proportion; Overture height None not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
