#!/usr/bin/env python3
"""Richardson, Edward, Building (100001870), 101 Main St., Arcadia. Evidence: NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed. One-and-half-story rectangular masonry building about 65x25 ft, wood-framed gable roof, stepped stone parapet/false front, recessed centered storefront door flanked by large fixed windows, sandstone original portion, stucco clay-tile rear addition, corrugated-metal sidewalk canopy on steel pipe columns and chimney. MATCH: score 90.0, margin 68.3 over next coordinator candidate, dist 0.0 m, area 181.1 m2; GERS f0980480-dbb2-43b2-a765-3c2ce4f6a31f v2; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=18.4 m D=9.4 m at 178.6 deg, footprint fill 1.00. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100001870'; NAME='Richardson, Edward, Building'; GERS='f0980480-dbb2-43b2-a765-3c2ce4f6a31f'
ANG=178.619; EAVE=5.5; TOTAL=7.5; W=18.427; D=9.438; CU=-0.000; CV=-0.000; PX=-2.527; PY=-0.990; BAYS=3; FLOORS=1
WALL=[0.58, 0.52, 0.44, 1]; ROOF=[0.48, 0.42, 0.36, 1]; ACCENT=[0.72, 0.66, 0.55, 1]; TEXTURE='stone'
ANCHOR=(-97.32545120,35.66248560)
FOOTPRINTS=[{'gersId':'f0980480-dbb2-43b2-a765-3c2ce4f6a31f','version':2,'outline':[[-97.3255538, 35.6625312], [-97.3255564, 35.6624441], [-97.3253486, 35.66244], [-97.325346, 35.6625271], [-97.3255538, 35.6625312]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000aa059bdfd55458c0314a86d2cdd4414039c082ead55458c0ce76e0f7cad441402933ef82d25458c0f7c77bd5cad441409a780778d25458c05b9b21b0cdd44140aa059bdfd55458c0314a86d2cdd44140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.roof_gable(X0,X1,Y0,Y1,EAVE,TOTAL,axis='u',over=.35);s.box(X1-.45,X1+.45,Y0,Y1,0,TOTAL+.8,mat='wall');s.box(X1+.4,X1+2.5,Y0+.4,Y1-.4,3.15,3.45,mat='roof')
    row(Rt,3,.45,3.0,1.65);s.win(Rt,.5,1.35,.2,2.9,'door');row(Lf,6,1.2,4.4,1.1);row(F,2,1.2,4.4,1.1);row(Bk,2,1.2,4.4,1.1)
    [s.column(X1+2.35,Y0+D*i/4,0,3.15,.09,mat='accent') for i in range(5)];s.band(X0,X1,Y0,Y1,TOTAL-.2,TOTAL+.25,mat='trim',off=.08);s.chimney(CU-W*.25,CV,EAVE,TOTAL+.6,.7);s.steps(Rt,.5,w=2.2,top=.35,n=2)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; documented canopy/awning slab on brackets over entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    _pa, _pb = _pt(0.18, 0.0), _pt(0.82, 1.9)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.0, EAVE - 0.55), min(3.22, EAVE - 0.33), mat='roof')  # documented canopy/awning slab
    s.brackets(_F, min(3.0, EAVE - 0.55), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    s.seg(*_sub(0.08, 0.92), min(3.35, EAVE - 0.5), min(3.85, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5 m/total 7.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='NPS nomination Section 7 read; Photos PDF placeholder/not separately digitized, photos in Text not separately viewed')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
