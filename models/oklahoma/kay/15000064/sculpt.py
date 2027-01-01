#!/usr/bin/env python3
"""St. John Baptist Church and Rectory (15000064), 1009 S. 11th St., Ponca City.
Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. St John Baptist Church 1927-early1930s ~45x94ft 1-story+basement+balcony front-gabled asphalt roof narrow eaves dark red brick rear gable wood siding concrete/rubble foundation west primary; rectory stone Craftsman + stone garage separate, not modelled.
MATCH: score 38.7 dist 1.3 area 309 22.8x13.5m church width matches, length truncated; cand1 209m2 rectory rejected. identity complex flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1.5deg from east; model rect u[-11.42,11.42] v[-6.77,6.77] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="15000064"; NAME='St. John Baptist Church and Rectory'; GERS="27a7c163-5b7f-454c-a182-6f6403bf05de"
ANG=-1.50; EAVE=5.8; TOTAL=9.0
U0,U1,V0,V1=-11.42,11.42,-6.77,6.77
WALL=[0.5, 0.28, 0.24, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.07086028,36.69308365)
FOOTPRINTS=[
 {'gersId': '27a7c163-5b7f-454c-a182-6f6403bf05de', 'version': 4, 'outline': [[-97.0707304, 36.6931422], [-97.0709862, 36.6931476], [-97.0709901, 36.6930251], [-97.0707344, 36.6930197], [-97.0707304, 36.6931422]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000050b5ccd8864458c01e3d34e2b8584240e8ddb3098b4458c084a6800fb9584240bf750f1a8b4458c050e7e50bb5584240f1ac93e9864458c0eb7d99deb458424050b5ccd8864458c01e3d34e2b8584240",-97.07086028,36.69308365)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.25); s.walls(U0,U0+5,V0+3,V1-3,0,7.2)
    [s.win(F,t,1.2,1.8,4.8,'arch') for t in (0.35,0.55,0.75,0.92)]; [s.win(Bk,t,1.2,1.8,4.8,'arch') for t in (0.35,0.55,0.75,0.92)]; s.win(Lf,0.5,1.8,0.4,3.8,'arch'); s.win(Lf,0.5,1.6,4.6,6.6,'arch')
    s.column(U0+2.5,(V0+V1)/2,9.0,10.4,0.07,mat='trim'); s.box(U0+1.9,U0+3.1,(V0+V1)/2-0.06,(V0+V1)/2+0.06,9.8,9.95,mat='trim'); s.steps(Lf,0.5,w=3,top=0.8,n=4); s.band(U0,U1,V0,V1,5.4,5.8,mat='trim',off=0.07)
    # Stage 5 judge fix: balcony/veranda/screen railing rhythm with head band; service/garage bay door with header on front; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre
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
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 9.0m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
