#!/usr/bin/env python3
"""Bradford, William L., Building (100007545), 27 East Sheridan Ave., Oklahoma City. Evidence: substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders. Substitute evidence: built 1909, four-story red-brick warehouse with corbeled brick cornice and Classical Revival reference. Warehouse bay rhythm and storefronts inferred. MATCH: score 90.0, margin 57.2 over next coordinator candidate, dist 0.0 m, area 641.6 m2; GERS ed33fc48-3a92-4ef2-ad1f-8b5015c40e4a v1; Coordinator candidate retained after true-nearest/size/name check. Anchor=footprint ring vertex-mean; frame W=41.6 m D=15.2 m at -91.7 deg, footprint fill 0.98. Explicit per-building dimensions/features; no procedural generator."""
import math, sys
from pathlib import Path
REF='100007545'; NAME='Bradford, William L., Building'; GERS='ed33fc48-3a92-4ef2-ad1f-8b5015c40e4a'
ANG=-91.745; EAVE=15.5; TOTAL=16.5; W=41.614; D=15.168; CU=6.051; CV=-0.006; PX=6.618; PY=0.460; BAYS=11; FLOORS=4
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.51103085,35.46683397)
FOOTPRINTS=[{'gersId':'ed33fc48-3a92-4ef2-ad1f-8b5015c40e4a','version':1,'outline':[[-97.51111, 35.4669691], [-97.5111116, 35.4669321], [-97.5111254, 35.4665894], [-97.5109545, 35.4665922], [-97.5109431, 35.4669519], [-97.5109405, 35.4669691], [-97.51111, 35.4669691]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline"));sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000700000026aab706b66058c00c5fbaa4c5bb4140cda66d0db66058c0ef79596ec4bb4140ea494f47b66058c083d49233b9bb41409ecf807ab36058c0cbc80f4bb9bb41407b27b04ab36058c00ca77114c5bb4140ec6cc83fb36058c00c5fbaa4c5bb414026aab706b66058c00c5fbaa4c5bb4140',ANCHOR[0],ANCHOR[1])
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
    s.walls(X0,X1,Y0,Y1,0,EAVE);s.box(X0,X1,Y0,Y1,EAVE-.28,EAVE,mat='roof')
    grid(F,BAYS,4,EAVE);grid(Bk,BAYS-1,4,EAVE);grid(Lf,3,4,EAVE);grid(Rt,3,4,EAVE);row(F,7,.4,3.8,2.1);door(F)
    s.band(X0,X1,Y0,Y1,EAVE-1.15,EAVE-.45,mat='accent',off=.14);s.band(X0,X1,Y0,Y1,3.9,4.25,mat='trim',off=.08);[s.box(X0+W*i/10-.25,X0+W*i/10+.25,Y1,Y1+.2,0,EAVE,mat='accent') for i in range(11)]
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; service/garage bay door with header on front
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 15.5 m/total 16.5 m from documented form/story count and footprint scale; Overture height not relied on where inconsistent.",photo_credit='substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders')
def main():print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":main()
