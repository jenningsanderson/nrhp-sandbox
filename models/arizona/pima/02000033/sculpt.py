#!/usr/bin/env python3
"""Arizona Daily Star Building (02000033), 30 N. Church Ave., Tucson.
Evidence: 1883 two-story brick Italianate two-part commercial block, plastered brick, stone foundation, asphalt roof, four-bay storefront with cast-iron columns/transoms, four tall narrow segmental-arched 1/1 upper windows with plastered frames/hoods, belt course, recessed panels, bracketed cornice/dentils, symmetrical stepped false-front parapet. Section 7 read; Photos PDF fetched, text-led (photo pages not rendered).
MATCH: identity reassigned by exact name: chosen 'Arizona Daily Star Building' footprint 186.9m from offset NRHP point, area 166.4m2, height 9m; nearer Transamerica Building (36.1m, 1997.5m2, 47m) explicitly rejected as wrong building. identity_held: NRHP point offset ~187m north of named footprint; identity rests on exact Overture name + 20x12m two-part-block size. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.5m at 90deg, v depth 16m; openings on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="02000033"; NAME='Arizona Daily Star Building'; GERS="9a305503-0fdc-4d5e-a076-efd6ccf207b0"
ANG=90; EAVE=8.6; TOTAL=9.6; W=12.5; D=16
WALL=[0.62, 0.3, 0.22, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.92, 0.85, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-110.97223957,32.22213777)
FOOTPRINTS=[
 {'gersId': '9a305503-0fdc-4d5e-a076-efd6ccf207b0', 'version': 1, 'outline': [[-110.9723108, 32.2220988], [-110.972225, 32.2221119], [-110.9721201, 32.2221285], [-110.9721401, 32.2222092], [-110.9723306, 32.2221794], [-110.9723108, 32.2220988]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000000ce313573abe5bc08c3dc5bb6d1c4040a1d634ef38be5bc0b646a9296e1c40403152393737be5bc03881e9b46e1c404055281c8b37be5bc0676fdf59711c40409bf91faa3abe5bc0266ce45f701c40400ce313573abe5bc08c3dc5bb6d1c4040",-110.97223957,32.22213777)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def pwalls(s,u0,u1,v0,v1,h0,h1):
    # panelized walls (~3.5m panels) so openings render legibly, no shard quads
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1); s.seg((b,v0),(a,v0),h0,h1)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1); s.seg((u0,b),(u0,a),h0,h1)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.2)
    # Stage 1 massing / Stage 2 openings / Stage 3 materials+features (final model)
    pwalls(s,-W2,W2,-D2,D2,0,EAVE); [s.box(-W2+i*W/4,-W2+(i+1)*W/4,-D2,D2,EAVE,EAVE+0.25,mat='roof') for i in range(4)]
    s.box(-W2-0.1,W2+0.1,D2-0.25,D2+0.15,EAVE,EAVE+0.9,mat='wall'); s.box(-2.6,2.6,D2-0.25,D2+0.15,EAVE+0.9,TOTAL,mat='wall')
    s.band(-W2,W2,-D2,D2,4.15,4.45,mat='trim',off=0.09); s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.15,mat='trim',off=0.14)
    s.brackets(F,EAVE-0.15,n=5)
    for t in (0.14,0.38,0.62,0.86):
        s.win(F,t,1.05,5.0,7.9,'arch'); s.win(F,t,2.0,0.25,3.7,'door'); s.win(Bk,t,1.0,5.0,7.7,'arch')
    for t in (0.2,0.4,0.6,0.8): s.win(Lf,t,1.0,5.0,7.6,'arch'); s.win(Rt,t,1.0,5.0,7.6,'arch')
    s.box(-W2,W2,D2,D2+0.12,3.75,4.12,mat='accent')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 9.6m from nomination stories/dimensions and photo/text proportion; Overture height 9.0 not used as sole source.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
