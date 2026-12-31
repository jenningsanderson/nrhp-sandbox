#!/usr/bin/env python3
"""Silver City Water Works Building (84002950), Little Walnut Rd., Silver City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1880s sandstone: 1.5-storey cross-gable engineer's residence attached to 1-storey flat-roof equipment section with raised stone parapet, 2/2 double-hung, arched-top wood lintels, transom doors, shed porch NE corner, wide segmental-arch garage doorway north end, smokestack gone. Photos 1-2 viewed.
MATCH: Nearest 0.8m, score 39.2; long 29x9m footprint fits residence+works linear plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 26m at 270deg, v depth 9m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002950"; NAME='Silver City Water Works Building'; GERS="60122cb4-c716-4fb0-9dc5-90c550120a28"
ANG=270; EAVE=4.2; TOTAL=7.4; W=26; D=9; CU=0; CV=0
WALL=[0.68, 0.58, 0.46, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.4, 0.32, 0.24, 1]; TEXTURE='stone'
ANCHOR=(-108.27911962, 32.78336458)
FOOTPRINTS=[
 {'gersId': '60122cb4-c716-4fb0-9dc5-90c550120a28', 'version': 3, 'outline': [[-108.2791294, 32.7832535], [-108.2790315, 32.7832732], [-108.279105, 32.7835312], [-108.2792028, 32.7835115], [-108.2791294, 32.7832535]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000089168f41dd115bc0207d93a64164404072c3efa6db115bc0a8ead44b426440409bc937dbdc115bc0a4b217c04a644040e7bc6b75de115bc01c45d61a4a64404089168f41dd115bc0207d93a641644040',-108.27911962,32.78336458)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: tall cross-gabled residence (west) + LOW FLAT-ROOF works
    # section (east) behind raised stone parapet -- no second gable.
    s.walls(-W2,-3,-D2,D2,0,4.6)  # residence
    # Stage 6: one crisp main gable + narrower front cross-gable projection
    # (was two overlapping full gables = mushy silhouette).
    s.roof_gable(-W2,-3,-D2,D2,4.6,TOTAL-0.55,axis='u',over=0.3)  # main residence gable
    s.walls(-10.6,-5.4,D2-1.6,D2+1.15,0,4.6)  # front cross-gable projection
    s.roof_gable(-10.6,-5.4,D2-1.6,D2+1.15,4.6,TOTAL,axis='v',over=0.28)  # cross-gable, tallest
    s.walls(-3,W2,-D2,D2,0,3.9)  # one-storey works section
    s.box(-2.7,W2-0.3,-D2+0.3,D2-0.3,3.85,4.08,mat='roof')  # flat roof, recessed
    s.box(-3,W2,D2-0.28,D2+0.08,3.9,4.72,mat='wall'); s.box(-3,W2,-D2-0.08,-D2+0.28,3.9,4.72,mat='wall')  # raised stone parapets
    s.box(W2-0.28,W2+0.08,-D2,D2,3.9,4.72,mat='wall')
    RF=((-W2,D2),(-3,D2)); WF=((-3,D2),(W2,D2))
    for tt in (0.16,0.86): s.win(RF,tt,0.85,0.8,3.05,'arch')  # tall narrow residence windows (photo)
    s.win(((-10.6,D2+1.15),(-5.4,D2+1.15)),0.5,0.9,3.3,4.75,'arch')  # cross-gable upper window
    for tt in (0.3,0.7): s.win(((-W2,D2),(-W2,-D2)),tt,0.85,0.85,2.95,'arch')  # residence west end
    for tt in (0.16,0.42): s.win(WF,tt,1.3,1.0,2.7,'arch')  # segmental-arch 2/2 works windows, wide not slits
    s.win(WF,0.78,3.4,0.08,3.35,'arch')  # wide segmental-arch equipment doorway
    s.win(((-10.6,D2+1.15),(-5.4,D2+1.15)),0.5,1.45,0.15,3.0,'door')  # residence door in cross-gable bay
    s.box(-W2+0.5,-W2+4.4,D2,D2+1.7,2.7,2.92,mat='roof')  # residence shed porch, clear of cross-gable
    for u in (-W2+0.9,-W2+4.0): s.column(u,D2+1.5,0,2.7,0.1,mat='accent')
    s.chimney(-11.6,0,5.6,7.6,0.7)  # stone chimney on main ridge
    for tt in (0.22,0.5,0.78): s.win(((-W2,-D2),(-3,-D2)),tt,0.85,0.85,2.95,'arch')
    for tt in (0.18,0.42,0.66,0.88): s.win(((-3,-D2),(W2,-D2)),tt,1.25,0.95,2.7,'arch')  # works rear windows, denser
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.4m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
