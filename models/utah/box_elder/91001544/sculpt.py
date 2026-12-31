#!/usr/bin/env python3
"""Elberta Theatre (53 S. Main St., Brigham City).
Evidence: 1917 Elberta (Capitol) Theatre: two-story red-brick/stucco Prairie School theatre in Main St commercial row, west principal facade wider than tall, flat top with gabled parapet at each end, cornice three-quarters up, second-floor sash apartment windows, inlaid light stucco vertical/horizontal panels, 1938 Art Deco marquee with sign boards, tall protruding vertical Capitol sign (lettering not modelled), long auditorium volume east. Photo p.1 viewed (W facade).
MATCH: Point-in-footprint named 'Capitol Cinema', score 90, 596 m2 long E-W trace = facade+auditorium, margin 52.5; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="91001544"; NAME='Elberta Theatre'; GERS="f2499e4a-87e9-4011-936f-28c5754f7cc2"
ANG=0; EAVE=9.2; TOTAL=14.6
WALL=[0.58, 0.34, 0.27, 1]; ROOF=[0.38, 0.36, 0.33, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.01531361666666, 41.50923915)
FOOTPRINTS=[
 {'gersId': 'f2499e4a-87e9-4011-936f-28c5754f7cc2', 'version': 1, 'outline': [[-112.01561, 41.5093257], [-112.0156127, 41.5092017], [-112.015334, 41.5091981], [-112.0151418, 41.509195], [-112.015093, 41.5091951], [-112.0150902, 41.5093193], [-112.01561, 41.5093257]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000065df15c1ff005cc09341a49531c14440bff968ccff005cc0a74874852dc144401421753bfb005cc0b95741672dc144405df34f15f8005cc0b324404d2dc144408159a148f7005cc048e4164e2dc144405edfe23cf7005cc05e5cf45f31c1444065df15c1ff005cc09341a49531c14440",-112.01531361666666,41.50923915)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut10_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut10_panelized=True  # stage-5: panelize large planes so openings/bays read
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Stage-5: panelized roof planes (identical geometry, subdivided so
    # towers/openings are not swallowed by single-triangle painter sorting).
    def _pt(u, v, h):
        x, y = T(u, v); return [x, h, -y]
    def _quad(mat, a, b, c, d):
        n = max(1, int(max(math.dist(a, b), math.dist(d, c)) / 2.2))
        m = max(1, int(max(math.dist(a, d), math.dist(b, c)) / 2.2))
        def mix(i, j):
            p = [a[k]*(1-i/n)*(1-j/m) + b[k]*(i/n)*(1-j/m) + c[k]*(i/n)*(j/m)
                 + d[k]*(1-i/n)*(j/m) for k in range(3)]
            return _pt(p[0], p[1], p[2])
        for i in range(n):
            for j in range(m):
                s.B.g.quad(mat, mix(i, j), mix(i+1, j), mix(i+1, j+1), mix(i, j+1), u=3, v=2)
    def _tri(mat, a, b, c):
        n = max(1, int(max(math.dist(a, b), math.dist(b, c), math.dist(c, a)) / 2.2))
        def mix(i, j):
            p = [(a[k]*(n-i-j) + b[k]*i + c[k]*j) / n for k in range(3)]
            return _pt(p[0], p[1], p[2])
        for i in range(n):
            for j in range(n-i):
                s.B.g.triangle(mat, mix(i, j), mix(i+1, j), mix(i, j+1))
                if i+j < n-1:
                    s.B.g.triangle(mat, mix(i+1, j), mix(i+1, j+1), mix(i, j+1))
    def roof_gable_p(u0, u1, v0, v1, eave, ridge, axis="u", over=0.3, mat="roof", gable="wall"):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if axis == "u":
            vm = (v0+v1)/2
            _quad(mat, (u0, v0, eave), (u1, v0, eave), (u1, vm, ridge), (u0, vm, ridge))
            _quad(mat, (u1, v1, eave), (u0, v1, eave), (u0, vm, ridge), (u1, vm, ridge))
            for u in (u0+over, u1-over):
                _tri(gable, (u, v0+over, eave), (u, v1-over, eave), (u, vm, ridge))
        else:
            um = (u0+u1)/2
            _quad(mat, (u1, v0, eave), (u1, v1, eave), (um, v1, ridge), (um, v0, ridge))
            _quad(mat, (u0, v1, eave), (u0, v0, eave), (um, v0, ridge), (um, v1, ridge))
            for v in (v0+over, v1-over):
                _tri(gable, (u0+over, v, eave), (u1-over, v, eave), (um, v, ridge))
    def roof_hip_p(u0, u1, v0, v1, eave, ridge, inset, over=0.3, mat="roof"):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if (u1-u0) >= (v1-v0):
            vm = (v0+v1)/2; a, b = u0+inset, u1-inset
            _quad(mat, (u0, v0, eave), (u1, v0, eave), (b, vm, ridge), (a, vm, ridge))
            _quad(mat, (u1, v1, eave), (u0, v1, eave), (a, vm, ridge), (b, vm, ridge))
            _tri(mat, (u1, v0, eave), (u1, v1, eave), (b, vm, ridge))
            _tri(mat, (u0, v1, eave), (u0, v0, eave), (a, vm, ridge))
        else:
            um = (u0+u1)/2; a, b = v0+inset, v1-inset
            _quad(mat, (u1, v0, eave), (u1, v1, eave), (um, b, ridge), (um, a, ridge))
            _quad(mat, (u0, v1, eave), (u0, v0, eave), (um, a, ridge), (um, b, ridge))
            _tri(mat, (u0, v1, eave), (u1, v1, eave), (um, b, ridge))
            _tri(mat, (u1, v0, eave), (u0, v0, eave), (um, a, ridge))
    s.walls(U0+1.0,U0+9.0,V0+0.6,V1-0.6,0,9.2)  # west facade block
    s.walls(U0+8.0,U1-0.8,V0+1.9,V1-1.9,0,7.0)  # auditorium east, subordinated stage 5
    s.box(U0+0.7,U0+9.3,V0+0.3,V1-0.3,9.2,9.65,mat='roof')
    s.box(U0+7.7,U1-0.5,V0+1.6,V1-1.6,7.0,7.45,mat='roof')
    s.pyramid(U0+1.6,V0+1.4,1.5,1.2,9.2,10.4,mat='wall'); s.pyramid(U0+1.6,V1-1.4,1.5,1.2,9.2,10.4,mat='wall')  # gabled parapet ends
    s.box(U0+0.35,U0+1.15,CV-0.42,CV+0.42,4.2,14.6,mat='accent')  # tall vertical sign blade, lettering not modelled
    W((U0+1.0,V0+0.6),(U0+1.0,V1-0.6),[0.5],2.4,0,3.6,'door')
    W((U0+1.0,V0+0.6),(U0+1.0,V1-0.6),[0.16,0.84],2.2,0.7,3.6)  # storefronts
    for t in (0.14,0.3,0.7,0.86): W((U0+1.0,V0+0.6),(U0+1.0,V1-0.6),[t],1.1,5.6,8.2)  # apartment sash
    W((U0+1.0,V0+0.6),(U0+1.0,V1-0.6),[0.5],1.2,5.6,8.2)
    s.box(U0-0.9,U0+1.1,CV-3.4,CV+3.4,3.7,4.35,mat='trim')  # marquee canopy
    s.box(U0-0.95,U0-0.7,CV-3.4,CV+3.4,3.0,4.35,mat='accent')  # marquee sign board
    s.band(U0+1.0,U0+9.0,V0+0.6,V1-0.6,6.9,7.25,mat='trim',off=0.09)  # cornice 3/4 up
    for v in (V0+1.6,CV-2.2,CV+2.2,V1-1.6): s.box(U0+0.82,U0+1.08,v-0.42,v+0.42,4.4,9.2,mat='trim')  # stucco inlay piers
    # Stage 5 fix: west facade as primary volume, marquee + vertical sign.
    s.walls(U0+0.55,U0+9.0,V0+0.35,V1-0.35,0,9.45)  # wider-than-tall west facade block
    s.box(U0+0.3,U0+9.3,V0+0.1,V1-0.1,9.45,9.85,mat='roof')  # flat top
    for v in (V0+1.35,V1-1.35):
        roof_gable_p(U0+0.55,U0+3.4,v-1.25,v+1.25,9.45,11.1,axis='u',over=0.3,gable='wall')  # gabled parapet ends
    s.band(U0+0.55,U0+9.0,V0+0.35,V1-0.35,6.85,7.3,mat='trim',off=0.15)  # cornice three-quarters up
    for v in (V0+1.6,CV-2.2,CV+2.2,V1-1.6): s.box(U0+0.32,U0+0.62,v-0.55,v+0.55,4.35,9.45,mat='trim')  # inlaid stucco panels/piers
    for t in (0.14,0.3,0.5,0.7,0.86): W((U0+0.55,V0+0.35),(U0+0.55,V1-0.35),[t],1.2,5.55,8.3)  # apartment sash
    W((U0+0.55,V0+0.35),(U0+0.55,V1-0.35),[0.16,0.84],2.5,0.65,3.65); W((U0+0.55,V0+0.35),(U0+0.55,V1-0.35),[0.5],2.6,0,3.65,'door')
    s.box(U0-1.7,U0+0.7,CV-3.7,CV+3.7,3.75,4.5,mat='trim')  # projecting Art Deco marquee
    s.box(U0-1.8,U0-1.45,CV-3.7,CV+3.7,2.95,4.5,mat='accent')  # marquee sign board (no lettering)
    for v in (CV-3.4,CV+3.4): s.column(U0-1.45,v,0,3.8,0.14)
    s.box(U0+0.28,U0+1.22,CV-0.5,CV+0.5,13.9,14.65,mat='trim')  # sign cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Facade parapet 9.2, vertical sign 13.0 m from photo proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
