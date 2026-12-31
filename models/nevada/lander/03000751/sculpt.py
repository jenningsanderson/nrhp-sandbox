#!/usr/bin/env python3
"""Austin Methodist Church (03000751), 135 Court St., Austin.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1866 one-story nave-form American-bond brick church, SW-facing, standing-seam metal front-gable roof, two-stage corner tower at front south corner (brick stage, frame belfry paired round-arched louvered openings, bracketed cornice, slender pyramidal spire + arrow vane), centered brick vestibule double-leaf doors+4-light transom, wood stoop, four-bay sides large 6/6 windows louvered shutters, small rear shed wing, brick ridge/gable flues, granite foundation. Parsonage behind NOT modelled. Photos 1-3 viewed.
MATCH: score 115 name-sim 1.00 point-in-footprint; L-outline 293.7m2 includes tower/vestibule/rear wing, stage-5: nave narrowed to 11.0m, total length 22.4m rooted in L outline (footprint UV u -6.3..7.3, v -14.6..8.7; nave u -5.1..5.9, v -10.8..6.0, vestibule in front L strip to v 8.6, rear shed inside to v -13.8). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.0m at 140.0deg, v total depth 22.4m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000751"; NAME="Austin Methodist Church"; GERS="891e153b-2baa-415c-a3bb-42e693eeea77"
ANG=140.0; EAVE=5.2; TOTAL=13.5; W=11.0; D=22.4
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.66, 0.67, 0.69, 1]; ACCENT=[0.22, 0.25, 0.28, 1]; TEXTURE="brick"  # accent=dark glass, shutters/belfry trim
ANCHOR=(-117.06927606666666,39.491928566666665)
FOOTPRINTS=[
 {'gersId': '891e153b-2baa-415c-a3bb-42e693eeea77', 'version': 1, 'outline': [[-117.0692855, 39.4918324], [-117.0691099, 39.4919931], [-117.0692303, 39.4920715], [-117.0693855, 39.4919294], [-117.0693124, 39.4918818], [-117.0693328, 39.4918632], [-117.0692855, 39.4918324]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009225732c6f445dc07d8e345df4be43401c15ee4b6c445dc0c82d41a1f9be43401b99ec446e445dc097e5eb32fcbe43404354e1cf70445dc06f78e68af7be434044cd469d6f445dc0b23f9afbf5be43409122d7f26f445dc08e0d935ff5be43409225732c6f445dc07d8e345df4be4340",-117.06927606666666,39.491928566666665)
T,_th=uv_transform(ANG)
U0,U1=-5.1,5.9; V0,V1=-10.8,6.0  # nave; rear shed to v=-13.8, vestibule to v=8.6, both inside L footprint
F=((U0,V1),(U1,V1)); Bk=((U1,-13.8),(U0,-13.8)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix (largest first): narrower/longer plan rooted in the L
    # outline; vestibule in the front L strip, rear shed inside footprint.
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,8.0,axis='v',over=0.35)
    s.walls(2.9,U1,3.0,V1,0,6.0)  # corner tower brick stage (south front corner)
    s.walls(-4.6,-1.0,V1,8.6,0,4.4)  # entry vestibule, inside L strip
    s.roof_shed_v(-4.6,-1.0,V1,8.6,4.55,4.25,over=0.18)
    s.walls(U0,2.0,-13.8,V0,0,3.6)  # rear shed wing, inside footprint
    s.roof_shed_v(U0,2.0,-13.8,V0,3.15,3.95,over=0.22)
    s.band(U0,U1,V0,V1,0,0.6,mat='trim',off=0.07)  # granite foundation
    # Openings: regular four-bay sides, dark glass + pale louvered shutters
    s.win(((-4.6,8.6),(-1.0,8.6)),0.5,1.7,0.3,3.1,'door')
    for t in (0.12,0.34,0.56,0.78):
        s.win(Lf,t,1.05,1.5,4.5); s.win(Rt,t,1.05,1.5,4.5)
        vc=V0+(V1-V0)*t
        for du in (-0.85,0.85):  # shutter panels flanking each side window
            s.box(U0-0.07,U0,vc+du-0.26,vc+du+0.26,1.5,4.5,mat='trim')
            s.box(U1,U1+0.07,vc+du-0.26,vc+du+0.26,1.5,4.5,mat='trim')
    s.win(F,0.54,0.95,1.6,4.2,'rect',mat='wall')  # bricked front panel, not a window
    s.win(Bk,0.3,0.9,1.5,3.2,'arch'); s.win(Bk,0.62,0.9,1.5,3.2,'arch')
    # Slim, steep spire on a narrower belfry with bracketed cornice
    s.walls(3.15,5.65,3.25,5.75,6.0,8.7,mat='trim')
    for seg in [((3.15,5.75),(5.65,5.75)),((5.65,5.75),(5.65,3.25))]:
        s.win(seg,0.32,0.58,6.5,8.2,'arch'); s.win(seg,0.68,0.58,6.5,8.2,'arch')
    s.band(3.05,5.75,3.15,5.85,8.5,8.82,mat='trim',off=0.1)
    s.brackets(((3.05,5.9),(5.75,5.9)),8.52,n=6); s.brackets(((5.8,5.85),(5.8,3.15)),8.52,n=6)
    s.pyramid(4.4,4.5,1.35,1.35,8.82,TOTAL)
    s.column(4.4,4.5,TOTAL,TOTAL+0.9,0.035,mat='accent')  # arrow vane post
    s.band(2.9,U1,3.0,V1,5.75,6.05,mat='trim',off=0.09)
    s.chimney(0.4,-1.0,7.4,9.0,0.6); s.chimney(0.4,-9.2,7.2,8.8,0.6)
    s.box(-4.3,-1.3,8.6,9.3,0.5,0.7,mat='trim')  # wood stoop
    s.steps(((-4.6,9.3),(-1.0,9.3)),0.5,w=2.2,top=0.6,n=3)
    s.brackets(((U0-0.3,V0),(U0-0.3,V1)),5.15,n=12); s.brackets(((U1+0.3,V1),(U1+0.3,V0)),5.15,n=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 13.5m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
