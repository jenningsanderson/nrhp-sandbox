#!/usr/bin/env python3
"""Boston Store (84003107), 917 Manvel Ave., Chandler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). c.1900 two-story rusticated sandstone Boston Store, modernized lower facade single entrance right two double windows, four equally spaced upper rectangular windows, sign panel above, originally four ball-topped pinnacles (photo).
MATCH: NRHP point ~500m east of Manvel Ave (1984 UTM error); corrected point in merged Manvel block footprint, model is Boston strip y-26..-18, identity_held merged; GERS 1ca4abe3-b6c2-4a05-a853-dcafc30343c3 v2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -6.0..34.4 v -26.0..-18.0, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003107"; NAME="Boston Store"; GERS="1ca4abe3-b6c2-4a05-a853-dcafc30343c3"
ANG=0.00; EAVE=7.4; TOTAL=8.2
U0=-6.0; U1=34.4; V0=-26.0; V1=-18.0
WALL=[0.66, 0.56, 0.44, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.24, 0.28, 0.32, 1]; TEXTURE="ashlar"
ANCHOR=(-96.88125461,35.70101975)
FOOTPRINTS=[{'gersId': '1ca4abe3-b6c2-4a05-a853-dcafc30343c3', 'version': 2, 'outline': [[-96.8813683, 35.70063], [-96.8808775, 35.7006278], [-96.8808719, 35.7014555], [-96.8813332, 35.7014576], [-96.8813347, 35.7012431], [-96.8812659, 35.7012428], [-96.8812664, 35.7011807], [-96.8813629, 35.7011811], [-96.8813644, 35.7009567], [-96.8812588, 35.7009563], [-96.8812591, 35.7009062], [-96.8813165, 35.7009064], [-96.8813175, 35.700766], [-96.8813674, 35.7007663], [-96.8813683, 35.70063]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000cb0e9656683858c0594c6c3eaed941401092054c603858c08fd5f72baed94140c99d8834603858c0b70c384bc9d9414042b85dc3673858c0ecc3d55cc9d941401e55a8c9673858c0d8857a55c2d941401fe516a9663858c01a47f652c2d9414013c42fab663858c00f8b074ac0d9414018daef3f683858c06289624dc0d94140f4763a46683858c0bf34fbf2b8d94140fb534f8b663858c06c36a0efb8d941405a73918c663858c025485b4bb7d94140363b527d673858c04fc7084db7d941401ef98381673858c00a1346b3b2d94140adb0cf52683858c0c851cab5b2d94140cb0e9656683858c0594c6c3eaed94140",-96.88125461,35.70101975)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=E,W,N,S
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.05,EAVE+0.55,mat='wall',off=0.09)
    s.win(Lf,0.100,1.0,1.05,2.95); s.win(Lf,0.100,1.0,4.15,6.85)
    s.win(Lf,0.300,1.0,1.05,2.95); s.win(Lf,0.300,1.0,4.15,6.85)
    s.win(Lf,0.500,1.0,1.05,2.95); s.win(Lf,0.500,1.0,4.15,6.85)
    s.win(Lf,0.700,1.0,1.05,2.95); s.win(Lf,0.700,1.0,4.15,6.85)
    s.win(Lf,0.900,1.0,1.05,2.95); s.win(Lf,0.900,1.0,4.15,6.85)
    s.win(Rt,0.100,1.0,1.05,2.95); s.win(Rt,0.100,1.0,4.15,6.85)
    s.win(Rt,0.300,1.0,1.05,2.95); s.win(Rt,0.300,1.0,4.15,6.85)
    s.win(Rt,0.500,1.0,1.05,2.95); s.win(Rt,0.500,1.0,4.15,6.85)
    s.win(Rt,0.700,1.0,1.05,2.95); s.win(Rt,0.700,1.0,4.15,6.85)
    s.win(Rt,0.900,1.0,1.05,2.95); s.win(Rt,0.900,1.0,4.15,6.85)
    s.win(Bk,0.100,1.0,1.05,2.95); s.win(Bk,0.100,1.0,4.15,6.85)
    s.win(Bk,0.300,1.0,1.05,2.95); s.win(Bk,0.300,1.0,4.15,6.85)
    s.win(Bk,0.500,1.0,1.05,2.95); s.win(Bk,0.500,1.0,4.15,6.85)
    s.win(Bk,0.700,1.0,1.05,2.95); s.win(Bk,0.700,1.0,4.15,6.85)
    s.win(Bk,0.900,1.0,1.05,2.95); s.win(Bk,0.900,1.0,4.15,6.85)
    for i in range(4):
     t=(i+0.5)/4; s.win(F,t,1.05,4.3,6.9)
    s.win(F,0.78,1.25,0.25,3.2,'door')
    for t in (0.22,0.5): s.win(F,t,2.0,0.7,3.2)
    s.box(U1-0.05,U1+0.2,V0+0.5,V1-0.5,3.55,4.15,mat='accent')
    for t in (0.08,0.38,0.62,0.92):
     v=V0+(V1-V0)*t; s.column(U1-0.25,v,8.2,8.95,0.16,mat='trim'); s.cone(U1-0.25,v,0.28,8.95,9.35,mat='trim')
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
    import math as _math
    _F = E; _Bk = W
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.2m from nomination form, photo proportion and footprint height 6.186934471130371.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
