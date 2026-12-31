#!/usr/bin/env python3
"""Castleberry Building (100006023), 102 South Main St., Salem.
Evidence: Nomination Text+Photos PDFs not digitized. Secondary sources: 1904 vernacular Romanesque limestone commercial building, dominant on Salem courthouse square, two-story (retail 1st, offices/storage 2nd), large arched windows front and north sides, corner lot, metal awning removed after 90+ years, iron balcony added in recent renovation. Stage-5 fix: invented south/east arched rhythm, parapet band and band course removed; only documented large arched windows on front (west) and north retained, bay count still inferred and flagged. No Mapillary within 400m.
MATCH: score 90.0 point-in-footprint area 420.3m2, margin 57 over adjacent Main St block south; 30.0x14.4m corner block, narrow west front on S Main, long north side. Identity high, detail evidence thin. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 30.0m at -1deg, v depth 14.4m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100006023"; NAME='Castleberry Building'; GERS="b59022ba-05ca-4dbb-93d0-3af2342cfddf"
ANG=-1; EAVE=8.0; TOTAL=8.6; W=30.0; D=14.4
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.22, 0.25, 0.27, 1]; TEXTURE="stone"
ANCHOR=(-91.82243963,36.37091210)
FOOTPRINTS=[
 {'gersId': 'b59022ba-05ca-4dbb-93d0-3af2342cfddf', 'version': 1, 'outline': [[-91.8222713, 36.370973], [-91.8226064, 36.3709784], [-91.8226063, 36.3708505], [-91.8222745, 36.3708465], [-91.8222713, 36.370973]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001f7ccd17a0f456c07959130b7c2f4240bd5e5095a5f456c0dec25f387c2f4240f3fee494a5f456c0469a7807782f42406d753925a0f456c004abeae5772f42401f7ccd17a0f456c07959130b7c2f4240",-91.82243963,36.37091210)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2+0.2,W2-0.2,-D2+0.2,D2-0.2,EAVE,EAVE+0.15,mat='roof')  # plain flat roof cap; parapet/cornice undocumented
    # Stage 2: openings/features
    F=((-W2,-D2),(-W2,D2)); N=((-W2,D2),(W2,D2)); Sseg=((W2,-D2),(-W2,-D2)); Bk=((W2,D2),(W2,-D2))
    s.win(F,0.5,2.0,0.2,3.6,'door')
    for t in (0.18,0.82):
        s.win(F,t,2.0,0.5,3.8,'arch'); s.win(F,t,1.7,4.6,7.4,'arch')
    s.win(F,0.5,1.7,4.6,7.4,'arch')
    for i in range(5):  # north large arches documented; count inferred, kept sparse/large
        t=0.12+i*0.19
        s.win(N,t,2.4,0.5,3.8,'arch'); s.win(N,t,2.0,4.6,7.4,'arch')
    # south/east elevations undocumented: left blank rather than invented arches
    # Stage 3: materials/refinement
    s.box(-W2-1.15,-W2,-4.8,4.8,3.95,4.15,mat='accent')  # iron balcony deck (recent)
    s.rail(((-W2-1.1,-4.8),(-W2-1.1,4.8)),4.15,5.05,n=16)
    s.steps(F,0.5,w=3.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0m/total 8.6m two tall commercial storeys + parapet, inferred; no Overture height.',photo_credit="NRHP nomination Text PDF (photos embedded where digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
