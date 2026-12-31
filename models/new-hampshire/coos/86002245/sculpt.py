#!/usr/bin/env python3
"""US Post Office--Lancaster Main (86002245), 120 Main St., Lancaster, Coos County NH.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-coos-1). 1935 US Post Office Lancaster Main: 1-story starved-classicism/art-deco masonry, flat roof, common-bond brick on granite base/water table, granite window trim/string course/cornice, projecting center with 6 engaged fluted granite columns, 2 large multi-pane steel windows flanking entrance with sidelights, raised parapet over center, lamp standards, ramp left of front. Front photo viewed.
MATCH: REJECT top fbd43995 dist34.2m east across Main St (SE corner). Chosen 891ca510 dist37.2m area238.3 west/southwest candidate = nomination boundary 'southwest corner of Main and School Streets', close to street, main block 20.2m along Main-St axis (29deg) matching photo facade width; irregular ML outline with merged protrusions flagged. 25-50m WITH corner/address convergence; assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-71.57682295399997, 44.48760156900005].
Frame: u width 27.4m at 29deg, v depth 13.6m. Heights eave 5.6m/total 6.4m from nomination form/photo proportion (Overture height 5.41873025894165 not used as total).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002245"; NAME="US Post Office--Lancaster Main"; GERS="891ca510-c395-46ca-a9ad-b6615a4fec9f"
ANG=29; EAVE=5.6; TOTAL=6.4; W=27.4; D=13.6
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.78, 0.76, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-71.577361000,44.487322164)
FOOTPRINTS=[
 {'gersId': '891ca510-c395-46ca-a9ad-b6615a4fec9f', 'version': 2, 'outline': [[-71.5772854, 44.4872905], [-71.5773327, 44.4873502], [-71.5773108, 44.487359], [-71.577294, 44.4873379], [-71.5771835, 44.4873825], [-71.577237, 44.4874499], [-71.5774579, 44.4873608], [-71.5774212, 44.4873145], [-71.5773952, 44.487325], [-71.5773864, 44.4873138], [-71.5774914, 44.4872715], [-71.5774665, 44.4872402], [-71.5774028, 44.4872659], [-71.5773892, 44.4872486], [-71.5772854, 44.4872905]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000545d763ef2e451c06493fc885f3e4640545ada04f3e451c07b59c97d613e46402b68ffa8f2e451c0a4349bc7613e4640548b8862f2e451c0f84c9b16613e46409d121093f0e451c04512bd8c623e4640a2427573f1e451c0207821c2643e464047d4fa11f5e451c01badb4d6613e464018810c78f4e451c0ec2e5052603e46408337ff0af4e451c0f8c264aa603e4640ee4916e6f3e451c0dbf1704c603e4640292e7d9ef5e451c0ed629ae95e3e464047020d36f5e451c0f4250ae35d3e46409ba7df2af4e451c05e7aa0ba5e3e464012c4d4f1f3e451c0ca0281295e3e4640545d763ef2e451c06493fc885f3e4640",-71.577361000,44.487322164)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: flagged SW wing (possible merged neighbour) removed
    # from the model; the nomination building alone is modelled inside
    # the footprint. Ramp left of front added (was missing).
    s.walls(-4.7,15.5,-1.0,7.6,0,5.2)  # main block along Main St axis; front at -v (SE)
    s.box(-5.0,15.8,-1.3,7.9,5.2,5.6,mat='roof')  # flat roof/parapet slab
    s.walls(1.8,9.2,-3.2,-1.0,0,5.9)  # projecting center
    s.box(1.5,9.5,-3.5,-0.8,5.9,6.4,mat='trim')  # raised parapet
    s.box(1.5,9.5,-3.5,-3.25,5.35,5.9,mat='accent')  # granite frieze band, centre
    s.win(((1.8,-3.2),(9.2,-3.2)),0.5,1.9,0.25,3.6,'door')  # entrance+sidelights
    for u in (3.4,7.6):  # large multi-pane steel windows, granite trim
        s.win(((u-1.15,-3.2),(u+1.15,-3.2)),0.5,1.9,1.15,4.5,'rect')
        s.box(u-1.12,u+1.12,-3.42,-3.18,4.5,4.78,mat='accent')  # granite lintel
        s.box(u-1.12,u+1.12,-3.42,-3.18,0.88,1.15,mat='accent')  # granite sill
        for du in (-1.02,1.02):
            s.box(u+du-0.1,u+du+0.1,-3.42,-3.18,1.15,4.5,mat='accent')  # jambs
    for u in (-2.2,13.2): s.win(((u-0.95,-1.0),(u+0.95,-1.0)),0.5,1.55,1.35,3.9,'rect')
    for u in (0.5,5.5,10.5): s.win(((u-0.9,7.6),(u+0.9,7.6)),0.5,1.4,1.5,4.0,'rect')  # rear
    s.win(((10.5,7.6),(13.5,7.6)),0.5,1.6,0.2,3.2,'door')  # rear loading door
    for t in (0.3,0.7):  # end-wall windows
        s.win(((-4.7,-1.0),(-4.7,7.6)),t,1.3,1.5,3.9,'rect')
        s.win(((15.5,7.6),(15.5,-1.0)),t,1.3,1.5,3.9,'rect')
    for u in (2.15,3.55,4.75,6.25,7.45,8.85): s.column(u,-3.35,0.5,5.7,0.24,mat='accent')  # 6 engaged granite columns
    s.band(-4.7,15.5,-1.0,7.6,0,0.85,mat='accent',off=0.08)  # granite base/water table
    s.band(-4.7,15.5,-1.0,7.6,4.75,5.2,mat='accent',off=0.09)  # string course/cornice
    s.band(1.8,9.2,-3.2,-1.0,0,0.85,mat='accent',off=0.08)
    for u in (0.9,10.1): s.win(((u-0.45,-1.0),(u+0.45,-1.0)),0.5,0.72,4.15,4.85,'disc')  # roundels
    s.steps(((1.8,-3.2),(9.2,-3.2)),0.5,w=3.2,top=0.5,n=3)
    # ramp left of front: stepped wedge rising to the entrance level
    for i in range(6):
        u0=-4.4+i*1.05
        s.box(u0,u0+1.05,-4.5,-3.2,0,0.12+i*0.09,mat='trim')
    s.rail(((-4.4,-4.45),(1.9,-4.45)),0.55,1.15,n=12)  # ramp handrail
    for u in (1.2,9.8):  # lamp standards: post + globe
        s.column(u,-4.6,0,3.4,0.07,mat='accent')
        s.cyl(u,-4.6,0.22,3.4,3.85,mat='trim',seg=10)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 6.4m from nomination + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
