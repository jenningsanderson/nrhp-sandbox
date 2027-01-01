#!/usr/bin/env python3
"""Brown, David W., House (80000875), 2303 E. Dartmouth Ave., Englewood, Colorado.
Evidence: Nomination + Photo 1 viewed: three-story house horizontal emphasis, closed south veranda open east veranda north porte-cochere, long bracketed eaves all stories, turret with conical roof casement windows, varied double-hung fenestration, six fireplaces, 18 rooms ballroom third story.
MATCH: assumptive nearest score26 dist14m 233m2; 338m2 candidate at 15m close alternative — ambiguity flagged, nearest chosen.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.6deg, W=14.7m D=17.2m centred CU=-0.42 CV=-3.39 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80000875"; NAME='Brown, David W., House'; GERS="9af27a91-3a91-4138-9709-e97abcbeba9c"
ANG=89.6; EAVE=9.2; TOTAL=12.4; W=14.7; D=17.2; CU=-0.42; CV=-3.39
WALL=[0.55, 0.4, 0.3, 1]; ROOF=[0.34, 0.3, 0.28, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-104.96132247999999,39.66056133)
FOOTPRINTS=[
 {'gersId': '9af27a91-3a91-4138-9709-e97abcbeba9c', 'version': 1, 'outline': [[-104.9613825, 39.6606171], [-104.961383, 39.660541], [-104.9613522, 39.6605407], [-104.9613522, 39.6605343], [-104.9613437, 39.6605343], [-104.9613441, 39.6604912], [-104.9611834, 39.6604904], [-104.9611822, 39.6606232], [-104.9613507, 39.6606241], [-104.9613508, 39.660617], [-104.9613825, 39.6606171]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000B000000971C774A873D5AC0D5D6E3198FD443408BFB8F4C873D5AC06555849B8CD4434002BC60CB863D5AC0A61600998CD4434002BC60CB863D5AC0713150638CD44340CDEDB9A7863D5AC0713150638CD44340F76C67A9863D5AC0DDA5C3F98AD44340511D6107843D5AC036A90DF38AD44340D49F5802843D5AC04C7D0F4D8FD44340261F16C5863D5AC087399C548FD44340F17E81C5863D5AC040170D198FD44340971C774A873D5AC0D5D6E3198FD44340",-104.96132247999999,39.66056133)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,4.0,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=5; SB=4
    for i,(h0,h1) in enumerate([(0.9, 2.52), (4.07, 5.58), (7.13, 8.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.cyl(CU-W2+2.2,CV+D2-2.2,2.2,0,10.6)
    s.cone(CU-W2+2.2,CV+D2-2.2,2.6,10.6,13.6)
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+2.2,3.0,3.25,mat='roof')
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+2.2,6.1,6.35,mat='roof')
    for u in (CU-W2+0.6,CU,CU+W2-0.6): s.column(u,CV+D2+2.0,0.4,6.1,0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 8.0m below 3-story eave/photo; form-based.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
