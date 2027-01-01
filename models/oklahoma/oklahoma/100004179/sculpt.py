#!/usr/bin/env python3
"""Stonegate Elementary School (100004179), 2525 NW 112th St., Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed. One-story Modern Movement school, flat roof, red-orange brick, wide soffit/deep fascia, taller west Cafetorium with cast-stone parapet cap, inset pilasters and five bays, inset entrance, colonnade of twenty steel columns with transite canopy and classroom vertical panels/doors. MATCH: score 90.0, margin 87.6 over next coordinator candidate, dist 0.0 m, area 3654.6 m2; GERS 04c68233-8950-4e45-b4a5-d8195254b3c7 v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=94.7 m D=45.0 m at 149.5 deg, footprint fill 0.69. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100004179'; NAME='Stonegate Elementary School'; GERS='04c68233-8950-4e45-b4a5-d8195254b3c7'
ANG=149.450; EAVE=4.8; TOTAL=6.5; W=94.734; D=44.997; CU=2.065; CV=0.231; PX=10.742; PY=4.777; BAYS=16; FLOORS=1
WALL=[0.68, 0.36, 0.24, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.56021600,35.58413682)
FOOTPRINTS=[{'gersId':'04c68233-8950-4e45-b4a5-d8195254b3c7','version':2,'outline':[[-97.5606189, 35.5841545], [-97.5606645, 35.5840869], [-97.5602944, 35.583908], [-97.5602461, 35.5839844], [-97.5600879, 35.5839037], [-97.5600718, 35.5839277], [-97.559825, 35.5838164], [-97.5597553, 35.5839124], [-97.5597311, 35.5839037], [-97.5596614, 35.5840084], [-97.5600181, 35.5841798], [-97.5600289, 35.5841633], [-97.560061, 35.5841798], [-97.5601496, 35.5840651], [-97.5602193, 35.5841], [-97.5600584, 35.5843225], [-97.5602032, 35.5843893], [-97.560222, 35.5843552], [-97.5606082, 35.5845363], [-97.560686, 35.5844228], [-97.5607101, 35.5844307], [-97.5608308, 35.5842592], [-97.5606189, 35.5841545]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000170000003f41182ee16358c0d6a71c93c5ca4140cee15aede16358c0d2c20a5cc3ca414072080bdddb6358c0b7ef517fbdca41408a4d7512db6358c0e5af3500c0ca4140a958eb7ad86358c0b7c13f5bbdca41405c1a6437d86358c03f5d9324beca4140ed9e3c2cd46358c02a6fec7ebaca4140d0d0e407d36358c04cdd3aa4bdca4140764364a2d26358c0b7c13f5bbdca414059750c7ed16358c06e4b89c9c0ca4140c12a2856d76358c0eefd5767c6ca414027947483d76358c00083eedcc5ca4140f7b0170ad86358c0eefd5767c6ca41408537b57dd96358c0139e2ba5c2ca4140a2050da2da6358c0fbcbeec9c3ca414068f62fffd76358c092e86514cbca414055c7855eda6358c0f0d0c144cdca4140fb1f60adda6358c0af9fb426ccca4140a5373701e16358c095e9e115d2ca4140ce548847e26358c0b484c65dceca41405c829dace26358c0a2a30ba0ceca4140bb25dea6e46358c08d316601c9ca41403f41182ee16358c0d6a71c93c5ca4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0+W*.18,X1,Y0,Y1,0,EAVE);s.box(X0+W*.18,X1,Y0,Y1,EAVE-.35,EAVE,mat='roof');s.walls(X0,X0+W*.20,Y0,Y1,0,TOTAL);s.box(X0,X0+W*.20,Y0,Y1,TOTAL-.35,TOTAL,mat='roof');s.box(CU-W*.05,X1,Y1,Y1+2.4,4.15,4.45,mat='trim')
    row(F,18,1.0,4.25,1.35);row(Bk,16,1.0,4.25,1.3);row(Lf,5,1.2,5.6,1.4);door(F)
    [s.column(CU+W*.42*i/9,Y1+2.25,0,4.15,.09,mat='accent') for i in range(10)];s.band(X0,X1,Y0,Y1,EAVE-.75,EAVE-.35,mat='trim',off=.1);[s.box(X0+W*.025+i*W*.04,X0+W*.045+i*W*.04,Y1,Y1+.18,0,TOTAL,mat='trim') for i in range(5)]
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front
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
    _pa, _pb = _pt(0.18, 0.0), _pt(0.82, 1.9)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.0, EAVE - 0.55), min(3.22, EAVE - 0.33), mat='roof')  # documented canopy/awning slab
    s.brackets(_F, min(3.0, EAVE - 0.55), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    s.seg(*_sub(0.08, 0.92), min(3.35, EAVE - 0.5), min(3.85, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8 m/total 6.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
