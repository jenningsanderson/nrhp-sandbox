#!/usr/bin/env python3
"""Marland, E. W., Mansion (73001561), Monument Rd., Ponca City.
Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed (gate/porte-cochere detail). 1925-28 E.W. Marland Mansion 3-story native light stone irregular/U-shaped 78x184ft rubble-squared stone overhanging hipped red tile roof stone corbeling joined chimneys gabled tile caps huge rounded arch windows arcaded lower floors rectangular third floor black metal frames wrought iron balconies west arched porte-cochere.
MATCH: score 91.6 dist 0.4 area 985 name Marland Mansion fragment/merged vs 23.8x56m nomination; mansion massing inside frame. identity complex flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -84.5deg from east; model rect u[-15.91,12.28] v[-22.38,26.54] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="73001561"; NAME='Marland, E. W., Mansion'; GERS="05b9dc4f-ed35-4f30-975d-5ea87d5c34dd"
ANG=-84.48; EAVE=11.0; TOTAL=14.0
U0,U1,V0,V1=-15.91,12.28,-22.38,26.54
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.62, 0.36, 0.26, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="stone"
ANCHOR=(-97.06074524,36.71698718)
FOOTPRINTS=[
 {'gersId': '05b9dc4f-ed35-4f30-975d-5ea87d5c34dd', 'version': 2, 'outline': [[-97.0607604, 36.7171304], [-97.0609361, 36.7171169], [-97.0609237, 36.717014], [-97.0609997, 36.7170082], [-97.0609916, 36.7169411], [-97.0609098, 36.7169474], [-97.0609004, 36.716869], [-97.0607357, 36.7168816], [-97.0607378, 36.7168993], [-97.0605792, 36.7169115], [-97.0605765, 36.7168889], [-97.060436, 36.7168997], [-97.06046, 36.7171002], [-97.0606154, 36.7170882], [-97.0606114, 36.7170546], [-97.0607501, 36.7170439], [-97.0607604, 36.7171304]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000015b9967fe34358c0d47bcfedca5b424055298760e64358c05774907cca5b424049c3842ce64358c01763601dc75b42403624496be74358c05ffbb8ecc65b42402ad54f49e74358c042d4d8b9c45b424061c037f2e54358c0e3f9b1eec45b42400d94cacae54358c01442075dc25b4240c74cfd17e34358c0558db9c6c25b42406228cc20e34358c03d03345bc35b424058b49487e04358c02b508bc1c35b4240fe99417ce04358c0c62ef603c35b424011e0f42ede4358c090018f5ec35b4240d6ad9e93de4358c03f7a79f0c95b424093286a1fe14358c07baccf8bc95b4240f230a30ee14358c02239f471c85b4240a42e6354e34358c0ed253218c85b424015b9967fe34358c0d47bcfedca5b4240",-97.06074524,36.71698718)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0+8,V1-8,0,EAVE); s.walls(U0,U0+10,V0,V1,0,EAVE); s.walls(U1-10,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0+8,V1-8,EAVE,TOTAL,6.0,over=0.6); s.roof_hip(U0,U0+10,V0,V1,EAVE,13.2,4.0,over=0.5); s.roof_hip(U1-10,U1,V0,V1,EAVE,13.2,4.0,over=0.5)
    [s.win(F,t,1.8,h,h+2.8,'arch') for t in (0.15,0.32,0.5,0.68,0.85) for h in (1.0,5.0)]; [s.win(F,t,1.4,8.8,10.7) for t in (0.15,0.32,0.5,0.68,0.85)]; [s.win(Bk,t,1.8,h,h+2.8,'arch') for t in (0.2,0.45,0.7,0.9) for h in (1.0,5.0)]; s.win(F,0.5,3.0,0.2,4.2,'arch')
    s.box((U0+U1)/2-5,(U0+U1)/2+5,V1-8,V1-3,4.6,5.1,mat='roof'); [s.column(u,V1-3.6,0,4.6,0.22,mat='trim') for u in ((U0+U1)/2-4.4,(U0+U1)/2+4.4)]; [s.chimney(u,(V0+V1)/2,12.4,15.2,1.3) for u in (U0+6,U1-6)]; s.band(U0,U1,V0+8,V1-8,10.5,11.0,mat='trim',off=0.1)
    # Stage 5 judge fix: documented arched openings aligned on the front face; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 14.0m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
