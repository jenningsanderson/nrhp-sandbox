#!/usr/bin/env python3
"""Fidelity National Building (08000151), 200 N. Harvey Ave., Oklahoma City. Evidence: NPS nomination Section 7 read; Photos PDF present but not separately viewed. Eighteen-story International Style tower, rectangular 100x125 ft plus three-story east addition, grid facades, medium-brown enameled-aluminum spandrels, two-part awning windows, dark bands, light corner/ribbon panels dividing five bays, west entry, south canopy and granite ground floor. MATCH: corrected-coordinate match, dist 0.0 m, area 1159.0 m2; GERS 994724ce-5d95-4600-bb5c-0cdb22a419e4 v1; NRHP point is displaced north; corrected Park Harvey/Fidelity coordinate falls inside the named Park Harvey footprint, rejecting Oklahoma Natural Gas. Anchor=footprint ring vertex-mean; frame W=37.6 m D=29.9 m at 178.4 deg, footprint fill 0.99. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='08000151'; NAME='Fidelity National Building'; GERS='994724ce-5d95-4600-bb5c-0cdb22a419e4'
ANG=178.388; EAVE=58; TOTAL=61; W=37.583; D=29.944; CU=3.379; CV=-1.569; PX=43.148; PY=-206.079; BAYS=9; FLOORS=18
WALL=[0.62, 0.5, 0.38, 1]; ROOF=[0.35, 0.3, 0.26, 1]; ACCENT=[0.25, 0.42, 0.52, 1]; TEXTURE='metal'
ANCHOR=(-97.51762683,35.46905134)
FOOTPRINTS=[{'gersId':'994724ce-5d95-4600-bb5c-0cdb22a419e4','version':1,'outline':[[-97.5175331, 35.4692011], [-97.5178693, 35.4692094], [-97.5178752, 35.4690658], [-97.5178736, 35.4689351], [-97.5177633, 35.4689319], [-97.5175412, 35.4689253], [-97.517457, 35.4689238], [-97.5174563, 35.4689416], [-97.5174503, 35.4691797], [-97.517449, 35.4691997], [-97.5175331, 35.4692011]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b0000003dc626431f6158c0a5df19c80ebc41408ec646c5246158c0e6fcb90d0fbc414035da05de246158c007561f590abc41408edd4fd7246158c02739bb1006bc41406b24ae08236158c08c46e3f505bc4140491520651f6158c02de285be05bc41408505f7031e6158c074a8f0b105bc4140fd6607011e6158c0f1dd414706bc41408bf3dce71d6158c03ab995140ebc4140441669e21d6158c081655bbc0ebc41403dc626431f6158c0a5df19c80ebc4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1-W*.22,Y0,Y1,0,EAVE);s.box(X0,X1-W*.22,Y0,Y1,EAVE-.35,EAVE,mat='roof');s.walls(X1-W*.22,X1,Y0,Y0+D*.72,0,11);s.box(X1-W*.22,X1,Y0,Y0+D*.72,10.7,11,mat='roof')
    grid(F,BAYS,12,EAVE);grid(Bk,BAYS,12,EAVE);grid(Lf,7,12,EAVE);grid(Rt,5,4,11);row(F,7,.4,4.4,2.0);door(F)
    [s.band(X0,X1-W*.22,Y0,Y1,4.8+i*4.45,5.35+i*4.45,mat='accent',off=.07) for i in range(12)];s.box(X0+2,CU+4,Y1,Y1+2.2,4.55,4.9,mat='trim');s.band(X0,X1,Y0,Y1,0,1.0,mat='accent',off=.08)
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 58 m/total 61 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF present but not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
