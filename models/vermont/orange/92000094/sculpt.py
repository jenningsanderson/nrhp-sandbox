#!/usr/bin/env python3
"""Hayward and Kibby Mill (92000094), Tunbridge, Orange County, VT.
Evidence: Hayward and Kibby Mill: c.1820 1.5-story brick grist mill banked east gable above exposed basement + c.1870 2.75-story wood sawmill attached south, high gable roof spans both, standing-seam metal, overall 53x43ft (Sec.7). East facade brick right: main entrance diagonal-board door, 12/12 window, wood chute, two 12/12 in gable, tie-rod ends; wood left: open first story, two-bay shed loading dock square posts, freight entrance double diagonal doors second story, 12/12 windows. Brick stove chimney off-center ridge. Dam/blacksmith/bridge are separate resources not modelled. Photos 2-4 viewed (east, north brick, river).
Match: point-in-footprint score 90, named 'Stephen Mack Sawmill building'; DUPLICATE CLAIM: same GERS is top candidate for Mill Covered Bridge 74000243 (structure tier S) - building wins, bridge unmatched never forced, its own named bridge footprint 826cba1f noted in bridge entry; blacksmith shop candidate rejected.
Footprint problem: merged outline 368m2 vs documented mill 212m2 includes dock/appendages; documented mill modelled inside; duplicate GERS claim with covered bridge resolved to mill.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 60.1 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import math, sys
from pathlib import Path
REF='92000094'; NAME='Hayward and Kibby Mill'; GERS='d0562ba5-d3f3-4ce8-8c5c-4acc1f34eee8'
ANG=60.1; EAVE=6.2; TOTAL=13.2
WALL=[0.48, 0.24, 0.18]; ROOF=[0.45, 0.47, 0.5]; ACCENT=[0.36, 0.29, 0.23]  # red brick; accent=weathered wood sawmill
TEXTURE='brick'
ANCHOR=(-72.49141919, 43.891374459999994)
FOOTPRINTS=[
 {'gersId': 'd0562ba5-d3f3-4ce8-8c5c-4acc1f34eee8', 'version': 1, 'outline': [[-72.4914865, 43.8914883], [-72.4916392, 43.8914215], [-72.4915178, 43.8912774], [-72.4914199, 43.8913202], [-72.4913863, 43.8912803], [-72.4912642, 43.8913337], [-72.4913161, 43.8913953], [-72.4913476, 43.8913816], [-72.4913892, 43.891431], [-72.4914251, 43.8914153], [-72.4914865, 43.8914883]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb('0103000000010000000b0000003bfbca83741f52c021a2e2491cf245409f5b4304771f52c0c3b986191af24540b8191307751f52c0fb54ba6015f24540a1c6736c731f52c0d1a1c2c716f24540f50c86df721f52c0d7080e7915f24540852c66df701f52c04da9013917f24540e45f15b9711f52c070a7be3d19f24540f53d343d721f52c0ca20d2ca18f24540e3e6afeb721f52c0fed137691af24540bf3b4382731f52c0b75384e519f245403bfbca83741f52c021a2e2491cf24540',-72.49141919,43.891374459999994)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(0.5,8.1,-6.55,6.55,0,5.4,mat="wall")
    s.seg((8.1,-6.55),(8.1,6.55),5.4,7.8,"wall")  # brick north eaves wall, exposed ground story
    s.walls(-8.1,0.5,-6.55,6.55,0,8.6,mat="accent")
    # Asymmetric shared roof: ridge at brick/sawmill junction (u=0.5, 11.8m);
    # north slope to low brick eave, south slope to sawmill eave a story higher.
    for i in range(4):
        va=-6.85+i*3.425; vb=va+3.425
        s.B.roof_quad("roof",(s.T(8.4,va),7.65),(s.T(8.4,vb),7.65),(s.T(0.5,vb),11.8),(s.T(0.5,va),11.8))
        s.B.roof_quad("roof",(s.T(-8.4,vb),8.75),(s.T(-8.4,va),8.75),(s.T(0.5,va),11.8),(s.T(0.5,vb),11.8))
    for v in (-6.55,6.55):  # gable infill in strips (single triangles occlude gable windows in painter renders)
        for i in range(4):
            ua=0.5+i*1.9; ub=ua+1.9; ha=11.8-(ua-0.5)*4.0/7.6; hb=11.8-(ub-0.5)*4.0/7.6
            s.B.g.triangle("wall",P(s.T(ua,v),5.4),P(s.T(ub,v),5.4),P(s.T(ub,v),hb))
            s.B.g.triangle("wall",P(s.T(ua,v),5.4),P(s.T(ub,v),hb),P(s.T(ua,v),ha))
            ua=-8.1+i*2.15; ub=ua+2.15; ha=11.8-(0.5-ua)*3.2/8.6; hb=11.8-(0.5-ub)*3.2/8.6
            s.B.g.triangle("accent",P(s.T(ua,v),8.6),P(s.T(ub,v),8.6),P(s.T(ub,v),hb))
            s.B.g.triangle("accent",P(s.T(ua,v),8.6),P(s.T(ub,v),hb),P(s.T(ua,v),ha))
    s.box(-8.1,2.5,-8.9,-6.55,0,0.55,mat="accent")
    s.win(((0.5,-6.55),(8.1,-6.55)),0.24,1.45,0.55,2.95,"door")
    s.win(((0.5,-6.55),(8.1,-6.55)),0.68,1.15,1.15,3.15)
    for u in (2.6,5.8): s.win(((0.5,-6.55),(8.1,-6.55)),(u-0.5)/7.6,1.1,4.15,6.05)
    s.win(((-8.1,-6.55),(0.5,-6.55)),0.14,2.5,3.9,6.6,"door")  # freight entrance, left-end bay, onto dock roof
    for u in (-5.4,-2.4): s.win(((-8.1,-6.55),(0.5,-6.55)),(u+8.1)/8.6,1.1,4.3,6.4)
    s.box(-7.7,-0.9,-6.78,-6.52,0.35,3.35,mat="accent")  # open first story, dark recess (not glazing)
    s.win(((0.5,-6.55),(8.1,-6.55)),0.68,0.55,0.5,1.05)  # wood chute below brick window
    for x in (-8.1,8.1):
        for v in (-3.8,0,3.8):
            s.win(((x,-6.55),(x,6.55)),(v+6.55)/13.1,1.1,1.15,3.15); s.win(((x,-6.55),(x,6.55)),(v+6.55)/13.1,1.1,4.0,5.9)
    for v in (-3.8,0,3.8): s.win(((8.1,-6.55),(8.1,6.55)),(v+6.55)/13.1,1.1,6.15,7.45)  # brick north upper row
    for v in (-3.8,0,3.8): s.win(((-8.1,-6.55),(-8.1,6.55)),(v+6.55)/13.1,1.1,6.75,8.15)  # sawmill south upper row
    for u in (-5.5,-1.5,2.5,6): s.win(((-8.1,6.55),(8.1,6.55)),(u+8.1)/16.2,1.1,1.15,3.15)
    s.band(-8.1,8.1,-6.55,6.55,0,0.65,mat="accent",off=0.06)
    s.roof_shed_v(-8.3,2.7,-9.1,-6.4,3.3,3.95)  # two-bay shed loading dock roof
    for u in (-7.7,-4.2,-0.7,2.2): s.column(u,-8.85,0.55,3.45,r=0.15)
    for u in (1.6,3.1,4.6,6.1,7.4): s.win(((0.5,-6.55),(8.1,-6.55)),(u-0.5)/7.6,0.28,3.55,3.85,"disc",mat="accent")
    s.chimney(0.5,1.2,11.0,13.2,w=0.75,mat="wall")  # brick stove chimney straddling ridge
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Brick block eave 5.4m, sawmill eave 8.6m, asymmetric shared gable ridge 11.8m at brick/sawmill junction, chimney 13.2m; Overture height 14.0m above ridge. Documented 53x43ft modelled inside merged outline.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
