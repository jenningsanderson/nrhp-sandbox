#!/usr/bin/env python3
"""Burke, Charles H., House (36 Steward St., Reno).
Evidence: 1908 one-and-half-story wood-frame narrow clapboard transitional Queen Anne/Colonial Revival, rectangular, fieldstone foundation/full basement main floor raised, north facade one-story porch under projecting pedimented gable, compass bay triple window, oval-light door, cross-gable wood-shake roof dentil cornice, Palladian gable windows (Section 7; photo looking southwest).
MATCH: ACCEPT top by distance: 7.7 m, score 32.3, 252 m2.
Frame u at 207 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 3 of 3 (1 massing, 2 openings/features, 3 materials candidate)."""
import math, sys
from pathlib import Path
REF="84002077"; NAME="Burke, Charles H., House"; GERS="a9207fdf-e5eb-4939-b60b-bf58a7c17b9f"
ANG=207; EAVE=4.6; TOTAL=7.8
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.38, 0.32, 0.26, 1]; ACCENT=[0.42, 0.4, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-119.80952352777778, 39.52097381666667)
FOOTPRINTS=[
 {'gersId': 'a9207fdf-e5eb-4939-b60b-bf58a7c17b9f', 'version': 3, 'outline': [[-119.8096361, 39.5210122], [-119.8095653, 39.5208639], [-119.8095159, 39.5208779], [-119.8095103, 39.5208662], [-119.8094555, 39.5208818], [-119.8094611, 39.5208935], [-119.809435, 39.5209009], [-119.8094629, 39.5209594], [-119.8094513, 39.5209627], [-119.809459, 39.520979], [-119.8094769, 39.5210164], [-119.8094886, 39.5210131], [-119.8095176, 39.5210739], [-119.8095607, 39.5210617], [-119.8095725, 39.5210583], [-119.8096182, 39.5210453], [-119.8096242, 39.5210436], [-119.8096124, 39.5210189], [-119.8096361, 39.5210122]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000004ecaee13d1f35dc094e81b87b0c243407edef9eacff35dc0611514ababc24340e305c71bcff35dc0c6da8420acc243409c114a04cff35dc0c04b5fbeabc243404f04711ecef35dc0720a3c41acc2434096f8ed35cef35dc0789961a3acc24340374f75c8cdf35dc07efa74e1acc24340d2b47a3dcef35dc09bc530ccaec243401a4dd30ccef35dc0ca77dfe7aec24340fc1c1f2dcef35dc08e739b70afc2434085173378cef35dc0ff5657aab0c2434007df45a9cef35dc0cfa4a88eb0c243405562e822cff35dc04ba6af8cb2c243401fa8aed7cff35dc05d595826b2c243406ccf2c09d0f35dc099e7d209b2c24340c5cfdac8d0f35dc0049ec59cb1c24340364305e2d0f35dc022e5828eb1c24340e91b87b0d0f35dc0880c50bfb0c243404ecaee13d1f35dc094e81b87b0c24340",-119.80952352777778,39.52097381666667)
T,_th=uv_transform(ANG)
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Raised fieldstone basement, pedimented porch gable, compass triple bay, Palladian gable window, cross-gable shake roof, dentil cornice.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    # raised on fieldstone basement; cross-gable shake roof; pedimented porch
    s.box(-6.2,6.2,-10.4,10.4,0,1.1,mat='accent')  # fieldstone foundation/full basement
    s.walls(-6,6,-10.15,10.15,1.1,4.9); s.roof_gable(-6,6,-10.15,10.15,4.9,7.8,axis='v',over=.5)
    s.roof_gable(-6,6,-10.15,-2,4.7,7.5,axis='u',over=.4)  # cross gable
    s.brackets(((-6,-10.15),(6,-10.15)),4.85,n=10)  # dentil cornice
    W((-6,-10.2),(6,-10.2),[.5],1.1,5.3,6.9,'arch'); W((-6,-10.2),(6,-10.2),[.36,.64],.75,5.3,6.4)  # Palladian gable window
    # compass bay, triple window
    s.prism([(2.2,-10.15),(2.9,-11.3),(5.1,-11.3),(5.8,-10.15)],1.1,4.3,mat='wall')
    W((2.9,-11.3),(5.1,-11.3),[.22,.5,.78],.7,1.9,3.9)
    W((-6,-10.15),(6,-10.15),[.18],1.3,1.9,3.9); W((-6,-10.15),(6,-10.15),[.45],1.2,1.1,3.6,'door')  # oval-light door implied
    for seg in [((6,-10.15),(6,10.15)),((-6,10.15),(-6,-10.15)),((6,10.15),(-6,10.15))]:
        W(seg[0],seg[1],[.22,.5,.78],1.2,1.9,3.9); W(seg[0],seg[1],[.5],1.0,5.2,6.6)  # attic gable windows
    # north porch under projecting pedimented gable
    s.box(-4.5,1.5,-12.4,-10.15,0,1.1,mat='trim')
    for u in (-4.1,-1.5,1.1): s.column(u,-12.1,1.1,3.9,.13)
    s.roof_gable(-4.8,1.8,-12.6,-10,3.9,5.4,axis='v',over=.25)
    W((-4.8,-12.6),(1.8,-12.6),[.5],.9,4.2,5.1,'arch')
    s.rail(((-4.5,-12.3),(1.5,-12.3)),1.2,2.05,n=12); s.steps(((-4.5,-12.4),(1.5,-12.4)),.5,w=2.6,top=1.1,n=5)
    s.chimney(4.5,3,5.5,8.5,.8,mat='wall')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6 m, total 7.8 m from Section 7 story count/dimensions + photo proportion; Overture height 7.835639476776123 (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[3, 2.5, 2.5, 3, 3],"stage":5}))
if __name__=="__main__":
    main()
