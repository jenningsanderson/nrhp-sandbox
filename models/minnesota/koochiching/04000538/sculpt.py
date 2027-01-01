#!/usr/bin/env python3
"""Baker, Alexander, School and E.W. Backus Junior High School (04000538), 900 5th St., International Falls.
Evidence: 1914 Alexander Baker School (3-storey dark-brown brick, U-plan, flat asphalt roof, modillion/dentil cornice, stone name parapet N, two corner entrances) joined south to 1936-37 E.W. Backus Junior High (3-storey Art Deco brick, U-plan, buff smooth concrete/stone recessed centre S with grooved half-columns, chevron course, inscribed name below cornice); shared wall/gym-auditorium between. Photos 1-2 viewed (S and E elevations, regular paired windows, light basement).
MATCH: chosen candidate idx0 score 90.0 dist 0.0m area 3531.5m2 margin_vs_other 90.0 sources OpenStreetMap,Microsoft ML Buildings name=None; footprint 57.3x70.2m at 0deg. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 57.3m at 0deg, v depth 70.2m, centre offset (0.55,-3.49).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04000538"; NAME='Baker, Alexander, School and E.W. Backus Junior High School'; GERS="86fda92a-186d-46b0-a3ec-65f7848ac699"
ANG=0; EAVE=11.0; TOTAL=12.2; W=57.3; D=70.2; CU=0.55; CV=-3.49
WALL=[0.42, 0.26, 0.2, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.75, 0.72, 0.65, 1]; TEXTURE="brick"
ANCHOR=(-93.41356043,48.60115654)
FOOTPRINTS=[{'gersId': '86fda92a-186d-46b0-a3ec-65f7848ac699', 'version': 2, 'outline': [[-93.4137391, 48.6014415], [-93.4139278, 48.6014425], [-93.4139311, 48.6011734], [-93.4137705, 48.6011725], [-93.4137695, 48.6012499], [-93.4136912, 48.6012495], [-93.4136916, 48.6012151], [-93.4137281, 48.6012153], [-93.4137293, 48.6011288], [-93.4139382, 48.60113], [-93.4139423, 48.6008133], [-93.4137033, 48.600812], [-93.4137031, 48.6008278], [-93.4133891, 48.600826], [-93.4133893, 48.6008087], [-93.4131769, 48.6008075], [-93.4131727, 48.6011203], [-93.4133881, 48.6011216], [-93.4133864, 48.6012487], [-93.4133194, 48.6012483], [-93.4133204, 48.601172], [-93.4131671, 48.6011711], [-93.4131636, 48.6014366], [-93.4133465, 48.6014376], [-93.413347, 48.6013989], [-93.4137396, 48.6014011], [-93.4137391, 48.6014415]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b000000e5e48fb37a5a57c0857afa08fc4c4840eff906cb7d5a57c055f65d11fc4c48400753ded87d5a57c0d11cfe3ff34c48402c6343377b5a57c095607138f34c484044a511337b5a57c0949cb8c1f54c484027a9a7ea795a57c0419e5dbef54c4840512855ec795a57c0412ecc9df44c4840ebbb6c857a5a57c06bad799ff44c48406839758a7a5a57c08457dcc9f14c48402be4a5f67d5a57c07e52edd3f14c4840963bd8077e5a57c03c404173e74c4840d3ef671d7a5a57c0ad855968e74c48403f30911c7a5a57c089c3e3ece74c484077418ef7745a57c0124bcadde74c48400c0165f8745a57c07ed3aa4ce74c48409c3d867d715a57c084d89942e74c48406786e86b715a57c019bb8e82f14c48408f835cf3745a57c0a875768df14c48401d273bec745a57c09aa1a7b7f54c48405a7336d3735a57c047a34cb4f54c4840423168d7735a57c0ada23f34f34c48401f926b54715a57c072e6b22cf34c48407379bd45715a57c008cfdfdffb4c4840a1dae044745a57c0d84a43e8fb4c484095b9f946745a57c0d9ac9fa3fa4c4840d9c3a8b57a5a57c0a32314b6fa4c4840e5e48fb37a5a57c0857afa08fc4c4840",-93.41356043,48.60115654)
_T,_th=uv_transform(ANG)
def T(u,v):
    x,y=_T(u,v); cx,cy=_T(CU,CV); return [x+cx,y+cy]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,-2,0,EAVE); s.box(-W2,W2,-D2,-2,EAVE,TOTAL-0.6,mat='roof')  # Baker north block
    s.walls(-W2,W2,2,D2,0,EAVE); s.box(-W2,W2,2,D2,EAVE,TOTAL-0.6,mat='roof')  # Backus south block
    s.walls(-12,12,-2,2,0,7.5); s.box(-12,12,-2,2,7.5,8.1,mat='roof')  # shared gym/auditorium link
    # Stage 2: openings/features
    for seg in (F,Bk):
        for t in [i/14 for i in range(1,14)]:
            for h0,h1 in ((1.2,3.4),(4.6,6.8),(8.0,10.2)): s.win(seg,t,1.5,h0,h1)
    for seg in (Lf,Rt):
        for t in [i/12 for i in range(1,12)]:
            for h0,h1 in ((1.2,3.4),(4.6,6.8),(8.0,10.2)): s.win(seg,t,1.4,h0,h1)
    s.win(F,0.5,3.2,0.2,3.6,'door'); s.win(Bk,0.18,2.2,0.2,3.2,'door'); s.win(Bk,0.82,2.2,0.2,3.2,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0,1.0,mat='trim',off=0.08); s.band(-W2,W2,-D2,D2,10.5,11.0,mat='trim',off=0.1)
    for u in (-3.2,0,3.2): s.column(u,D2+0.25,0.2,10.4,0.42,mat='trim')  # Backus grooved half-columns (simplified)
    s.box(-7,7,D2,D2+0.12,7.0,7.7,mat='accent'); s.box(-6,6,-D2-0.12,-D2,10.2,11.0,mat='trim')  # chevron/name bands, lettering not modelled
    s.chimney(0,-8,EAVE,13.6,1.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.2m from nomination form + photo proportion; Overture height 7.137195110321045 noted not solely relied on.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
