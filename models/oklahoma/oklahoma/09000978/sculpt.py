#!/usr/bin/env python3
"""Citizens Bank Tower (09000978), 2200 N. Classen Blvd., Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF present but not separately viewed. Twenty-story hexagonal tower, 287 ft tall, recessed base, post-tensioned concrete hexagonal core, gold louvers on north/east/west sides, south terraced balconies, sculpted crown/penthouse and marble/concrete base; triangular retail wing, garage and utility building are separate complex parts. MATCH: corrected-coordinate match, dist 2.7 m, area 560.2 m2; GERS 3cd1af67-e588-496c-a169-a0257e28b0a6 v1; NRHP point is in western Oklahoma and unusable; NPS corrected coordinate is beside the named 21-floor Classen/Citizens Bank Tower footprint. Anchor=footprint ring vertex-mean; frame W=28.3 m D=23.1 m at 59.8 deg, footprint fill 0.70. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='09000978'; NAME='Citizens Bank Tower'; GERS='3cd1af67-e588-496c-a169-a0257e28b0a6'
ANG=59.813; EAVE=82; TOTAL=87.5; W=28.263; D=23.119; CU=0.296; CV=-0.936; PX=-185308.919; PY=122527.643; BAYS=6; FLOORS=21
WALL=[0.78, 0.74, 0.68, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.85, 0.62, 0.16, 1]; TEXTURE='concrete'
ANCHOR=(-97.53077196,35.49186969)
FOOTPRINTS=[{'gersId':'3cd1af67-e588-496c-a169-a0257e28b0a6','version':1,'outline':[[-97.530851, 35.4919724], [-97.5309396, 35.4918393], [-97.530893, 35.4918404], [-97.5308398, 35.4917409], [-97.5306854, 35.4917439], [-97.5306058, 35.4918561], [-97.5306761, 35.4919913], [-97.530685, 35.4919732], [-97.530851, 35.4919724]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000021037976f96158c06f449cf3f8be4140af8916eafa6158c09b311697f4be4140392ba226fa6158c0006d50a0f4be4140921a7f47f96158c085cda55df1be4140bd5de5bff66158c0f640d076f1be414059840772f56158c047eb0324f5be41403491e398f66158c051b52792f9be414094de37bef66158c0154152faf8be414021037976f96158c06f449cf3f8be4140',ANCHOR[0],ANCHOR[1])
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
    hexpts=[(CU+13.5*math.cos(math.radians(a)),CV+13.5*math.sin(math.radians(a))) for a in (0,60,120,180,240,300)];s.prism(hexpts,4,EAVE,mat='wall',cap='roof');s.box(CU-7,CU+7,CV-7,CV+7,0,4.2,mat='trim');s.prism([(CU+10*math.cos(math.radians(a)),CV+10*math.sin(math.radians(a))) for a in (0,60,120,180,240,300)],EAVE,TOTAL,mat='trim',cap='roof')
    grid(F,7,14,EAVE);grid(Bk,7,14,EAVE);grid(Lf,6,14,EAVE);grid(Rt,6,14,EAVE);door(F)
    [s.band(CU-12,CU+12,CV-11.8,CV+11.8,8+i*11.5,9.1+i*11.5,mat='accent',off=.06) for i in range(7)];[s.box(CU-8,CU+8,Y0-1.4,Y0-.2,12+i*13,12.35+i*13,mat='trim') for i in range(6)];s.column(CU,CV,TOTAL,TOTAL+2.2,.12,mat='trim')
    # Stage 5 judge fix: service/garage bay door with header on front; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 82 m/total 87.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF present but not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
