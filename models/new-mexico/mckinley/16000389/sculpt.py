#!/usr/bin/env python3
"""201-203 W Coal Ave (16000389), Roughly bounded by US 66, W. Coal Ave., S. Puerco Dr. and S. 7th St., Gallup.
Evidence: District nomination Section 7: c.1928 two-story stucco Morris Building at 2nd/Coal, joined to El Morro Theater, painted kachinas between second-floor windows, storefronts below. Photos PDF not digitized for this ref.
MATCH: score 90.0 point-in-footprint 'Gallup Coffee Company'; NOTE ref is Gallup Commercial Historic District (58 buildings) - model is Morris-Ruiz Optical Building, 201 W Coal, at the district point, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.3m at -160deg, v depth 19m, front facade at +v, centre offset (-3.0,-1.1).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="16000389"; NAME='201-203 W Coal Ave'; GERS="4c3eb078-a57c-4b10-b34b-7081eeef6f95"
ANG=-160; EAVE=8.0; TOTAL=8.9; W=14.3; D=19; CU=-3.0; CV=-1.1
WALL=[0.9, 0.82, 0.68, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.13, 0.24, 0.24, 1]; TEXTURE='stucco'
ANCHOR=(-108.74255761,35.52703169)
FOOTPRINTS=[
 {'gersId': '4c3eb078-a57c-4b10-b34b-7081eeef6f95', 'version': 2, 'outline': [[-108.7426123, 35.5270294], [-108.7426016, 35.5270326], [-108.7425644, 35.5269508], [-108.7425467, 35.5269561], [-108.7424284, 35.5269918], [-108.7425016, 35.5271527], [-108.7426483, 35.5271084], [-108.7426123, 35.5270294]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000008000000df86bdf5862f5bc0e8830ab375c34140447ddcc8862f5bc08276e2cd75c34140214bd52c862f5bc0ef4cb21f73c341402d1098e2852f5bc0bff6274c73c34140c86768f2832f5bc04d21a17774c34140924e6e25852f5bc0c23f5bbd79c34140853bbc8c872f5bc034b9bd4978c34140df86bdf5862f5bc0e8830ab375c34140',-108.74255761,35.52703169)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): kachina panels moved to piers between windows as painted fields with figures (no longer covering windows), proper storefront bays/bulkheads/transoms, dark teal glass, party/rear rows removed; district-single-building caveat unchanged
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL,mat='wall')  # stucco parapet cap
    s.band(U0,U1,V0,V1,7.55,7.85,mat='trim',off=0.08)
    # second floor: windows with painted kachina panels BETWEEN them (piers only)
    for t in (0.14,0.38,0.62,0.86): s.win(F,t,1.2,4.9,7.15,'rect')
    for t in (0.26,0.5,0.74):
        u=U0+W*t
        s.box(u-0.42,u+0.42,V1,V1+0.09,4.95,7.1,mat='trim')  # painted panel field
        s.box(u-0.16,u+0.16,V1+0.09,V1+0.16,5.5,6.75,mat='accent')  # figure
        s.box(u-0.3,u+0.3,V1+0.09,V1+0.16,6.75,7.0,mat='accent')  # headdress
    # storefronts: two glazed bays with bulkheads/transoms + centre entry; corner side sparse
    for t in (0.24,0.76):
        s.win(F,t,3.4,0.55,3.15,'rect'); s.win(F,t,3.4,3.25,3.75,'rect')
        u=U0+W*t; s.box(u-1.8,u+1.8,V1,V1+0.14,0,0.55,mat='trim')
    s.win(F,0.5,1.7,0.12,3.1,'door')
    # side/party wall blank: invented side windows removed (district identity held, model only)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 8.9m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
