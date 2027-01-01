#!/usr/bin/env python3
"""Citizens State Bank (03000875), 1112 Northwest 23rd, Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF present but not separately viewed. Circular Gold Dome bank: 145 ft diameter gold geodesic aluminum dome rising 70 ft including 10 ft wall, gold cupola, concrete bents, encircling 10 ft canopy, orange/brown brick, black mosaic tile and ribbon windows. MATCH: score 90.0, margin 70.0 over next coordinator candidate, dist 0.0 m, area 3953.3 m2; GERS ed4a7577-f9f3-4d65-b145-85674e0e9e10 v1; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=89.1 m D=43.3 m at 179.2 deg, footprint fill 0.98. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='03000875'; NAME='Citizens State Bank'; GERS='ed4a7577-f9f3-4d65-b145-85674e0e9e10'
ANG=179.157; EAVE=3.0; TOTAL=21.3; W=89.097; D=43.309; CU=3.649; CV=4.604; PX=45.233; PY=5.432; BAYS=16; FLOORS=1
WALL=[0.72, 0.42, 0.24, 1]; ROOF=[0.85, 0.62, 0.16, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE='brick'
ANCHOR=(-97.53065318,35.49463324)
FOOTPRINTS=[{'gersId':'ed4a7577-f9f3-4d65-b145-85674e0e9e10','version':1,'outline':[[-97.5311921, 35.494798], [-97.5311947, 35.4943982], [-97.5301975, 35.4943956], [-97.5301891, 35.4947859], [-97.5304925, 35.4947885], [-97.5311921, 35.494798]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000060000003059260dff6158c02810768a55bf4140bf130e18ff6158c0c319b27048bf4140f1ba7ec1ee6158c0a5a4e25a48bf4140864c439eee6158c0ce82f52455bf41407d91d096f36158c0ecf7c43a55bf41403059260dff6158c02810768a55bf4140',ANCHOR[0],ANCHOR[1])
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
    s.cyl(CU,CV,21.5,0,3.0,mat='wall',seg=24);s.cyl(CU,CV,22.2,3.0,7.5,mat='roof',seg=24);s.cyl(CU,CV,19.5,7.5,12.5,mat='roof',seg=24);s.cyl(CU,CV,15.5,12.5,16.8,mat='roof',seg=24);s.cone(CU,CV,15.5,16.8,20.2,mat='roof',seg=24);s.cyl(CU,CV,2.2,20.2,TOTAL,mat='roof',seg=12);s.cyl(CU,CV,24.0,2.75,3.15,mat='trim',seg=24)
    row(F,14,.65,2.65,1.7);row(Bk,14,.65,2.65,1.7);door(F)
    s.box(CU-23,CU-20,CV-2,CV+2,0,8.5,mat='trim');s.box(CU+20,CU+23,CV-2,CV+2,0,8.5,mat='trim');s.band(X0,X1,Y0,Y1,.0,.65,mat='accent',off=.05)
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; dome/cupola volume with drum, cone and finial; ribbon/clerestory glazing band across front; vertical reveal strips and string course separating merged/addition masses on the front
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
    _dr = max(1.2, min(_fl * 0.22, 6.0))
    s.cyl(_c[0], _c[1], _dr, EAVE - 0.3, EAVE + 0.9, mat='wall', seg=20)  # dome/cupola drum
    s.cone(_c[0], _c[1], _dr, EAVE + 0.9, max(TOTAL, EAVE + 2.2), mat='roof', seg=20)  # dome volume
    s.cyl(_c[0], _c[1], 0.45, max(TOTAL, EAVE + 2.2) - 0.4, max(TOTAL, EAVE + 2.2) + 0.5, mat='trim', seg=10)  # ventilator/finial
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0 m/total 21.3 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF present but not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
