#!/usr/bin/env python3
"""Hotel Brigham (13 and 17 W. Forest St., Brigham City).
Evidence: Hotel Brigham 1914/1924: rectangular three-story brick commercial/hotel building, north facade to Forest St, wide overhanging eave, pairs of medium sash windows evenly spaced on two upper floors, ground-floor storefronts, two phases spliced with continuous second-story facade, twelve-foot alley separation at ground level between phases (not modelled as void). Photo p.1 viewed (N facade).
MATCH: Point-in-footprint, score 90, 627 m2, margin 62.2; accepted (trace includes both phases).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="91001543"; NAME='Hotel Brigham'; GERS="aa797a0c-2fa1-48ce-b32c-6d04616fae45"
ANG=0; EAVE=11.4; TOTAL=12.2
WALL=[0.6, 0.36, 0.28, 1]; ROOF=[0.38, 0.36, 0.33, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.0162516, 41.51012029230769)
FOOTPRINTS=[
 {'gersId': 'aa797a0c-2fa1-48ce-b32c-6d04616fae45', 'version': 1, 'outline': [[-112.0162581, 41.5101059], [-112.0159473, 41.510103], [-112.0159375, 41.5101036], [-112.0159373, 41.510222], [-112.0163037, 41.510224], [-112.0164516, 41.5102261], [-112.0164529, 41.5101338], [-112.0163928, 41.5101337], [-112.016393, 41.510044], [-112.0163938, 41.5100342], [-112.0162735, 41.5100372], [-112.0162707, 41.5100987], [-112.0162586, 41.5100976], [-112.0162581, 41.5101059]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e000000e3f2695f0a015cc092ff6e264bc1444068fdd24705015cc0b64b1b0e4bc14440ec51b81e05015cc033c923134bc144405792e11d05015cc090d959f44ec144407193ac1e0b015cc031d120054fc14440e1fd028b0d015cc06688be164fc1444029db76900d015cc0c7ca79104cc14440f4f862940c015cc0320ba30f4cc1444088b839950c015cc0b1c22d1f49c14440dcb694980c015cc0b76bf8cc48c14440a79201a00a015cc028df22e648c14440841843940a015cc0b61d09ea4ac14440d7d182610a015cc051e2cee04ac14440e3f2695f0a015cc092ff6e264bc14440",-112.0162516,41.51012029230769)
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
    s.box(U0,U1,V0,V1,0,0.6,mat='trim')
    s.walls(U0+1.2,U1-1.2,V0+1.0,V1-1.0,0.6,11.4)
    s.box(U0+0.55,U1-0.55,V0+0.35,V1-0.35,11.4,11.95,mat='roof')  # wide overhanging eave/flat roof
    for t in (0.1,0.24,0.38,0.52,0.66,0.8,0.92): W((U0+1.2,V1-1.0),(U1-1.2,V1-1.0),[t],1.35,1.0,4.0)  # north storefronts
    W((U0+1.2,V1-1.0),(U1-1.2,V1-1.0),[0.45],1.8,0.6,4.0,'door')
    for t in (0.09,0.2,0.31,0.42,0.53,0.64,0.75,0.86,0.95): W((U0+1.2,V1-1.0),(U1-1.2,V1-1.0),[t],1.05,5.2,7.7); W((U0+1.2,V1-1.0),(U1-1.2,V1-1.0),[t],1.05,8.6,11.0)  # paired sash upper floors
    for t in (0.16,0.38,0.62,0.84): W((U0+1.2,V0+1.0),(U1-1.2,V0+1.0),[t],1.05,5.2,7.7); W((U0+1.2,V0+1.0),(U1-1.2,V0+1.0),[t],1.05,8.6,11.0); W((U0+1.2,V0+1.0),(U1-1.2,V0+1.0),[t],1.2,1.0,4.0)
    for t in (0.3,0.7): W((U0+1.2,V0+1.0),(U0+1.2,V1-1.0),[t],1.05,5.2,7.7); W((U1-1.2,V0+1.0),(U1-1.2,V1-1.0),[t],1.05,8.6,11.0)
    s.band(U0+1.2,U1-1.2,V0+1.0,V1-1.0,4.25,4.6,mat='trim',off=0.09); s.band(U0+1.2,U1-1.2,V0+1.0,V1-1.0,10.95,11.4,mat='trim',off=0.09)
    s.box(CU-0.18,CU+0.18,V1-1.12,V1-0.88,0.6,11.4,mat='trim')  # phase splice line
    # Stage 5 fix: overhanging eave, paired sash, storefronts, splice/alley.
    s.box(U0+0.3,U1-0.3,V0+0.1,V1-0.1,11.35,12.0,mat='roof')  # wide overhanging eave
    s.brackets(((U0+0.9,V1-0.55),(U1-0.9,V1-0.55)),11.35,n=24)  # eave brackets, north
    for t in (0.09,0.2,0.31,0.42,0.53,0.64,0.75,0.86,0.95):
        W((U0+1.2,V1-1.0),(U1-1.2,V1-1.0),[t],1.15,5.15,7.75); W((U0+1.2,V1-1.0),(U1-1.2,V1-1.0),[t],1.15,8.55,11.05)  # paired sash, both upper floors
    for t in (0.1,0.24,0.38,0.52,0.66,0.8,0.92): W((U0+1.2,V1-1.0),(U1-1.2,V1-1.0),[t],1.6,0.95,4.05)  # storefront row
    s.box(CU-0.3,CU+0.3,V1-1.18,V1-0.82,0.6,11.4,mat='trim')  # two-phase splice pier
    s.box(CU-1.9,CU+1.9,V1-1.15,V1-0.85,4.05,4.35,mat='accent')  # alley separation shadow gap at ground level
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.4, total 12.2 m from photo (three stories, overhanging eave); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
