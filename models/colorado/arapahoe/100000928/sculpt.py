#!/usr/bin/env python3
"""Jamaica Primary School (100000928), 800 Jamaica St., Aurora, Colorado.
Evidence: Section 7 read, Photos PDF placeholder/not digitized (text-only): mid-century flat-roof single-story school, irregular courtyard layout, steel frame brick facing, large bands of windows, minimal ornament, classroom exterior doors, multi-purpose room.
MATCH: score47 dist8m name Jamaica Elementary margin38; 1656m2 courtyard school footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.1deg, W=49.6m D=51.7m centred CU=2.45 CV=3.31 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100000928"; NAME='Jamaica Primary School'; GERS="ae3893fd-3b94-462d-8128-252e1b93771d"
ANG=-0.1; EAVE=4.2; TOTAL=4.6; W=49.6; D=51.7; CU=2.45; CV=3.31
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.4, 0.4, 0.4, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='brick'
ANCHOR=(-104.862684648,39.729039656)
FOOTPRINTS=[
 {'gersId': 'ae3893fd-3b94-462d-8128-252e1b93771d', 'version': 1, 'outline': [[-104.8624754, 39.7291845], [-104.8624754, 39.7292115], [-104.862452, 39.7292114], [-104.8624517, 39.729303], [-104.8629449, 39.729304], [-104.8629453, 39.7292117], [-104.8629081, 39.7292116], [-104.8629086, 39.7290622], [-104.8629347, 39.7290623], [-104.8629349, 39.728988], [-104.8629089, 39.728988], [-104.8629091, 39.7289241], [-104.8628746, 39.728924], [-104.8628749, 39.7288375], [-104.8627961, 39.7288367], [-104.8625939, 39.7288356], [-104.8625938, 39.7288519], [-104.8625635, 39.7288518], [-104.8625631, 39.728957], [-104.8623913, 39.7289567], [-104.8623913, 39.7289827], [-104.8623665, 39.7289826], [-104.8623662, 39.7290634], [-104.8627462, 39.7290642], [-104.8627458, 39.729185], [-104.8624754, 39.7291845]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001A000000B02605CC32375AC00420EEEA55DD4340B02605CC32375AC0FD2E6CCD56DD4340AB97DF6932375AC0686F95CC56DD43404B789D6832375AC0F6EFFACC59DD434000F03E7D3A375AC0C66B5ED559DD43402A6FEC7E3A375AC027AE19CF56DD4340063DE5E239375AC092EE42CE56DD4340FA1BFEE439375AC0FADF00E951DD434059C576523A375AC08F9FD7E951DD4340EE844D533A375AC09696917A4FDD4340593B40E639375AC09696917A4FDD4340EEFA16E739375AC0146289624DDD434024E3625639375AC07FA2B2614DDD43408302A55739375AC0984C158C4ADD43407227220D38375AC0F24F5F854ADD4340A98E0BBD34375AC08C14257C4ADD4340DF2EA0BC34375AC05110E1044BDD43404ACE893D34375AC0BC500A044BDD4340214FDC3B34375AC05B9885764EDD4340B776476B31375AC09C5901744EDD4340B776476B31375AC0C6EC1B4E4FDD43409FAA420331375AC0312D454D4FDD4340408B000231375AC0F4DA11F351DD4340E46FD63B37375AC09BD7C7F951DD4340BAF0283A37375AC0ECDD1FEF55DD4340B02605CC32375AC00420EEEA55DD4340",-104.862684648,39.729039656)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.5,EAVE+0.12,mat='trim',off=0.1)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=10; SB=8
    for i,(h0,h1) in enumerate([(0.9, 3.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,2.2,h0,h1,'rect')
            s.win(Bk,t,2.2,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,2.2,h0,h1,'rect')
            s.win(Rt,t,2.2,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.2m; eave 4.2 parapet 4.6 single-story form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
