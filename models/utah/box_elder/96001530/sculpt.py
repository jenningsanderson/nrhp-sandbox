#!/usr/bin/env python3
"""Mountain States Telephone and Telegraph Building (20 E. 100 South St., Brigham City).
Evidence: 1916 Mountain States Telephone & Telegraph Building: rectangular one-story commercial block 36x79 ft, modest north front: large front window with three transom lights, entrance door west end with sidelight/transoms, simply decorated cornice + parapet, six windows west elevation, rear south door/bricked windows, c.1943 rear + c.1962 east additions (within trace). Photo p.1 viewed (NW corner, awnings later).
MATCH: REASSIGNED: top 56cf7afb (26 m2 shed, 22.1 m) and 242/156 m2 SW fragments rejected; chosen ceaceb28 (258 m2, 11.1x23.9 m bbox vs documented 36x79 ft = 11.0x24.1 m, 264 m2, 24.9 m, score 15.1) exact size/orientation convergence; <=25 m rule, identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="96001530"; NAME='Mountain States Telephone and Telegraph Building'; GERS="ceaceb28-bb67-47c3-b03b-bead7064eee3"
ANG=0; EAVE=4.9; TOTAL=5.6
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.01502445999999, 41.507901219999994)
FOOTPRINTS=[
 {'gersId': 'ceaceb28-bb67-47c3-b03b-bead7064eee3', 'version': 1, 'outline': [[-112.0151043, 41.5078071], [-112.0149724, 41.5078043], [-112.0149725, 41.5078561], [-112.0149715, 41.508019], [-112.0151016, 41.5080196], [-112.0151043, 41.5078071]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000dba10678f7005cc09b96b3d2ffc04440ee15cc4ef5005cc053a236bbffc04440b875374ff5005cc07c49be6d01c14440d0b7054bf5005cc0915f3fc406c144408187b36cf7005cc00edd47c906c14440dba10678f7005cc09b96b3d2ffc04440",-112.01502445999999,41.507901219999994)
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
    s.walls(U0+0.6,U1-0.6,V0+0.8,V1-0.8,0,4.9)
    s.box(U0+0.3,U1-0.3,V0+0.5,V1-0.5,4.9,5.35,mat='roof')  # parapet/flat roof
    W((U0+0.6,V1-0.8),(U1-0.6,V1-0.8),[0.62],3.2,1.0,4.1)  # large front window north
    W((U0+0.6,V1-0.8),(U1-0.6,V1-0.8),[0.18],1.5,0,3.6,'door')  # entrance west end of front
    for t in (0.14,0.3,0.46,0.62,0.78,0.92): W((U0+0.6,V0+0.8),(U0+0.6,V1-0.8),[t],0.95,1.4,3.7)  # six west windows
    for t in (0.3,0.65): W((U1-0.6,V0+0.8),(U1-0.6,V1-0.8),[t],0.95,1.4,3.7)
    W((U0+0.6,V0+0.8),(U1-0.6,V0+0.8),[0.5],1.15,0,3.2,'door')  # rear south door
    s.band(U0+0.6,U1-0.6,V0+0.8,V1-0.8,4.45,4.9,mat='trim',off=0.1)  # decorated cornice
    s.box(U0+1.2,U0+4.6,V1-0.95,V1-0.65,4.15,4.45,mat='trim')  # transom band suggestion
    # Stage 5 fix: north-front composition, six west windows, cornice.
    W((U0+0.6,V1-0.8),(U1-0.6,V1-0.8),[0.62],3.6,0.95,4.15)  # large front window
    for t in (0.47,0.62,0.77): W((U0+0.6,V1-0.8),(U1-0.6,V1-0.8),[t],1.05,3.55,4.15)  # three transom lights
    W((U0+0.6,V1-0.8),(U1-0.6,V1-0.8),[0.18],1.6,0,3.65,'door')  # west-end door
    W((U0+0.6,V1-0.8),(U1-0.6,V1-0.8),[0.045,0.315],0.45,0.6,3.65)  # sidelights
    for t in (0.14,0.3,0.46,0.62,0.78,0.92): W((U0+0.6,V0+0.8),(U0+0.6,V1-0.8),[t],1.05,1.35,3.75)  # six west windows
    s.band(U0+0.6,U1-0.6,V0+0.8,V1-0.8,4.4,4.95,mat='trim',off=0.16)  # decorated cornice
    s.brackets(((U0+0.9,V1-0.55),(U1-0.9,V1-0.55)),4.4,n=10)
    s.box(U0+0.3,U1-0.3,V0+0.5,V1-0.5,4.9,5.4,mat='roof')  # parapet
    s.box(U1-2.2,U1-0.45,V0+1.0,V1-1.0,3.9,4.25,mat='roof')  # east addition roof distinguished
    s.box(U0+0.45,U1-0.45,V0+0.65,V0+3.2,3.9,4.25,mat='roof')  # rear addition roof distinguished
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 4.9, total 5.6 m from photo (one-story commercial block); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
