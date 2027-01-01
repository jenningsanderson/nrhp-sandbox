#!/usr/bin/env python3
"""McLeod County Courthouse (84001620), 830 11th St., E., Glencoe. Evidence: McLeod County Courthouse: 1876 brick 2-story 48x70ft core remodelled behind 1909-12 large 2-story brick/stone Beaux-Arts front building, quoined corners, large entablatured windows, recessed central portico two Ionic columns, stone/brick balustrade roof, complex gables/hips, 1932-35 rear additions, 1958 west windowless brick addition stone base/cornice joined by recessed glass. 1910 photo viewed. MATCH: Point-in 2542ee30 score90 area3342.8m2 bbox58.9x82.3m - whole courthouse complex merged; model 1909 front block + simplified rear/west additions within footprint, identity_held merged/complex. Anchor=footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg, footprint extent 58.9x82.3m, front per body comments. No procedural generator; explicit dimensions from evidence."""
import math,sys
from pathlib import Path
REF="84001620"; NAME='McLeod County Courthouse'; GERS="2542ee30-c212-4698-911c-70e26f7e0b74"
ANG=0.0; EAVE=10.2; TOTAL=12.8; W=58.91; D=82.29; CU=-1.51; CV=2.58
WALL=[0.58, 0.42, 0.34, 1]; ROOF=[0.34, 0.33, 0.35, 1]; ACCENT=[0.24, 0.27, 0.32, 1]; TEXTURE="brick"
ANCHOR=(-94.15082918,44.76958513)
FOOTPRINTS=[{'gersId':'2542ee30-c212-4698-911c-70e26f7e0b74','version':2,'outline':[[-94.1504871, 44.7698482], [-94.1504876, 44.7698726], [-94.1504756, 44.7698727], [-94.1504778, 44.7699807], [-94.150792, 44.7699776], [-94.1507917, 44.7699635], [-94.1510806, 44.7699605], [-94.1510732, 44.7695929], [-94.1512085, 44.7695916], [-94.151221, 44.7695914], [-94.1512207, 44.7695733], [-94.1512202, 44.7695514], [-94.1512189, 44.7694855], [-94.1512177, 44.7694248], [-94.1512052, 44.769425], [-94.1512038, 44.7693567], [-94.1512014, 44.7692363], [-94.151094, 44.7692374], [-94.1509654, 44.7692387], [-94.1509664, 44.769284], [-94.1508637, 44.7692851], [-94.1508634, 44.7692718], [-94.1508073, 44.7692724], [-94.1508086, 44.7693349], [-94.1506645, 44.7693364], [-94.1506668, 44.7694514], [-94.1506686, 44.7695437], [-94.1506415, 44.769544], [-94.1506424, 44.7695902], [-94.1506446, 44.7696997], [-94.1504986, 44.7697012], [-94.1504996, 44.769748], [-94.1504842, 44.7697482], [-94.1504855, 44.7698125], [-94.1505008, 44.7698123], [-94.1505016, 44.7698481], [-94.1504871, 44.7698482]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor,footprint_from_wkb,uv_transform,ModelSpec,write_model
PTS=footprint_from_wkb("01030000000100000025000000133ea594a18957c036f1c4628a624640071dbe96a18957c0128b732f8b62464024366964a18957c0a74a4a308b6246408a71a36da18957c08d8642ba8e624640e61f7d93a68957c0875341a08e62464087003b92a68957c08ecef9298e624640d803f74dab8957c01d5bcf108e6246405553ed2eab8957c0ed5d28058262464024986a66ad8957c05ea340fa81624640fb5dd89aad8957c0352493f8816246409b3e9699ad8957c0f9afbd6081624640a75f7d97ad8957c0a6cb07a98062464060820992ad8957c0849f38807e624640e304018dad8957c09d5d08837c6246400d3f9358ad8957c0c6dcb5847c624640fb01b452ad8957c0b0bac4477a6246400107a348ad8957c0b2b2c75576624640cc272b86ab8957c017ee015f76624640f7f4c76aa98957c0a6a8e96976624640dfb2f96ea98957c004abeae577624640d46938c0a78957c069e624ef77624640754af6bea78957c0165e937f77624640e05fa9d3a68957c093db9b8477624640283d1dd9a68957c0f195e59079624640c40ab77ca48957c0aacf7a9d79624640f3a55c86a48957c0436e2b627d6246402f62e98da48957c0e22b706880624640e8fa3e1ca48957c0a16af46a8062464005590520a48957c03b2982ee816246406b943f29a48957c0d99e0f85856246400146e1c4a18957c092d8a49185624640e90313c9a18957c0a9143b1a8762464024647b88a18957c0d393e81b876246406c41ef8da18957c0a8c64b378962464066811bcea18957c07e479e3589624640b97f76d1a18957c0a131ee618a624640133ea594a18957c036f1c4628a624640",-94.15082918,44.76958513)
_T0,_th=uv_transform(ANG)
T=lambda u,v:_T0(u+CU,v+CV)  # centre model on footprint uv bbox centre
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    # 1909 front block (south), older/rear block north, 1958 west box - stepped within merged footprint
    s.walls(-17,17,-20,-2,0,EAVE)
    s.roof_hip(-17,17,-20,-2,EAVE,TOTAL,6.0,over=0.35)
    s.walls(-14,12,-2,16,0,8.6); s.roof_hip(-14,12,-2,16,8.6,11.0,5.0,over=0.3)
    s.walls(-28,-17,-16,2,0,8.0)  # 1958 west addition
#S2
    SF=((17,-20),(-17,-20))
    for t in (0.08,0.19,0.30,0.70,0.81,0.92):
        s.win(SF,t,1.5,1.2,4.2); s.win(SF,t,1.5,5.6,9.2)
    s.win(SF,0.5,2.6,0.3,5.2,'door'); s.win(SF,0.5,2.2,6.0,9.2)
    for t in (0.15,0.35,0.55,0.75):
        s.win(((-17,-20),(-17,-2)),t,1.3,5.4,8.8); s.win(((17,-2),(17,-20)),t,1.3,5.4,8.8)
    for t in (0.2,0.4,0.6,0.8): s.win(((12,16),(-14,16)),t,1.3,1.4,4.0); s.win(((12,16),(-14,16)),t,1.3,5.2,7.8)
#S3
    s.band(-17,17,-20,-2,9.55,10.2,mat='trim',off=0.16)
    s.band(-17,17,-20,-2,4.7,5.15,mat='trim',off=0.1)
    s.band(-28,-17,-16,2,7.55,8.0,mat='trim',off=0.12); s.band(-28,-17,-16,2,0,0.9,mat='trim',off=0.1)
    for u in (-3.4,3.4): s.column(u,-20.9,0.3,8.9,0.34)  # Ionic portico columns
    s.box(-5.2,5.2,-21.3,-19.9,8.9,9.55,mat='trim')
    for u in [x*2.2 for x in range(-7,8)]: s.box(u-0.09,u+0.09,-20.18,-19.95,10.2,10.95,mat='trim')  # balustrade posts front
    s.box(-16,16,-20.2,-19.9,10.9,11.1,mat='trim')
    for u,v in ((-16.6,-19.6),(16.6,-19.6),(-16.6,-2.4),(16.6,-2.4)): s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,9.55,mat='trim')  # quoins mass
    s.steps(SF,0.5,w=4.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2m/total 12.8m from nomination form, photo proportion and footprint extent; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
