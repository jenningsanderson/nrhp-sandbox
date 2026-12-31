#!/usr/bin/env python3
"""Forsgren, Peter and Anna Christena, House (59 S 100 E, Brigham City).
Evidence: c.1857 one-and-one-half-story stucco vernacular Gothic Revival central-passage dwelling; bilaterally symmetrical west primary facade with steeply pitched central cross gable, decorative bargeboard on cross gable and gable ends, upper door in cross gable above main doorway with pedimented pilaster surround, pediment-trimmed 2/2 sash windows; rear ell + later frame additions east. Photos p.1 viewed.
MATCH: Top candidate 4.4 m, score 35.6, 165 m2; second (66 m2, 5.7 m) rejected by size as outbuilding/addition fragment, house footprint converges with main block+rear ell. Accepted, margin small but size-decisive.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="02001737"; NAME='Forsgren, Peter and Anna Christena, House'; GERS="92e492ca-2944-45ee-81ba-62309d34e659"
ANG=0; EAVE=4.3; TOTAL=7.6
WALL=[0.82, 0.76, 0.64, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-112.01388554444445, 41.50909479444445)
FOOTPRINTS=[
 {'gersId': '92e492ca-2944-45ee-81ba-62309d34e659', 'version': 2, 'outline': [[-112.013907, 41.5091206], [-112.0139629, 41.50912], [-112.013962, 41.5090743], [-112.0139739, 41.5090741], [-112.0139733, 41.5090473], [-112.0139623, 41.5090474], [-112.0139615, 41.5090056], [-112.0138496, 41.5090068], [-112.0138504, 41.5090464], [-112.0138334, 41.5090466], [-112.0138345, 41.5091045], [-112.0138283, 41.5091046], [-112.0138289, 41.5091333], [-112.0138227, 41.5091333], [-112.0138231, 41.5091577], [-112.013829, 41.5091576], [-112.0138291, 41.5091635], [-112.0139079, 41.5091627], [-112.013907, 41.5091206]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000df8b2fdae3005cc0265c23dd2ac14440deb6a5c4e4005cc0a9de1ad82ac14440c158dfc0e4005cc0f7ddbe5829c14440d8dfc8f2e4005cc0cd5e115729c144401aa144f0e4005cc0fdce407628c14440207821c2e4005cc0928e177728c14440cc79c6bee4005cc08dbd721827c1444003c46ee9e2005cc087b8832227c1444056c2c9ece2005cc0c212b46e28c14440eb257ca5e2005cc0eb91617028c144409e4319aae2005cc08bdf14562ac1444098101890e2005cc0209feb562ac14440564f9c92e2005cc0fc66ac472bc14440511c9b78e2005cc0fc66ac472bc144407a9b487ae2005cc0d8005b142cc1444021af0793e2005cc0434184132cc14440eb0e7393e2005cc0906802452cc14440fde9f5dde3005cc0e96b4c3e2cc14440df8b2fdae3005cc0265c23dd2ac14440",-112.01388554444445,41.50909479444445)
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
    s.box(U0,U1,V0,V1,0,0.5,mat='trim')
    s.walls(U0+0.8,CU+1.4,V0+2.6,V1-2.6,0.5,4.3)  # main block
    s.walls(CU+1.0,U1-0.6,V0+3.4,V1-3.4,0.5,3.8)  # rear ell east
    roof_gable_p(U0+0.8,CU+1.4,V0+2.6,V1-2.6,4.3,7.6,axis='v',over=0.5)
    roof_gable_p(U0+0.6,U0+3.6,CV-2.2,CV+2.2,4.3,7.3,axis='u',over=0.45)  # central cross gable west
    roof_gable_p(CU+1.0,U1-0.6,V0+3.4,V1-3.4,3.8,6.2,axis='u',over=0.45)
    W((U0+0.8,CV-2.6),(U0+0.8,CV+2.6),[0.5],1.1,0.5,2.9,'door'); W((U0+0.8,CV-2.6),(U0+0.8,CV+2.6),[0.5],0.95,3.6,5.6,'door')  # upper cross-gable door
    W((U0+0.8,V0+2.6),(U0+0.8,CV-2.2),[0.5],0.95,1.15,3.2); W((U0+0.8,CV+2.2),(U0+0.8,V1-2.6),[0.5],0.95,1.15,3.2)
    for t in (0.3,0.7): W((U0+0.8,V0+2.6),(CU+1.4,V0+2.6),[t],0.9,1.15,3.2); W((U0+0.8,V1-2.6),(CU+1.4,V1-2.6),[t],0.9,1.15,3.2); W((CU+1.0,V0+3.4),(U1-0.6,V0+3.4),[t],0.85,1.1,3.0)
    W((U1-0.6,V0+3.4),(U1-0.6,V1-3.4),[0.5],1.0,0.5,2.8,'door')
    s.steps(((U0+0.5,CV-2.2),(U0+0.5,CV+2.2)),0.5,w=1.6,top=0.5,n=3)
    s.brackets(((U0+0.55,CV-2.3),(U0+0.55,CV+2.3)),5.9,n=7)  # bargeboard suggestion
    s.box(U0+0.45,U0+0.8,CV-0.95,CV+0.95,2.95,3.3,mat='trim')  # pediment door surround
    s.chimney(CU,CV,6.4,8.0,0.7,mat='wall')
    # Stage 5 fix: narrow steep cross gable, upper door surround, bargeboard.
    roof_gable_p(U0+0.45,U0+3.4,CV-1.75,CV+1.75,4.3,7.9,axis='u',over=0.4)  # narrowed/steepened cross gable
    W((U0+0.8,CV-1.75),(U0+0.8,CV+1.75),[0.5],1.0,3.55,5.65,'door')  # upper cross-gable door
    for v in (CV-0.85,CV+0.85): s.box(U0+0.5,U0+0.85,v-0.18,v+0.18,3.45,5.85,mat='trim')  # pilasters
    s.pyramid(U0+0.65,CV,0.45,1.25,5.85,6.55,mat='trim')  # pedimented surround
    s.brackets(((U0+0.5,CV-1.8),(U0+0.5,CV+1.8)),6.9,n=8)  # decorative bargeboard
    for v in ((V0+2.6+CV-2.2)/2,(CV+2.2+V1-2.6)/2):
        s.box(U0+0.5,U0+0.85,v-0.75,v+0.75,3.22,3.52,mat='trim')  # pediment window heads
    W((U0+0.8,V0+2.6),(U0+0.8,CV-2.2),[0.5],1.0,1.1,3.25); W((U0+0.8,CV+2.2),(U0+0.8,V1-2.6),[0.5],1.0,1.1,3.25)  # symmetrical 2/2 sash
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.3/ridge 7.6 m from photo proportion (steep Gothic gables, 1.5 stories); Overture height 3.82 m ML below ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
