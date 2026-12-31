#!/usr/bin/env python3
"""President's House (13000315), E. Farm Rd., Magnolia.
Evidence: 1958 Mid-Century Modern SAU President's House (Wittenberg, Delony & Davidson): long low modified-cross plan, brown brick + vertical wood board, flat built-up tar roof with projecting eaves, small high front/north windows, rear/south sliding glass doors to terrace, central front projection (former garage below, balcony/bathroom above), broad concrete entry steps. Section 7 + embedded photos viewed; Photos PDF is an invalid placeholder.
MATCH: NRHP point is ~207m north of the building; nomination coordinates 33.295965,-93.233049 fall inside Overture 'Alumni Center' footprint f014f03b (the former President's House/Welcome Center, now Alumni/Foundation), area 854.8m2, dist 199.6m from the erroneous NRHP point. Identity by nomination coordinates + name/function convergence; identity_held for point error and long complex footprint.
Frame: u at 0deg from east, W=62.9m D=24.4m from footprint bbox; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="13000315"; NAME="President's House"; GERS="f014f03b-c599-42f2-82c7-9d1f28388be8"
ANG=0; EAVE=3.6; TOTAL=4.2; W=62.9; D=24.4
WALL=[0.42, 0.28, 0.22, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-93.23310272,33.29593439)
FOOTPRINTS=[{'gersId': 'f014f03b-c599-42f2-82c7-9d1f28388be8', 'version': 2, 'outline': [[-93.2333221, 33.2960191], [-93.2334932, 33.2960216], [-93.2334935, 33.2958894], [-93.2330676, 33.2958813], [-93.2330633, 33.2958494], [-93.2330213, 33.2958453], [-93.2330194, 33.295805], [-93.2329303, 33.2958007], [-93.2329286, 33.2958727], [-93.232989, 33.2958754], [-93.232987, 33.2959129], [-93.2328178, 33.2959111], [-93.232819, 33.2959833], [-93.2330176, 33.2959872], [-93.2330207, 33.2960213], [-93.2331223, 33.2960217], [-93.233122, 33.2959871], [-93.2332499, 33.2959869], [-93.2332487, 33.2960078], [-93.233321, 33.2960086], [-93.2333221, 33.2960191]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000c73bd1bfee4e57c0e5be30f4e3a54040a875768df14e57c06e742909e4a540400795b88ef14e57c0d51d30b4dfa5404076f05d94ea4e57c0bd7f3d70dfa5404076d95482ea4e57c047c5a464dea540405fb12bd2e94e57c071164042dea54040599533cae94e57c0247f30f0dca54040d72f7d54e84e57c024511eccdca5404065d35b4de84e57c0bd231928dfa54040fad4b14ae94e57c07058bf3edfa5404029594e42e94e57c075fb5179e0a540404f3ba17ce64e57c0fe82386ae0a54040ccb8a981e64e57c0c2d4e0c7e2a540401dd9a6c2e94e57c06e0498e8e2a54040a072a7cfe94e57c0af35a506e4a54040f99dcb79eb4e57c00234000ae4a54040997e8978eb4e57c0d944c1e7e2a54040e612fd90ed4e57c0b0c513e6e2a540406995f48bed4e57c0322e6695e3a54040151e34bbee4e57c0d92a1c9ce3a54040c73bd1bfee4e57c0e5be30f4e3a54040",-93.23310272,33.29593439)
_T0,_th=uv_transform(ANG)
def T(u,v):
    return _T0(u+-4.92,v+-2.56)
W2=W/2; D2=D/2
Nf=((-W2,D2),(W2,D2)); Sf=((W2,-D2),(-W2,-D2)); Ef=((W2,-D2),(W2,D2)); Wf=((-W2,D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2+3.2,D2-4.2,0,EAVE)
    s.walls(-4.2,4.2,D2-4.2,D2,0,4.0)
    s.walls(-5.5,5.5,-D2,-D2+3.2,0,3.3)
    s.box(-W2-0.5,W2+0.5,-D2+2.7,D2-3.7,EAVE,TOTAL,mat='roof')
    s.box(-4.7,4.7,D2-4.7,D2+0.4,4.0,4.35,mat='roof')
    s.box(-6,6,-D2-0.4,-D2+3.7,3.3,3.65,mat='roof')
    # Stage 2: openings/features
    for t in (0.06,0.14,0.22,0.30,0.38,0.62,0.70,0.78,0.86,0.94):
        s.win(Nf,t,1.5,2.15,3.05)
    s.win(Nf,0.5,1.7,0.25,2.6,'door')
    for t in (0.12,0.26,0.40,0.60,0.74,0.88):
        s.win(Sf,t,3.2,0.35,2.75)
    for t in (0.3,0.7):
        s.win(Ef,t,1.6,1.5,2.8); s.win(Wf,t,1.6,1.5,2.8)
    # Stage 3: materials/refinement
    for u in (-24,-16,16,24):
        s.box(u-2.2,u+2.2,D2-4.28,D2-4.12,0.15,3.55,mat='accent')
    s.rail(((-4.2,D2-0.15),(4.2,D2-0.15)),4.35,5.05,n=11)
    s.box(-14,14,-D2-2.2,-D2+0.2,0,0.22,mat='trim')
    s.steps(Nf,0.5,w=3.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.2m from nomination form, storey count and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Text PDF embedded photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
