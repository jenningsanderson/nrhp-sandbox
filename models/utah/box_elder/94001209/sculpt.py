#!/usr/bin/env python3
"""Howard Hotel (35 S. Main St., Brigham City).
Evidence: Howard Hotel c.1903/1914: three-story Neoclassical Revival commercial block, west Main St front red brick, side walls adobe below/brick third story, pressed-metal cornice with brackets, large sash windows upper levels, central brick arch second level, first-floor plate glass + transoms, 1931 long vertical HOTEL sign perpendicular at third level (lettering not modelled). Photo p.1 viewed (NW corner).
MATCH: Point-in-footprint, score 90, 389 m2, margin 54.8; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="94001209"; NAME='Howard Hotel'; GERS="b2ae9c6a-a88f-4091-9218-5113c447df9a"
ANG=0; EAVE=11.8; TOTAL=13.4
WALL=[0.56, 0.32, 0.25, 1]; ROOF=[0.38, 0.36, 0.33, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.0154544, 41.50964808571428)
FOOTPRINTS=[
 {'gersId': 'b2ae9c6a-a88f-4091-9218-5113c447df9a', 'version': 1, 'outline': [[-112.0156066, 41.5097212], [-112.0156082, 41.509586], [-112.015478, 41.5095851], [-112.0152965, 41.5095839], [-112.015296, 41.50962], [-112.0152949, 41.5097192], [-112.0156006, 41.5097212], [-112.0156066, 41.5097212]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000008326d3b2ff005cc0f809568b3ec144402a2389b9ff005cc0ee3f321d3ac14440aef36f97fd005cc0b383a5153ac1444092cf2b9efa005cc0b988940b3ac144409ef0129cfa005cc09ab1683a3bc14440ebd27597fa005cc057128f7a3ec1444012b3a899ff005cc0f809568b3ec144408326d3b2ff005cc0f809568b3ec14440",-112.0154544,41.50964808571428)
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
    s.walls(U0+1.0,U1-1.0,V0+0.8,V1-0.8,0,11.8)
    s.box(U0+0.65,U1-0.65,V0+0.45,V1-0.45,11.8,12.25,mat='roof')
    s.box(U0-0.15,U0+1.05,CV+2.15,CV+2.8,7.4,13.4,mat='accent')  # perpendicular vertical sign at third level, lettering not modelled
    for t in (0.16,0.38,0.62,0.84): W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[t],1.9,0.8,4.0)  # plate glass west
    W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[0.5],1.7,0,4.0,'door')
    for t in (0.13,0.3,0.7,0.87): W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[t],1.15,5.2,7.9); W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[t],1.15,8.9,11.4)
    W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[0.5],1.5,5.0,8.1,'arch')  # central brick arch
    W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[0.5],1.15,8.9,11.4)
    for t in (0.22,0.5,0.78): W((U0+1.0,V1-0.8),(U1-1.0,V1-0.8),[t],1.1,5.2,7.9); W((U0+1.0,V1-0.8),(U1-1.0,V1-0.8),[t],1.1,8.9,11.4); W((U0+1.0,V0+0.8),(U1-1.0,V0+0.8),[t],1.1,5.2,7.9)
    s.band(U0+1.0,U1-1.0,V0+0.8,V1-0.8,4.3,4.65,mat='trim',off=0.09); s.band(U0+1.0,U1-1.0,V0+0.8,V1-0.8,11.3,11.8,mat='trim',off=0.11)
    s.brackets(((U0+0.8,V0+1.0),(U0+0.8,V1-1.0)),11.3,n=12)  # cornice brackets
    # Stage 5 fix: bracketed pressed-metal cornice, arch, sash, plate glass.
    s.band(U0+1.0,U1-1.0,V0+0.8,V1-0.8,11.25,11.85,mat='trim',off=0.18)  # pressed-metal cornice
    s.brackets(((U0+0.72,V0+1.0),(U0+0.72,V1-1.0)),11.25,n=16)
    s.brackets(((U0+1.2,V1-0.55),(U1-1.2,V1-0.55)),11.25,n=16)
    W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[0.5],1.7,4.95,8.2,'arch')  # central second-level brick arch
    s.box(U0+0.7,U0+1.0,CV-1.15,CV+1.15,8.15,8.5,mat='wall')  # arch head brickwork
    for t in (0.13,0.3,0.7,0.87):
        W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[t],1.25,5.15,7.95); W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[t],1.25,8.85,11.45)  # large sash, upper levels
    for t in (0.16,0.38,0.62,0.84):
        W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[t],2.1,0.75,4.05); W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[t],2.1,3.55,4.05)  # plate glass + transoms
    s.band(U0+1.0,U1-1.0,V0+0.8,V1-0.8,7.95,8.3,mat='trim',off=0.1)  # adobe/brick side-wall split line
    s.box(U0-0.22,U0+1.12,CV+2.08,CV+2.87,12.95,13.45,mat='trim')  # sign cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Cornice 11.8, total 12.6 m from photo (three stories); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
