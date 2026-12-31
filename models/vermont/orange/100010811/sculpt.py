#!/usr/bin/env python3
"""Braintree Hill Meetinghouse and Cemetery (100010811), Braintree, Orange County, VT.
Evidence: NOT DIGITIZED: NPS Text+Photos PDFs are placeholders. Substitute sources: Preservation Trust of Vermont + Braintree Historical Society (c.1845 Greek Revival meetinghouse, tiered bell tower, huge multi-pane windows, slate roof, brick ground-floor/basement walls, south gable belfry; roof plane 21ft ridge-to-eave, 48ft gable-to-gable per society RFP). Modelled as white clapboard gable-front meetinghouse, 3 tall side windows, central entrance, tiered tower; labelled substitute-source, never photo-reviewed.
Match: named 'Braintree Hill Meetinghouse', point-in-footprint, score 110.1.
Footprint problem: outline 214m2 vs documented roof plan ~14.6m long; modelled inside footprint; nomination not digitized.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 13.3 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 fix round addressing the independent judge's largest discrepancy
(see README/JUDGE.md), pending independent re-judge, no new score claimed."""
import math, sys
from pathlib import Path
REF='100010811'; NAME='Braintree Hill Meetinghouse and Cemetery'; GERS='b488284f-2b18-42c1-9ebe-882f8e056fb4'
ANG=13.3; EAVE=5.8; TOTAL=17.0
WALL=[0.93, 0.92, 0.88]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.45, 0.3, 0.24]; TEXTURE='clapboard'
ANCHOR=(-72.68814405, 43.96925395)
FOOTPRINTS=[
 {'gersId': 'b488284f-2b18-42c1-9ebe-882f8e056fb4', 'version': 1, 'outline': [[-72.6880874, 43.9693387], [-72.6882462, 43.9693126], [-72.6882007, 43.9691692], [-72.6880419, 43.9691953], [-72.6880874, 43.9693387]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000008af2bb9f092c52c0a39f5f4a13fc45402926ca390c2c52c0e54c6e6f12fc454065e5f27a0b2c52c02f2581bc0dfc4540c6b1e4e0082c52c0ed7772970efc45408af2bb9f092c52c0a39f5f4a13fc4540',-72.68814405,43.96925395)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.5,5.5,-7.3,7.3,0,5.8)
    s.roof_gable(-5.5,5.5,-7.3,7.3,5.8,9.6,axis="v")
    s.walls(-1.8,1.8,-7.3,-4.4,5.4,11.2,mat="trim")
    s.win(((-5.5,-7.3),(5.5,-7.3)),0.5,1.5,0.15,2.7,"door")
    for u in (-3.6,3.6): s.win(((-5.5,-7.3),(5.5,-7.3)),(u+5.5)/11,1.55,0.8,4.6)
    for x in (-5.5,5.5):
        for v in (-4.2,0,4.2): s.win(((x,-7.3),(x,7.3)),(v+7.3)/14.6,1.65,0.8,4.6)  # huge multi-pane side windows
    for u in (-2.8,2.8): s.win(((-5.5,7.3),(5.5,7.3)),(u+5.5)/11,1.1,1.2,3.8)
    s.steps(((-5.5,-7.3),(5.5,-7.3)),0.5,w=2.2,top=0.5,n=3)
    for seg in (((-1.8,-7.3),(1.8,-7.3)),((-1.8,-4.4),(1.8,-4.4)),((-1.8,-7.3),(-1.8,-4.4)),((1.8,-7.3),(1.8,-4.4))):
        s.win(seg,0.5,1.1,8.6,10.7,"arch")

    s.band(-5.5,5.5,-7.3,7.3,0,1.15,mat="accent",off=0.06)
    s.band(-5.5,5.5,-7.3,7.3,5.35,5.8,mat="trim",off=0.12)
    s.band(-1.8,1.8,-7.3,-4.4,10.85,11.2,mat="trim",off=0.14)
    s.cyl(0,-5.85,1.5,11.2,13.6,mat="trim",seg=8)
    for i in range(8):
        a=i*math.pi/4; s.box(1.4*math.cos(a)-0.3,1.4*math.cos(a)+0.3,-5.85+1.4*math.sin(a)-0.1,-5.85+1.4*math.sin(a)+0.1,11.6,13.2,mat="accent")
    s.cone(0,-5.85,1.65,13.6,16.6,mat="roof",seg=8)
    s.box(-0.07,0.07,-5.92,-5.78,16.6,17.2,mat="accent")
    s.chimney(2.8,6.4,8.2,10.3,w=0.65,mat="accent"); s.chimney(-2.8,6.4,8.2,10.3,w=0.65,mat="accent")

    # --- stage-5 fix (substitute-source form only; nomination not digitized) ---
    for x in (-5.5,5.5):  # multi-pane muntin grids on the tall side windows
        o=0.12 if x>0 else -0.12
        for v in (-4.2,0,4.2):
            for i in range(1,7): s.box(x+o-0.05,x+o+0.05,v-0.8,v+0.8,0.8+i*3.8/7,0.86+i*3.8/7,mat="trim")
            for dv in (-0.4,0,0.4): s.box(x+o-0.05,x+o+0.05,v+dv-0.03,v+dv+0.03,0.8,4.6,mat="trim")
            s.box(x+o-0.08,x+o+0.08,v-0.95,v+0.95,4.6,4.82,mat="trim")
    for u in (-3.6,3.6):
        for i in range(1,7): s.box(u-0.75,u+0.75,-7.44,-7.34,0.8+i*3.8/7,0.86+i*3.8/7,mat="trim")
        s.box(u-0.03,u+0.03,-7.44,-7.34,0.8,4.6,mat="trim")
    for du in (-1.05,1.05): s.box(du-0.15,du+0.15,-7.52,-7.3,0.1,3.0,mat="trim")  # door surround pilasters
    s.box(-1.3,1.3,-7.56,-7.3,3.0,3.32,mat="trim"); s.win(((-5.5,-7.3),(5.5,-7.3)),0.5,1.3,2.78,3.0)  # entablature + transom
    for u in (-5.25,5.25): s.box(u-0.26,u+0.26,-7.48,-7.3,0,5.8,mat="trim")  # corner pilasters
    s.band(-1.8,1.8,-7.3,-4.4,7.55,7.9,mat="trim",off=0.12)  # tower tier cornices/paneling
    for u in (-1.25,1.25): s.box(u-0.13,u+0.13,-7.46,-7.3,5.6,8.5,mat="trim")
    for h in (9.05,9.5,9.95): s.box(-0.52,0.52,-7.44,-7.3,h,h+0.1,mat="trim")  # belfry louver slats
    s.cone(0,-5.85,1.95,13.35,14.15,mat="roof",seg=8)  # bellcast flare under spire cap
    s.cyl(0,-5.85,0.17,16.55,16.95,mat="accent",seg=8)  # finial ball
    s.box(-0.42,0.42,-5.9,-5.8,17.05,17.14,mat="accent")  # weathervane bar
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8m, ridge 9.6m, tiered bell tower to 17m from substitute-source proportions; Overture height 11.0m between ridge and tower top.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
