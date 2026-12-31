#!/usr/bin/env python3
"""Tate County Courthouse (94000200), 201 S. Ward St., Senatobia.
Evidence: 1875-76 Romanesque/Italian Gothic courthouse (James B. Cook; 1904 addition), 2-story painted brick, faces east, central tower projecting slightly a full story above main roofs with arched entrance 1st, rose/wheel window 2nd, 3 arched louvered openings 3rd, corbel table, convex mansard/pyramidal steep roof + stacked spire/finial; round-arch windows both floors, battered tiered corner buttresses, jerkinhead gable roofs, fish-scale stamped metal shingles, limestone trim. Nomination Text PDF is photo set only (text NOT digitized); 21 photos + captions viewed, web sources SAH Archipedia/courthouses.co for dates/architect.
MATCH: 18938604 score 115.0 point-in-footprint, named 'Tate County Courthouse'; outline 58.2x48.0 m / 1534 m2 includes 1904/1975/1999 additions, historic main block + tower modeled with simplified rear addition blocks, anchor unverified.
Frame: u width 28m at -90deg, v depth 20m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000200"; NAME="Tate County Courthouse"; GERS="18938604-639c-4f46-b1f7-1e9839e4dc77"
ANG=-90; EAVE=9.0; TOTAL=19.4; W=28; D=20
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.42, 0.48, 0.46, 1]; ACCENT=[0.2, 0.26, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-89.9660689,34.6168061)
FOOTPRINTS=[
 {'gersId': '18938604-639c-4f46-b1f7-1e9839e4dc77', 'version': 3, 'outline': [[-89.966306, 34.6166315], [-89.9662957, 34.6165917], [-89.9660635, 34.6166323], [-89.9660651, 34.6166384], [-89.9658088, 34.6166833], [-89.9658296, 34.6167638], [-89.9658327, 34.6167758], [-89.9658492, 34.6168396], [-89.9657398, 34.6168587], [-89.9657563, 34.6169224], [-89.9657623, 34.6169458], [-89.9657831, 34.617026], [-89.9659919, 34.6169894], [-89.9659854, 34.6169644], [-89.9660659, 34.6169503], [-89.966064, 34.6169432], [-89.9661034, 34.6169363], [-89.9660578, 34.61676], [-89.9661583, 34.6167424], [-89.9661958, 34.6168874], [-89.9663753, 34.6168559], [-89.9663586, 34.6167911], [-89.9663501, 34.6167925], [-89.9663276, 34.6167056], [-89.9663417, 34.6167031], [-89.9663225, 34.6166286], [-89.966306, 34.6166315]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b0000006efb1ef5d77d56c07a17efc7ed4e4140fd70ebc9d77d56c0163e117aec4e4140ff9600fcd37d56c02114a5ceed4e4140a593b602d47d56c098bad001ee4e4140198cb6cfcf7d56c0a3be767aef4e41409060f426d07d56c0a82dbf1df24e414013faf433d07d56c06cfb6882f24e414089b72979d07d56c059709a99f44e4140845c4eaece7d56c06560d339f54e4140fb1983f3ce7d56c0bd152e50f74e41406c8dad0ccf7d56c0c9337914f84e4140e361eb63cf7d56c00f643db5fa4e4140dcacb0cfd27d56c0457d3782f94e4140765a6db4d27d56c0ec6580b0f84e4140f9911106d47d56c0f2e0383af84e4140f37519fed37d56c0abbea9fef74e41407be35aa3d47d56c08d1bc8c4f74e4140ed4218e4d37d56c090bddefdf14e414093509f89d57d56c03d073b6af14e414015a2e826d67d56c04128942af64e4140614ac917d97d56c01d6c5622f54e414056cdbdd1d87d56c0607bc102f34e414020ff16aed87d56c084f57f0ef34e414038ceb74fd87d56c04aa18735f04e4140b590db8ad87d56c0c1eb8e20f04e4140e5b8533ad87d56c09e639bafed4e41406efb1ef5d77d56c07a17efc7ed4e4140",-89.9660689,34.6168061)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (east front at +v)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,12.0,axis='u',over=0.4)  # jerkinhead main roof
    for u in (-W2,W2):  # clipped jerkinhead ends
        s.B.roof_quad('roof',(s.T(u,-D2-0.4),EAVE),(s.T(u,D2+0.4),EAVE),(s.T(u*0.82,0),12.0),(s.T(u*0.82,0),12.0))
    for u in (-9.5,9.5):  # front gablets
        s.walls(u-3.4,u+3.4,D2-0.6,D2+0.7,0,EAVE,sides='NEW')
        s.roof_gable(u-3.4,u+3.4,D2-0.6,D2+0.7,EAVE,11.6,axis='v',over=0.3)
    s.walls(-3.6,3.6,D2-1.5,D2+2.2,0,13.2)  # central tower
    s.pyramid(0,D2+0.35,4.0,2.25,13.2,15.9)  # convex mansard/pyramidal tower roof
    s.cyl(0,D2+0.35,1.35,15.7,16.7,mat='wall',seg=8)  # stacked spire base, attached
    s.cone(0,D2+0.35,1.45,16.7,19.0,seg=8)
    s.column(0,D2+0.35,18.9,19.4,0.09,mat='trim')  # finial
    s.walls(-11,11,-D2-7,-D2,0,6.4)  # rear additions, separated/lower
    s.box(-11,11,-D2-7,-D2,6.4,6.85,mat='roof')
    for t in (0.2,0.4,0.6,0.8): s.win(((-11,-D2-7),(11,-D2-7)),t,1.2,1.4,4.6,'arch')
    # Openings/features
    for i in range(7):
        t=(i+0.5)/7
        if i!=3:
            s.win(F,t,1.35,1.3,4.0,'arch'); s.win(F,t,1.35,5.3,8.2,'arch')
    seg=(( -3.6,D2+2.2),(3.6,D2+2.2))
    s.win(seg,0.5,2.1,0.1,3.8,'arch'); s.win(seg,0.5,2.0,5.2,7.6,'disc')
    for t in (0.26,0.5,0.74): s.win(seg,t,0.95,9.6,12.4,'arch')
    for seg2 in (Lf,Rt):
        for i in range(5):
            t=(i+0.5)/5
            s.win(seg2,t,1.3,1.3,4.0,'arch'); s.win(seg2,t,1.3,5.3,8.2,'arch')
    # Features/materials (stage-5)
    for u in (-W2+0.4,W2-0.4):  # battered tiered corner buttresses
        s.box(u-0.85,u+0.85,D2-0.3,D2+1.0,0,3.0,mat='wall')
        s.box(u-0.68,u+0.68,D2-0.2,D2+0.8,3.0,6.0,mat='wall')
        s.box(u-0.52,u+0.52,D2-0.1,D2+0.6,6.0,8.8,mat='wall')
    s.band(-W2,W2,-D2,D2,4.55,4.9,mat='trim')  # limestone trim
    s.band(-3.6,3.6,D2-1.5,D2+2.2,12.7,13.2,mat='trim')  # corbel table
    s.brackets(((-3.6,D2+2.2),(3.6,D2+2.2)),12.7,n=11)
    s.band(-W2,W2,-D2,D2,8.6,9.0,mat='trim')
    s.steps(seg,0.5,w=3.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 12.0m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
