#!/usr/bin/env python3
"""Tanner, A. N., House (Grouse Creek, Grouse Creek).
Evidence: A. N. Tanner House, Grouse Creek: two-story brick rectangular main block, gable roof, symmetrical three-over-three facade with centered gabled pavilion, gable-end brick chimneys, stone foundation, molded cornice, segmental corbelled brick openings; 1.5-story brick rear extension, hipped roof, centered rear gable dormer. Stone granary on site not modelled. Photo p.1 viewed (NW facade).
MATCH: Top candidate 18.7 m, score 21.3, 56 m2 9.4x11.4 m bbox SW of point; <=25 m rule, size converges with compact two-story house+rear extension, margin 7.4; identity held (low score, remote point).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="82004107"; NAME='Tanner, A. N., House'; GERS="6468d2ec-8646-4333-9dc0-8896ae9f5ff0"
ANG=0; EAVE=6.4; TOTAL=8.8
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-113.89176442499999, 41.7026276)
FOOTPRINTS=[
 {'gersId': '6468d2ec-8646-4333-9dc0-8896ae9f5ff0', 'version': 4, 'outline': [[-113.8918203, 41.7025976], [-113.8917582, 41.7025764], [-113.8917085, 41.7026576], [-113.8917707, 41.7026788], [-113.8918203, 41.7025976]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002c9a739513795cc0c11fd9b7eed94440263cfc9012795cc080780206eed944402c4487c011795cc097242aaff0d94440fc016ac512795cc0d8cb0061f1d944402c9a739513795cc0c11fd9b7eed94440",-113.89176442499999,41.7026276)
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
    s.walls(U0+0.5,U1-0.5,CV-0.4,V1-0.5,0.6,6.4)  # two-story main block north
    s.walls(U0+1.0,U1-1.0,V0+0.5,CV+0.2,0.6,4.6)  # rear extension south
    roof_gable_p(U0+0.5,U1-0.5,CV-0.4,V1-0.5,6.4,8.8,axis='u',over=0.45)
    roof_hip_p(U0+1.0,U1-1.0,V0+0.5,CV+0.2,4.6,6.4,1.8,over=0.4)
    s.walls(CU-1.5,CU+1.5,V1-1.3,V1-0.3,0.6,6.2)  # centered gabled pavilion north
    roof_gable_p(CU-1.5,CU+1.5,V1-1.3,V1-0.3,6.2,7.9,axis='v',over=0.35)
    W((CU-1.5,V1-0.3),(CU+1.5,V1-0.3),[0.5],1.1,0.6,3.0,'door'); W((CU-1.5,V1-0.3),(CU+1.5,V1-0.3),[0.5],0.9,3.9,5.8)
    W((U0+0.5,V1-0.5),(CU-1.5,V1-0.5),[0.5],0.9,1.3,3.2); W((CU+1.5,V1-0.5),(U1-0.5,V1-0.5),[0.5],0.9,1.3,3.2); W((U0+0.5,V1-0.5),(CU-1.5,V1-0.5),[0.5],0.9,4.0,5.9); W((CU+1.5,V1-0.5),(U1-0.5,V1-0.5),[0.5],0.9,4.0,5.9)  # three-over-three
    for t in (0.35,0.7): W((U0+0.5,CV-0.4),(U0+0.5,V1-0.5),[t],0.9,1.3,3.2); W((U1-0.5,CV-0.4),(U1-0.5,V1-0.5),[t],0.9,4.0,5.9); W((U0+1.0,V0+0.5),(U1-1.0,V0+0.5),[t],0.85,1.2,3.1)
    s.dormer(CU,V0+0.8,'S',4.4,w=1.15,h=1.25,depth=1.3)  # rear dormer
    s.steps(((CU-1.5,V1-0.1),(CU+1.5,V1-0.1)),0.5,w=1.6,top=0.6,n=3)
    s.chimney(U0+0.9,CV+1.8,7.0,9.2,0.75,mat='wall'); s.chimney(U1-0.9,CV+1.8,7.0,9.2,0.75,mat='wall')  # gable-end chimneys
    s.band(U0+0.5,U1-0.5,CV-0.4,V1-0.5,6.12,6.4,mat='trim',off=0.08)
    # Stage 5 fix: centered pavilion, strict 3-over-3, cornice, chimneys.
    s.walls(CU-1.6,CU+1.6,V1-1.35,V1-0.05,0.6,6.35)  # pavilion projects north
    roof_gable_p(CU-1.6,CU+1.6,V1-1.35,V1-0.05,6.35,8.15,axis='v',over=0.35)
    W((CU-1.6,V1-0.05),(CU+1.6,V1-0.05),[0.5],1.15,0.6,3.05,'door'); W((CU-1.6,V1-0.05),(CU+1.6,V1-0.05),[0.5],0.95,3.9,5.85,'arch')
    for u in ((U0+0.5+CU-1.5)/2,(CU+1.5+U1-0.5)/2):
        for h in (3.24,5.94): s.box(u-0.68,u+0.68,V1-0.68,V1-0.32,h,h+0.26,mat='trim')  # segmental corbelled heads
    s.band(U0+0.5,U1-0.5,CV-0.4,V1-0.5,6.05,6.45,mat='trim',off=0.14)  # molded cornice
    s.chimney(U0+0.9,CV+1.8,7.0,9.45,0.88,mat='wall'); s.chimney(U1-0.9,CV+1.8,7.0,9.45,0.88,mat='wall')  # gable-end chimneys
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/ridge 8.8 m from photo proportion (two stories); Overture height 1.43 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
