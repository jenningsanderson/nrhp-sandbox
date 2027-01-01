#!/usr/bin/env python3
"""McBirney, James H., House (76001577), 1414 S. Galveston, Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. McBirney Mansion 1927-28, three/four-level Tudor Gothic brick/stone/stucco, steep gables, arched front entrance, grouped casements, stone trim, photo front from SE with circular drive; irregular picturesque massing.
MATCH: nearest 25.8m score 14.2 area 482 - assumptive identity_held (road/address convergence, no other house-scale candidate); garage-scale 78m2 candidate rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.6deg from east; model rect u[-10.66,21.12] v[-13.44,12.65] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="76001577"; NAME='McBirney, James H., House'; GERS="6e7b2f5f-6dee-4350-8c7b-6f8a2271c110"
ANG=-0.63; EAVE=10; TOTAL=13
U0,U1,V0,V1=-10.66,21.12,-13.44,12.65
WALL=[0.62, 0.52, 0.44, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="stone"
ANCHOR=(-95.99768017,36.14193391)
FOOTPRINTS=[
 {'gersId': '6e7b2f5f-6dee-4350-8c7b-6f8a2271c110', 'version': 2, 'outline': [[-95.9977413, 36.1420162], [-95.9977976, 36.1420167], [-95.9977986, 36.1419478], [-95.9977661, 36.1419475], [-95.9977667, 36.1419025], [-95.9977844, 36.1419027], [-95.9977851, 36.141851], [-95.9977464, 36.1418506], [-95.9977469, 36.1418129], [-95.9976151, 36.1418117], [-95.9976146, 36.1418468], [-95.9974464, 36.1418453], [-95.9974454, 36.1419185], [-95.9975867, 36.1419199], [-95.9975859, 36.1419772], [-95.9976336, 36.1419777], [-95.997633, 36.1420177], [-95.9976846, 36.1420182], [-95.9976842, 36.1420483], [-95.9977409, 36.1420489], [-95.9977413, 36.1420162]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000965753fedaff57c048403b962d124240bf0177eadbff57c030fe6c9a2d124240a7bfa8eedbff57c09c5e73582b124240ae235866dbff57c0de1fef552b1242406c62dc68dbff57c03e5c72dc29124240609d19b3dbff57c068db1fde29124240e93b09b6dbff57c0d4f36e2c28124240e96cb713dbff57c080f5132928124240dd4bd015dbff57c051d3d3ec26124240bb1f01edd8ff57c057d8c2e226124240c740e8ead8ff57c06985330928124240d4e06c29d6ff57c0b04b9efc27124240ec223b25d6ff57c04419aa622a1242402cdbe275d8ff57c06793686e2a124240d9dc8772d8ff57c08a63134f2c1242400259993ad9ff57c0722145532c124240431a1538d9ff57c0007ad0a22d124240432e8210daff57c0e93702a72d12424019afd40edaff57c0e87981a32e1242406cd8a5fcdaff57c065f789a82e124240965753fedaff57c048403b962d124240",-95.99768017,36.14193391)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+3,U1-3,V0+3,V1-3,0,EAVE); s.roof_gable(U0+3,U1-3,V0+3,V1-3,EAVE,TOTAL,axis='u',over=0.35); s.walls(U0,U0+8,V0,V0+10,0,7); s.roof_gable(U0,U0+8,V0,V0+10,7,10,axis='v',over=0.3)
    [s.win(F,t,1.1,h,h+1.9) for t in (0.25,0.42,0.68,0.85) for h in (1.2,4.8,8.0)]; s.win(F,0.55,1.7,0.2,3.2,'arch'); [s.win(Rt,t,1.1,h,h+1.9) for t in (0.3,0.55,0.8) for h in (1.2,4.8)]
    s.box((U0+U1)/2-2,(U0+U1)/2+2,V1-3,V1-1.2,3.4,3.8,mat='roof'); [s.dormer(u,V1-4,'N',9.6,w=1.2,h=1.5) for u in (U0+8,U1-8)]; s.chimney(U1-5,(V0+V1)/2,10,13.6,1.0); s.chimney(U0+5,V0+4,8,11,0.9); s.steps(F,0.55,w=2.6,top=0.7,n=3)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    _fh = min(EAVE, 15.0)
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10m/total 13m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
