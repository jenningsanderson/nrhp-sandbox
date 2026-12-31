#!/usr/bin/env python3
"""Kendall, Dr. B. J., Company (93000721), Enosburg, Franklin County, VT.
Evidence: c.1880 French Second Empire factory, rectangular 7x3-bay 2-story plus mansard central mass and 4x3-bay flat-roof south wing (Section 7).
Evidence: Central slightly projecting square 3-story entrance tower with bellcast mansard/cresting, pedimented dormers bays 1/3/5/7.
Evidence: 2/2 semi-elliptical sash, vinyl over clapboard, bracketed cornice; photos confirm long factory/tower.
Match: confident: footprint 1.9m, long rectangle matches main + wing. Chosen b0945225-755f-4d51-81df-56890f9c5346 score 38.1 dist 1.9m.
Footprint problem: simplified rectangle; mansard approximated by steep hip + dormers, tower at front edge
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 70.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="93000721"; NAME='Kendall, Dr. B. J., Company'; GERS="b0945225-755f-4d51-81df-56890f9c5346"
ANG=70.2; EAVE=7.2; TOTAL=14.45
WALL=[0.94, 0.92, 0.87]; ROOF=[0.38, 0.4, 0.44]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="clapboard"
ANCHOR=(-72.80290515, 44.91099285)
FOOTPRINTS=[
 {'gersId': 'b0945225-755f-4d51-81df-56890f9c5346', 'version': 1, 'outline': [[-72.8027587, 44.911115], [-72.8029091, 44.9111531], [-72.8030516, 44.9108707], [-72.8029012, 44.9108326], [-72.8027587, 44.911115]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000016c50666603352c091f2936a9f7446404a8ad9dc623352c013132faaa074464008c08932653352c03bb13d6997744640d3fab6bb623352c0b990a2299674464016c50666603352c091f2936a9f744640",-72.80290515,44.91099285)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    # stage-5: bellcast mansard, centred crested tower, flat-roof south wing
    s.walls(-16.6,4.0,-6.3,6.3,0,7.2,mat="wall")
    s.roof_hip(-16.8,4.2,-6.5,6.5,7.2,9.55,1.75)  # steep mansard slope
    s.roof_hip(-15.25,2.65,-4.95,4.95,9.55,10.85,3.3)  # bellcast cap
    s.walls(4.0,16.6,-6.3,6.3,0,6.8,mat="wall")
    s.box(3.85,16.75,-6.45,6.45,6.8,7.18,mat="roof")  # flat roof, south wing
    s.band(4.0,16.6,-6.3,6.3,6.45,6.8,mat="trim",off=0.12)
    front=((-16.6,-6.3),(4.0,-6.3)); rear=((4.0,6.3),(-16.6,6.3))
    bays=[0.071,0.214,0.357,0.643,0.786,0.929]
    for seg in [front,rear]:
        W(seg,bays,1.15,1.05,3.35,kind="arch"); W(seg,bays,1.15,4.35,6.85,kind="arch")
    W(rear,[0.5],1.15,1.05,3.35,kind="arch"); W(rear,[0.5],1.15,4.35,6.85,kind="arch")
    for seg in [((-16.6,6.3),(-16.6,-6.3)),((16.6,-6.3),(16.6,6.3))]:
        W(seg,[0.2,0.5,0.8],1.1,1.05,3.3,kind="arch"); W(seg,[0.2,0.5,0.8],1.1,4.3,6.7,kind="arch")
    W(((4.0,-6.3),(16.6,-6.3)),[0.125,0.375,0.625,0.875],1.15,1.05,3.3,kind="arch")
    W(((4.0,-6.3),(16.6,-6.3)),[0.125,0.375,0.625,0.875],1.15,4.25,6.55,kind="arch")
    W(((16.6,6.3),(4.0,6.3)),[0.125,0.375,0.625,0.875],1.15,1.05,3.3,kind="arch")
    W(((16.6,6.3),(4.0,6.3)),[0.125,0.375,0.625,0.875],1.15,4.25,6.55,kind="arch")
    s.brackets(((-16.6,-6.37),(4.0,-6.37)),6.85,n=20)  # bracketed cornice
    s.band(-16.6,4.0,-6.3,6.3,6.8,7.2,mat="trim",off=0.13)
    # pedimented dormers at bays 1/3/5/7, front and rear
    for u in (-15.15,-9.25,-3.35,2.55):
        s.dormer(u,-5.85,"S",7.55,w=1.5,h=1.85,depth=1.6); s.dormer(u,5.85,"N",7.55,w=1.5,h=1.85,depth=1.6)
    # central three-story entrance tower, slightly projecting, crested bellcast cap
    s.walls(-8.75,-3.85,-8.15,-5.75,0,10.75,mat="wall"); s.band(-8.75,-3.85,-8.15,-5.75,10.3,10.75,mat="trim",off=0.13)
    tfront=((-8.75,-8.15),(-3.85,-8.15))
    s.win(tfront,0.5,1.8,0.35,3.75,"door"); s.steps(tfront,0.5,w=3.2,top=0.65,n=4)
    W(tfront,[0.5],1.5,4.5,7.0,kind="arch"); W(tfront,[0.5],1.5,7.85,10.25,kind="arch")
    s.pyramid(-6.3,-6.95,2.85,1.65,10.75,12.35,mat="roof")  # bellcast mansard, lower tier
    s.pyramid(-6.3,-6.95,1.85,1.1,12.35,13.75,mat="roof")
    s.rail(((-7.9,-8.15),(-4.7,-8.15)),12.35,12.95,n=9)  # cast-iron cresting
    s.cyl(-6.3,-6.95,0.08,13.65,14.45,mat="trim",seg=8)
    s.chimney(-14.2,0,10.15,11.95,w=0.85,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/mansard 10.8m/tower 14.0m; Overture height 13.0m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
