#!/usr/bin/env python3
"""U.S. Inspection Station--Richford, Vermont (14000605), Richford, Franklin County, VT.
Evidence: 1.5-story side-gabled Colonial Revival brick inspection station, three-bay front, flanking 1-story 4-bay garage wings with aluminium siding/hipped roofs (Section 7).
Evidence: Flat metal porte-cochere on square beams, large front windows, jack arch/marble keystone, brick quoins.
Evidence: Front/rear shed dormers with 8/8 sash, rear chimney, garage roll-up doors; Photos placeholder.
Match: confident: footprint 3.0m, long main + wings plan. Chosen 6a0d8fcc-fe60-4235-bc27-54049cc396fd score 37.0 dist 3.0m.
Footprint problem: simplified long rectangle merges main/wings; porte-cochere modelled as canopy
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -76.3 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="14000605"; NAME='U.S. Inspection Station--Richford, Vermont'; GERS="6a0d8fcc-fe60-4235-bc27-54049cc396fd"
ANG=-76.3; EAVE=4.4; TOTAL=8.5
WALL=[0.52, 0.27, 0.2]; ROOF=[0.3, 0.3, 0.32]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="brick"
ANCHOR=(-72.66283493333333, 45.01377853333333)
FOOTPRINTS=[
 {'gersId': '6a0d8fcc-fe60-4235-bc27-54049cc396fd', 'version': 3, 'outline': [[-72.6628674, 45.013965], [-72.6629566, 45.0139498], [-72.6628318, 45.0135854], [-72.6627424, 45.0136007], [-72.6627882, 45.0137342], [-72.6628232, 45.0138361], [-72.6628674, 45.013965]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006925636b6c2a52c0f224e99ac9814640b6ea84e16d2a52c09364671bc9814640edef11d66b2a52c0fe59982abd8146400b6b195f6a2a52c0f2d9f0aabd8146402ecb321f6b2a52c01aebd10ac2814640edc1ffb16b2a52c089809e61c58146406925636b6c2a52c0f224e99ac9814640",-72.66283493333333,45.01377853333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def QUOINS(u,v,h1):
        h=0.35
        while h<h1:
            s.box(u-0.28,u+0.28,v-0.28,v+0.28,h,min(h+0.42,h1),mat="trim"); h+=0.84
    def ROLL(seg,ts,w=2.5,h1=3.25):
        for t in ts:
            P(seg,t,w+0.3,0.08,h1+0.18,mat="wall",off=0.08)
            P(seg,t,w,0.18,h1,mat="trim",off=0.11)
            for i in range(6):
                hh=0.55+i*0.46; P(seg,t,w*0.96,hh,hh+0.07,mat="roof",off=0.14)
    # stage-5: brick main vs aluminium wings, shed dormers, porte-cochere, quoins/jack arch
    s.walls(-6.0,5.6,-4.8,2.4,0,4.4,mat="wall"); s.roof_gable(-6.0,5.6,-4.8,2.4,4.4,7.6,axis="u")
    for a,b in [(-20.7,-6.0),(5.6,20.8)]:
        s.walls(a,b,-4.8,2.4,0,3.6,mat="trim"); s.roof_hip(a,b,-4.8,2.4,3.6,4.95,2.2)
    front=((-6.0,-4.8),(5.6,-4.8)); rear=((5.6,2.4),(-6.0,2.4))
    W(front,[0.18,0.82],1.7,0.9,3.7); W(rear,[0.18,0.5,0.82],1.35,1.0,3.7)
    s.win(front,0.5,1.35,0.2,3.0,"door"); P(front,0.5,1.95,3.12,3.48,mat="trim",off=0.12)
    P(front,0.5,0.3,3.0,3.62,mat="trim",off=0.15)  # marble keystone in jack arch
    for u,v in [(-6.0,-4.8),(5.6,-4.8),(-6.0,2.4),(5.6,2.4)]: QUOINS(u,v,4.4)
    for a,b in [(-20.7,-6.0),(5.6,20.8)]:
        ROLL(((a,-4.8),(b,-4.8)),[0.14,0.38,0.62,0.86])
        W(((b,2.4),(a,2.4)),[0.2,0.45,0.7,0.92],0.95,1.3,3.0)
    W(((-20.7,2.4),(-20.7,-4.8)),[0.5],1.0,1.3,3.0); W(((20.8,-4.8),(20.8,2.4)),[0.5],1.0,1.3,3.0)
    # flat metal porte-cochere on square beams, light canopy + dark fascia
    s.box(-6.2,5.8,-8.7,-4.7,3.62,3.92,mat="trim"); s.box(-6.2,5.8,-8.75,-8.45,3.45,3.95,mat="roof")
    for u in (-5.7,-2.9,0.0,2.9,5.3): s.box(u-0.15,u+0.15,-8.45,-8.15,0,3.62,mat="trim")
    # front/rear shed dormers (8/8 sash), not a solid lump
    for vf,sgn in [(-4.25,1),(1.85,-1)]:
        vb=vf+sgn*3.4
        s.walls(-4.7,4.3,min(vf,vb),max(vf,vb),4.35,6.15,mat="trim",sides="EW"+("S" if sgn>0 else "N"))
        s.roof_shed_v(-4.7,4.3,min(vf,vb),max(vf,vb),6.15 if sgn>0 else 7.05,7.05 if sgn>0 else 6.15)
        W(((-4.7,vf),(4.3,vf)),[0.18,0.5,0.82],1.15,4.65,5.95)
    s.chimney(0,0.7,5.7,8.5,w=0.85,mat="wall"); s.band(-6.0,5.6,-4.8,2.4,4.05,4.4,mat="trim",off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/ridge 7.6m; Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
