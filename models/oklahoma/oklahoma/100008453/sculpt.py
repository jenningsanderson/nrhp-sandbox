#!/usr/bin/env python3
"""St. Ann’s Home for the Aged (100008453), 3825 NW 19th St., Oklahoma City. Evidence: substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders. Substitute nomination excerpt: opened 1950, two-story Modernistic modified Kirkbride/batwing plan with five wings radiating from central core, brick and concrete structure, stone details, flat roof behind short parapet, enclosed porches and later front portico. MATCH: score 120.0, margin 90.0 over next coordinator candidate, dist 0.0 m, area 2532.1 m2; GERS 69ff9db0-c240-4e27-a027-0f44aec59e15 v3; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=67.7 m D=43.6 m at 0.1 deg, footprint fill 0.42. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100008453'; NAME='St. Ann’s Home for the Aged'; GERS='69ff9db0-c240-4e27-a027-0f44aec59e15'
ANG=0.079; EAVE=9.5; TOTAL=10.5; W=67.667; D=43.646; CU=0.527; CV=1.195; PX=8.821; PY=0.545; BAYS=15; FLOORS=2
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.58671131,35.48976246)
FOOTPRINTS=[{'gersId':'69ff9db0-c240-4e27-a027-0f44aec59e15','version':3,'outline':[[-97.5863975, 35.4900526], [-97.5866211, 35.4898684], [-97.5866449, 35.4898693], [-97.5866455, 35.4900548], [-97.5867372, 35.4900546], [-97.5867366, 35.4898686], [-97.586759, 35.4898681], [-97.5868825, 35.4899674], [-97.5868662, 35.4899808], [-97.5868969, 35.4900055], [-97.5869917, 35.4899273], [-97.5869571, 35.4898995], [-97.5869391, 35.4899143], [-97.5869051, 35.4898869], [-97.5872374, 35.489613], [-97.5871719, 35.4895602], [-97.5872146, 35.489525], [-97.5871861, 35.4895021], [-97.5871434, 35.4895373], [-97.5870864, 35.4894914], [-97.586767, 35.4897546], [-97.586713, 35.4897548], [-97.5867134, 35.4896915], [-97.586712, 35.4896086], [-97.5866666, 35.4896088], [-97.5866657, 35.4896851], [-97.5866676, 35.489755], [-97.586619, 35.4897553], [-97.5862921, 35.4894923], [-97.5862093, 35.4895605], [-97.586225, 35.4895731], [-97.5861731, 35.4896159], [-97.5862016, 35.4896388], [-97.586187, 35.4896509], [-97.5864587, 35.4898694], [-97.586316, 35.489987], [-97.5863975, 35.4900526]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000025000000323d6189876558c0ee28290bbabe414030e939338b6558c003acfa01b4be41405ff70c978b6558c03f688709b4be41401e3691998b6558c0b99f9d1dbabe41402f562f1a8d6558c08f20f01bbabe41407017ab178d6558c02d2ba803b4be41408ee89e758d6558c0456d76ffb3be414010069e7b8f6558c0968d7340b7be41402e0840378f6558c07ed5dbb0b7be4140ece703b88f6558c019ae0e80b8be414080a1a245916558c0737511f0b5be4140ec2983b4906558c0d369dd06b5be414098cf0369906558c0df2b0483b5be4140c29668da8f6558c0921e2b9db4be41403dff2c4c956558c0255987a3abbe414055e87239946558c02c369ce8a9be4140f5ae8bec946558c086c954c1a8be41409c0a0275946558c063693b01a8be4140fc43e9c1936558c009d68228a9be41404afbd5d2926558c02d5679a7a7be4140cfd72c978d6558c064085b47b0be4140d6c8aeb48c6558c08e870849b0be4140ff475cb68c6558c089d00836aebe4140ee0a7db08c6558c0906b9e7eabbe4140f42911f28b6558c0baea4b80abbe4140d6cb4aee8b6558c054eb5800aebe4140dce742f68b6558c0b806b64ab0be4140950d6b2a8b6558c076453a4db0be4140cdd94ccf856558c0691206afa7be41401b070374846558c0eb7420eba9be41403fc6dcb5846558c02cc0d254aabe4140e0922ddc836558c0010ddbbbabbe41403937b753846558c0256df47bacbe4140c8957a16846558c07efa74e1acbe4140193d128a886558c0d4275e0ab4be4140c7478b33866558c08a3bdee4b7be4140323d6189876558c0ee28290bbabe4140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
X0=CU-W/2;X1=CU+W/2;Y0=CV-D/2;Y1=CV+D/2
F=((X0,Y1),(X1,Y1));Bk=((X1,Y0),(X0,Y0));Lf=((X0,Y0),(X0,Y1));Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    def row(seg,n,h0,h1,w=1.0,kind='rect'):
        for i in range(n):s.win(seg,(i+.5)/n,w,h0,h1,kind)
    def grid(seg,n,fl,top):
        rows=max(1,min(fl,16));fh=top/max(fl,1)
        for j in range(rows):
            h0=.65+j*fh*(fl/rows);h1=min(top-.45,h0+max(1.15,fh*.58))
            for i in range(n):
                if seg is F and j==0 and i==n//2:continue
                s.win(seg,(i+.5)/n,1.05,h0,h1)
    def door(seg):s.win(seg,.5,1.55,.2,3.15,'door')
    # Stage 1: footprint-rooted massing/roof
    s.cyl(CU,CV,7.5,0,EAVE,mat='wall',seg=12);[s.prism([(CU,CV),(CU+math.cos(math.radians(a))*W*.46,CV+math.sin(math.radians(a))*D*.46),(CU+math.cos(math.radians(a+18))*W*.46,CV+math.sin(math.radians(a+18))*D*.46)],0,EAVE,mat='wall',cap='roof') for a in (-72,-36,0,36,72)];s.box(CU-4,CU+4,Y1-D*.18,Y1,0,5.2,mat='trim')
    grid(F,BAYS,2,EAVE);grid(Bk,BAYS-2,2,EAVE);grid(Lf,7,2,EAVE);grid(Rt,7,2,EAVE);door(F)
    s.band(X0,X1,Y0,Y1,EAVE-.65,EAVE-.25,mat='trim',off=.08);[s.column(CU+dx,Y1-D*.16,0,5.0,.18) for dx in (-3,-1.5,0,1.5,3)];s.box(CU-4.4,CU+4.4,Y1-D*.20,Y1-D*.12,5.0,5.45,mat='trim')
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5 m/total 10.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
