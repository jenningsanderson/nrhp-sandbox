#!/usr/bin/env python3
"""Monroe City Hall (71000619), 102 W. Jefferson St., Monroe.
Evidence: NPS Text/Photos PDFs in cache-shared are not-digitized placeholders; substitute
NARA nomination Section 7 text read via search extract, no photos viewed. 1847-48 three-story Flemish-bond brick former county jail/city hall, gable roof, interior end chimneys, south front three bays with slightly projecting one-bay pedimented center pavilion, brick cornice carrying around, each ground bay an entrance (east in wide segmental arch, center with sidelights/transom, west with transom), upper 2/2 sash (3rd-floor rear 6/6) with stone sills/architraves diminishing upward, pedimented east/west ends, two-story 20th-c. west wing (not in chosen footprint, flagged).
MATCH: score 31.7, dist 8.3m, area 115.9m2, margin 11.9 over 506m2 western neighbour; nearest <=25m assumptive match flagged identity_held (score<34, footprint may be main block only, west wing in adjacent footprint). 11.9x10.5m fits three-bay front/two-room-deep plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.9m at 3.0deg, v depth 10.5m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000619"; NAME="Monroe City Hall"; GERS="09ebd416-1a67-41c1-bade-4630120c705a"
ANG=3.0; EAVE=9.6; TOTAL=12.4; W=11.9; D=10.5
WALL=[0.52,0.30,0.24,1]; ROOF=[0.35,0.36,0.38,1]; ACCENT=[0.16,0.18,0.22,1]; TEXTURE="brick"
ANCHOR=(-80.54966597500001,34.9834799)
FOOTPRINTS=[
 {'gersId': '09ebd416-1a67-41c1-bade-4630120c705a', 'version': 2, 'outline': [[-80.5497342, 34.9835205], [-80.5497275, 34.9834326], [-80.5495977, 34.9834393], [-80.5496045, 34.9835272], [-80.5497342, 34.9835205]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000899f5ad82e2354c00839efffe37d41408f8d40bc2e2354c0fe68931ee17d41403dddd49b2c2354c0f28cc756e17d4140014f5ab82c2354c0fc5c2338e47d4140899f5ad82e2354c00839efffe37d4140",-80.54966597500001,34.9834799)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    s.box(-2.0,2.0,-D2-0.45,-D2,0,EAVE,mat='wall')  # projecting center pavilion
    s.roof_gable(-2.0,2.0,-D2-0.45,-D2+0.6,EAVE,11.0,axis='v',over=0.25)
    S=((W2,-D2),(-W2,-D2)); N=((-W2,D2),(W2,D2)); E=((W2,-D2),(W2,D2)); Wd=((-W2,D2),(-W2,-D2))
    s.win(S,0.83,1.2,0.2,3.0,'door'); s.win(S,0.5,1.5,0.2,3.1,'door'); s.win(S,0.17,2.3,0.2,3.2,'arch')
    for t in (0.17,0.5,0.83):
        s.win(S,t,1.05,3.9,6.3); s.win(S,t,0.95,7.0,9.1)
        s.win(N,t,1.05,3.9,6.3); s.win(N,t,0.95,7.0,9.1)
    s.win(N,0.5,1.3,0.2,2.9,'door')
    for seg in (E,Wd):
        for t in (0.3,0.7):
            s.win(seg,t,1.0,0.9,3.0); s.win(seg,t,1.0,3.9,6.3); s.win(seg,t,0.9,7.0,9.1)
    s.band(-W2,W2,-D2,D2,9.25,9.6,mat='trim',off=0.09)  # brick cornice
    s.band(-W2,W2,-D2,D2,3.35,3.55,mat='trim',off=0.05)
    for u in (-W2+0.75,W2-0.75): s.chimney(u,0,10.2,12.9,0.85)  # interior end chimneys
    s.steps(((W2,-D2),(-W2,-D2)),0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6m/total 12.4m inferred from documented three stories + gable proportion; no Overture height used (5.96m inconsistent with 3 stories).",photo_credit="NRHP nomination (NARA substitute text; NPS PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
