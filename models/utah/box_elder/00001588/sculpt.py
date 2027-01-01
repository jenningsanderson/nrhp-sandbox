#!/usr/bin/env python3
"""Jenson, Nels and Minnie, House (136 East 100 South, Brigham City).
Evidence: c.1893 two-and-one-half-story brick Victorian Eclectic central-block-with-projecting-bays house, one of largest in city; narrow end/primary facade north to 100 South with projecting gabled bay, covered two-story front porch with balcony, turned columns, decorative frieze/brackets; shallow bays east and west, all roofs gabled, square fixed-pane+transom bay window, paired sash above, attic casements, round-arched porch window + ocular window, 1/1 sash elsewhere. Photos p.1 viewed. Contributing second building not modelled.
MATCH: REASSIGNED: tied top 600a824a (32 m2, 4.8 m) rejected as outbuilding/garage far too small for 2.5-story largest-house; chosen aed2e15d (128 m2, 4.8 m, score 35.2) house-sized footprint west; identity held (tie/reassignment).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="00001588"; NAME='Jenson, Nels and Minnie, House'; GERS="aed2e15d-4678-4aea-9812-8357d325f6d5"
ANG=0; EAVE=7.2; TOTAL=10.4
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.3, 0.27, 0.24, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.01332926153847, 41.50790470769231)
FOOTPRINTS=[
 {'gersId': 'aed2e15d-4678-4aea-9812-8357d325f6d5', 'version': 2, 'outline': [[-112.0132879, 41.5078675], [-112.0132588, 41.5078674], [-112.0132586, 41.507901], [-112.0132584, 41.5079447], [-112.0133298, 41.5079449], [-112.0133297, 41.5079571], [-112.0133635, 41.5079572], [-112.0133636, 41.5079441], [-112.0134177, 41.5079443], [-112.0134181, 41.5078682], [-112.0133531, 41.507868], [-112.0133532, 41.5078485], [-112.013288, 41.5078483], [-112.0132879, 41.5078675]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e000000aefb7db5d9005cc0c4995fcd01c144409718703bd9005cc02fda88cc01c144400259993ad9005cc0874d64e602c144406d99c239d9005cc09956f95404c14440fbc33b65da005cc0c2d5a65604c144403164d064da005cc0b022febc04c1444072dd94f2da005cc045e2d4bd04c144403d3d00f3da005cc01cd9f04f04c1444001ace9d5db005cc045589e5104c144402a2b97d7db005cc0d5d63ed301c1444037f3f5c6da005cc0ac5791d101c14440015361c7da005cc04d69fd2d01c14440795be9b5d9005cc023ea4f2c01c14440aefb7db5d9005cc0c4995fcd01c14440",-112.01332926153847,41.50790470769231)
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
    s.box(U0,U1,V0,V1,0,0.8,mat='trim')
    s.walls(U0+1.0,U1-1.0,V0+0.8,V1-2.2,0.8,7.2)
    s.walls(CU+0.4,U1-0.6,V1-3.4,V1-0.4,0.8,7.0)  # north projecting bay
    roof_gable_p(U0+1.0,U1-1.0,V0+0.8,V1-2.2,7.2,10.4,axis='v',over=0.5)
    roof_gable_p(CU+0.4,U1-0.6,V1-3.4,V1-0.4,7.0,9.8,axis='v',over=0.45)
    roof_gable_p(U0+0.4,U0+3.2,CV-2.0,CV+1.6,6.4,8.6,axis='u',over=0.4)  # west shallow bay roof
    roof_gable_p(U1-3.2,U1-0.4,CV-2.0,CV+1.6,6.4,8.6,axis='u',over=0.4)  # east shallow bay roof
    s.box(U0+1.2,CU+0.2,V1-2.0,V1-0.3,3.55,3.8,mat='trim')  # porch balcony deck
    s.roof_shed_v(U0+1.0,CU+0.4,V1-2.2,V1-0.1,6.9,6.3,over=0.35)  # two-story porch roof
    W((U0+1.0,V1-2.2),(CU+0.4,V1-2.2),[0.5],1.15,0.8,3.1,'door')
    W((CU+0.4,V1-0.4),(U1-0.6,V1-0.4),[0.5],1.5,1.3,3.4); W((CU+0.4,V1-0.4),(U1-0.6,V1-0.4),[0.38,0.62],0.8,4.4,6.4); W((CU+0.4,V1-0.4),(U1-0.6,V1-0.4),[0.42,0.6],0.65,7.4,8.6)
    W((U0+1.0,V1-2.2),(CU+0.4,V1-2.2),[0.18],0.7,1.4,2.8,'arch'); W((U0+1.0,V1-2.2),(CU+0.4,V1-2.2),[0.82],0.65,4.5,5.4,'disc')
    for t in (0.25,0.55,0.85): W((U0+1.0,V0+0.8),(U1-1.0,V0+0.8),[t],0.95,1.4,3.4); W((U0+1.0,V0+0.8),(U1-1.0,V0+0.8),[t],0.95,4.4,6.4)
    for t in (0.3,0.7): W((U0+1.0,V0+0.8),(U0+1.0,V1-2.2),[t],0.95,1.4,3.4); W((U1-1.0,V0+0.8),(U1-1.0,V1-2.2),[t],0.95,1.4,3.4); W((U0+1.0,V0+0.8),(U0+1.0,V1-2.2),[t],0.95,4.4,6.4); W((U1-1.0,V0+0.8),(U1-1.0,V1-2.2),[t],0.95,4.4,6.4)
    for u in (U0+1.5,CU-0.6,CU+0.1): s.column(u,V1-0.55,0.8,6.35,0.13)
    s.steps(((U0+1.0,V1-0.1),(CU+0.4,V1-0.1)),0.5,w=1.7,top=0.8,n=4)
    s.band(U0+1.0,U1-1.0,V0+0.8,V1-2.2,3.8,4.05,mat='trim',off=0.07)
    s.rail(((U0+1.3,V1-0.55),(CU+0.2,V1-0.55)),3.8,4.7,n=9)
    s.brackets(((U0+1.2,V1-0.4),(CU+0.3,V1-0.4)),6.25,n=6)
    s.chimney(CU-1.5,CV,8.8,10.8,0.75,mat='wall')
    # Stage 5 fix: explicit two-story porch/balcony, frieze, square bay.
    s.box(U0+1.0,CU+0.4,V1-2.1,V1-0.15,3.5,3.85,mat='trim')  # balcony deck
    s.box(U0+0.9,CU+0.5,V1-2.3,V1-0.05,6.25,6.55,mat='roof')  # porch roof slab
    for u in (U0+1.35,CU-0.9,CU+0.15):
        s.column(u,V1-0.45,0.8,3.55,0.19); s.column(u,V1-0.45,3.85,6.3,0.17)  # turned columns, both stories
    s.band(U0+1.0,CU+0.4,V1-2.2,V1-0.2,5.85,6.28,mat='trim',off=0.1)  # decorative frieze
    s.brackets(((U0+1.1,V1-0.3),(CU+0.3,V1-0.3)),5.85,n=7)
    s.rail(((U0+1.25,V1-0.45),(CU+0.25,V1-0.45)),3.85,4.75,n=9)  # balcony rail
    s.walls(CU+0.4,U1-0.35,V1-3.4,V1-0.1,0.8,7.0)  # projecting gabled bay, north
    W((CU+0.4,V1-0.1),(U1-0.35,V1-0.1),[0.5],1.7,1.25,3.45); W((CU+0.4,V1-0.1),(U1-0.35,V1-0.1),[0.36,0.64],0.85,4.35,6.45)  # square bay + paired sash
    W((U0+1.0,V1-2.2),(CU+0.4,V1-2.2),[0.82],0.85,4.45,5.45,'disc')  # ocular window
    W((U0+1.0,V1-2.2),(CU+0.4,V1-2.2),[0.18],0.85,1.35,2.95,'arch')  # round-arched porch window
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2/ridge 10.4 m from photo proportion (2.5 stories); Overture height 3.89 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
