#!/usr/bin/env python3
"""First Baptist Church of Cornish (78000222), Meriden Stage Rd. and NH 120, Cornish Flat.
Evidence read/viewed: NPS nomination Text (Section 7) + Photos PDF. 1803 two-and-half-story frame church, rectangular, cut-stone foundation, slate gable roof, decorative cornice, semicircular fan in facade gable, central nine-panel door and two flanking six-panel doors each with semicircular fan, Palladian window over center door flanked by arched windows, lozenge-decorated archivolts, tower at southeast end of roof with clock faces S/E/W, spire with scroll weathervane, white with green shutters/door trim; sides: three large stained-glass upper windows, four lower double-sash windows. Photo 1 (SE front, SW side) viewed.
MATCH: REJECTED nearest 13ea60c8 (18.2m,139m2) and d8d3deff (33m,127m2): twin small house-sized ML rectangles west across NH 120, too small/narrow for the 2.5-story church in Photo 1. REASSIGNED to a4332ae7 (34.5m,271.4m2,h6.79): NE-corner siting at Cornish Stage Rd/NH 120 and northern end of town green, published GPS N43-29-56 W72-16-46 falls on this footprint; largest/tallest candidate. ML outline overreaches the church body (modelled 11x16m inside it), identity_held assumptive.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 8deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000222"; NAME="First Baptist Church of Cornish"; GERS="a4332ae7-9a5c-4a56-9f76-b02325f976f4"
ANG=8; EAVE=7.4; TOTAL=22.6  # stage5: tall slender spire per Photo 1
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.35, 0.38, 0.42, 1]; ACCENT=[0.16, 0.32, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-72.279283583,43.4989279)
FOOTPRINTS=[
 {'gersId': 'a4332ae7-9a5c-4a56-9f76-b02325f976f4', 'version': 4, 'outline': [[-72.2791372, 43.4988545], [-72.2791662, 43.49901], [-72.2793701, 43.4989899], [-72.2793604, 43.4989376], [-72.2793434, 43.4989393], [-72.2793242, 43.4988361], [-72.2791372, 43.4988545]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000035464662dd1152c0317bd976dabf454083c9e8dbdd1152c04030478fdfbf4540bcbe2033e11152c064c4aae6debf45400a73710ae11152c0535ff12fddbf45409fd623c3e01152c03618343eddbf4540cffe9b72e01152c037c87fdcd9bf454035464662dd1152c0317bd976dabf4540",-72.279283583,43.4989279)
T,_th=uv_transform(ANG)
W=11.0; D=16.0
F=((-W/2,-D/2),(W/2,-D/2)); Bk=((W/2,D/2),(-W/2,D/2)); Lf=((-W/2,D/2),(-W/2,-D/2)); Rt=((W/2,-D/2),(W/2,D/2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W/2,W/2,-D/2,D/2,0,EAVE)
    s.roof_gable(-W/2,W/2,-D/2,D/2,EAVE,10.2,axis='v',over=0.35)
    s.walls(-1.7,1.7,-D/2,-D/2+3.4,0,12.6)  # SE-end clock tower
    s.box(-2.0,2.0,-D/2-0.3,-D/2+3.7,12.6,13.0,mat='trim')
    s.walls(-1.15,1.15,-D/2+0.55,-D/2+2.85,13.0,15.0)  # narrower belfry stage
    s.pyramid(0,-D/2+1.7,1.25,1.25,15.0,TOTAL)  # stage5: needle spire, not squat pyramid
    s.column(0,-D/2+1.7,TOTAL,23.4,0.045,mat='accent')  # scroll weathervane stem
    s.box(-0.45,0.45,-D/2+1.64,-D/2+1.76,23.05,23.3,mat='accent')
    for u in (-3.6,0,3.6): s.win(F,(u+W/2)/W,1.25,0.25,3.1,'door')
    for u in (-3.6,3.6): s.win(F,(u+W/2)/W,1.05,4.3,6.7,'arch')
    s.win(F,0.5,1.7,4.2,6.9,'arch')  # Palladian centre
    s.win(F,0.5,1.5,8.0,9.3,'disc')  # gable fan
    for seg in (Lf,Rt):
     for t in (0.22,0.5,0.78): s.win(seg,t,1.15,3.9,6.9,'arch')
     for t in (0.16,0.38,0.62,0.84): s.win(seg,t,1.0,0.9,3.1)
    for seg in (((-1.7,-D/2),(1.7,-D/2)),((-1.7,-D/2+3.4),(-1.7,-D/2)),((1.7,-D/2),(1.7,-D/2+3.4))):
     s.win(seg,0.5,1.7,10.2,11.9,'disc')  # clock faces S/W/E
     s.win(seg,0.5,0.85,13.5,14.9)
    s.band(-W/2,W/2,-D/2,D/2,0,0.7,mat='accent',off=0.07)  # stone foundation (green-grey accent)
    s.band(-W/2,W/2,-D/2,D/2,6.95,7.4,mat='trim',off=0.12)
    s.box(-1.45,1.45,-D/2+0.25,-D/2+3.15,14.85,15.15,mat='trim')
    for u in (-3.6,3.6):  # stage5: green shutters flanking front arched windows
        s.box(u-0.85,u-0.58,-D/2-0.14,-D/2-0.02,4.3,6.7,mat='accent'); s.box(u+0.58,u+0.85,-D/2-0.14,-D/2-0.02,4.3,6.7,mat='accent')
    s.chimney(-3.4,6.6,8.6,10.6,0.65)  # rear chimney in Photo 1
    for u in (-3.6,0,3.6): s.steps(F,(u+W/2)/W,w=1.7,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/ridge 10.2m/spire 19m from 2.5-story form and Photo 1 proportions; Overture h6.79 is ML roof estimate, not used for tower.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
