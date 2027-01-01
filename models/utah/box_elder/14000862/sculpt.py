#!/usr/bin/env python3
"""Anderson, George and Mabel, House (63 N. 200 East, Brigham City).
Evidence: 1913 one-and-one-half-story red pressed-brick Arts & Crafts/Prairie bungalow, footprint approx 30x47 ft narrow end (west facade) to street, raised concrete foundation, facade gables with pebble-dash stucco trim and four narrow divided-light attic windows, French front door with sidelights, tripartite main window, south projecting square bay with tripartite window, brick chimneys south front + centre ridge rear, rear screened porch/balcony. Photos PDF not digitized; Section 7 text + embedded figure caption used, no Mapillary.
MATCH: Top candidate 2.7 m, score 37.3, 206 m2 (includes porch/bay/carport-shed trace), margin 12.9; 30x47 ft house = 131 m2 within trace, modelled as house only, shed/carport not modelled. Accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="14000862"; NAME='Anderson, George and Mabel, House'; GERS="6410f14a-a3cb-4013-b942-25a2544832ad"
ANG=0; EAVE=4.2; TOTAL=6.8
WALL=[0.58, 0.3, 0.24, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.01296914166666, 41.51190913333333)
FOOTPRINTS=[
 {'gersId': '6410f14a-a3cb-4013-b942-25a2544832ad', 'version': 2, 'outline': [[-112.0128749, 41.5119581], [-112.0130662, 41.5119604], [-112.0130666, 41.5119432], [-112.0130815, 41.5119434], [-112.0130829, 41.511877], [-112.0130659, 41.5118768], [-112.0130663, 41.5118599], [-112.0128758, 41.5118576], [-112.0128756, 41.5118665], [-112.0128504, 41.5118662], [-112.0128486, 41.5119501], [-112.012875, 41.5119504], [-112.0128749, 41.5119581]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000001d9c3ef1d2005cc00e36d0d787c14440b66b9d13d6005cc06d6c1beb87c14440e0ea4a15d6005cc06db4d25a87c14440b0abc953d6005cc09733805c87c14440c2e8a859d6005cc08c497f2f85c14440574c5b12d6005cc063cad12d85c1444081cb0814d6005cc021510da084c144403bfa04f5d2005cc0c21ac28c84c14440a63a2ef4d2005cc080b56ad784c1444065ef7b8ad2005cc0c276e6d484c144402933ef82d2005cc08b57b49487c14440e7fba9f1d2005cc04a96389787c144401d9c3ef1d2005cc00e36d0d787c14440",-112.01296914166666,41.51190913333333)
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
    s.box(U0+1.0,U1-2.2,V0+0.7,V1-0.7,0,0.75,mat='trim')
    s.walls(U0+1.0,U1-2.2,V0+0.7,V1-0.7,0.75,4.2)
    s.walls(CU-0.6,CU+2.8,V0+0.1,V0+1.6,0.75,3.7)  # south square bay
    roof_gable_p(U0+1.0,U1-2.2,V0+0.7,V1-0.7,4.2,6.8,axis='u',over=0.65)
    roof_hip_p(CU-0.6,CU+2.8,V0+0.1,V0+1.6,3.7,4.6,1.1,over=0.35)
    s.roof_shed_u(U0+0.3,U0+2.6,V0+0.9,V1-0.9,3.6,4.1,over=0.4)  # west porch roof
    s.walls(U1-2.4,U1-0.8,V0+1.2,CV+0.6,0.75,3.2)  # rear screened porch
    s.roof_shed_u(U1-2.4,U1-0.7,V0+1.2,CV+0.6,3.6,3.2,over=0.3)
    W((U0+1.0,V0+0.7),(U0+1.0,V1-0.7),[0.68],1.35,0.75,3.15,'door')  # French door north half
    W((U0+1.0,V0+0.7),(U0+1.0,V1-0.7),[0.28],1.9,1.25,3.35)  # tripartite main window south
    for t in (0.32,0.44,0.56,0.68): W((U0+1.0,V0+0.7),(U0+1.0,V1-0.7),[t],0.55,4.55,5.65)  # four attic windows
    W((CU-0.6,V0+0.1),(CU+2.8,V0+0.1),[0.5],2.0,1.25,3.35)  # bay tripartite
    for t in (0.18,0.45,0.75,0.92): W((U0+1.0,V1-0.7),(U1-2.2,V1-0.7),[t],0.9,1.3,3.3)
    for t in (0.14,0.82): W((U0+1.0,V0+0.7),(U1-2.2,V0+0.7),[t],0.85,1.3,3.3)
    W((U1-2.2,CV+0.6),(U1-2.2,V1-0.7),[0.5],1.05,0.75,3.05,'door')
    for v in (V0+1.3,V1-1.3): s.column(U0+0.65,v,0.75,3.65,0.15)
    s.steps(((U0+0.2,V0+0.9),(U0+0.2,V1-0.9)),0.68,w=1.7,top=0.75,n=4)
    s.chimney(U0+3.4,V0+0.85,3.8,6.4,0.8,mat='wall'); s.chimney(U1-4.2,CV,5.6,7.3,0.75,mat='wall')
    s.band(U0+1.0,U1-2.2,V0+0.7,V1-0.7,3.95,4.2,mat='trim',off=0.08)
    s.rail(((U0+0.65,V0+1.1),(U0+0.65,V1-1.1)),0.75,1.65,n=9)
    # Stage 5 fix: facade gables, attic windows, French door, tripartite.
    roof_gable_p(U0+0.7,U0+4.2,V0+1.4,V1-1.4,4.2,6.1,axis='u',over=0.45,gable='trim')  # facade gable, pebble-dash trim
    s.band(U0+1.0,U0+3.4,V0+0.7,V1-0.7,3.9,4.25,mat='trim',off=0.12)
    for t in (0.32,0.44,0.56,0.68): W((U0+1.0,V0+0.7),(U0+1.0,V1-0.7),[t],0.6,4.5,5.7)  # four narrow attic windows
    W((U0+1.0,V0+0.7),(U0+1.0,V1-0.7),[0.68],1.45,0.75,3.2,'door')  # French door
    W((U0+1.0,V0+0.7),(U0+1.0,V1-0.7),[0.56,0.80],0.42,0.9,3.2)  # sidelights
    W((U0+1.0,V0+0.7),(U0+1.0,V1-0.7),[0.28],2.1,1.2,3.4)  # tripartite main window
    W((CU-0.6,V0+0.1),(CU+2.8,V0+0.1),[0.5],2.2,1.2,3.4)  # south-bay tripartite
    s.chimney(U0+3.4,V0+0.85,3.8,6.55,0.92,mat='wall'); s.chimney(U1-4.2,CV,5.6,7.45,0.88,mat='wall')  # both brick chimneys
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2/ridge 6.8 m from 1.5-story bungalow proportion in Section 7; Overture height 4.72 m near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
