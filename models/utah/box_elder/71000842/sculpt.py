#!/usr/bin/env python3
"""Corinne Methodist Episcopal Church (Corner of Colorado and S. 600 Sts., Corinne).
Evidence: Corinne Methodist Episcopal Church: one-story rectangle 26x50 ft exclusive of vestibule, salmon-buff brick common bond, gabled wood-shingle roof, later wood-frame vestibule at north front, Gothic-arch paired front doors under glass transom, lancet double-hung windows obscure glass, chimneys in east/west walls, small louvered wooden belfry with bell on front gable. Photo p.1 viewed (looking south).
MATCH: Named candidate 'Methodist Episcopal Church', 9.1 m, score 52.6, 247 m2; nearer unnamed 188 m2 (5.5 m) east rejected - name convergence wins, but footprint is ~2x 26x50 ft church (merged/oversize trace), identity/footprint held; church modelled at documented size within trace.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="71000842"; NAME='Corinne Methodist Episcopal Church'; GERS="df9c8c39-5bf2-4d0b-9472-e548b1d533c3"
ANG=0; EAVE=4.6; TOTAL=10.0
WALL=[0.76, 0.62, 0.46, 1]; ROOF=[0.38, 0.33, 0.28, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.11201960833334, 41.547508908333334)
FOOTPRINTS=[
 {'gersId': 'df9c8c39-5bf2-4d0b-9472-e548b1d533c3', 'version': 3, 'outline': [[-112.1119814, 41.5474307], [-112.111921, 41.5475757], [-112.1119568, 41.5475841], [-112.1119498, 41.5476011], [-112.1120082, 41.5476147], [-112.1120173, 41.5475928], [-112.1120488, 41.5476001], [-112.1121054, 41.5474643], [-112.112083, 41.5474591], [-112.112115, 41.5473824], [-112.1120394, 41.5473647], [-112.1120092, 41.5474372], [-112.1119814, 41.5474307]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000a9b008b42a075cc0c7a98c3512c6444014afb2b629075cc0cbcae5f516c6444026a4da4c2a075cc0a1a75c3c17c64440cd727e2f2a075cc077e0f7ca17c6444091f870242b075cc088a70d3d18c6444085059c4a2b075cc035c3578517c6444096e3bace2b075cc0a66494c217c644401fad20bc2c075cc0201d684f13c6444001dc2c5e2c075cc0e432c92313c64440079964e42c075cc0f73361a010c6444043b74da72b075cc010bee60b10c6444079b6a2282b075cc0914e136c12c64440a9b008b42a075cc0c7a98c3512c64440",-112.11201960833334,41.547508908333334)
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
    s.box(CU-4.0,CU+4.0,V0+4.0,V1-2.6,0,0.6,mat='trim')
    s.walls(CU-4.0,CU+4.0,V0+4.0,V1-2.6,0.6,4.6)  # 26x50 ft nave, long axis N-S
    roof_gable_p(CU-4.0,CU+4.0,V0+4.0,V1-2.6,4.6,7.4,axis='v',over=0.45)
    s.walls(CU-1.7,CU+1.7,V1-2.8,V1-0.6,0.6,3.4)  # frame vestibule north
    roof_gable_p(CU-1.7,CU+1.7,V1-2.8,V1-0.6,3.4,4.7,axis='v',over=0.35)
    s.box(CU-0.75,CU+0.75,V1-3.4,V1-1.9,6.2,8.1,mat='trim')  # louvered belfry
    s.pyramid(CU,V1-2.65,1.05,1.05,8.1,9.2)
    W((CU-1.7,V1-0.6),(CU+1.7,V1-0.6),[0.5],1.6,0.6,3.1,'door')
    for t in (0.18,0.42,0.66,0.88): W((CU-4.0,V0+4.0),(CU-4.0,V1-2.6),[t],0.95,1.5,3.9,'gothic'); W((CU+4.0,V0+4.0),(CU+4.0,V1-2.6),[t],0.95,1.5,3.9,'gothic')
    W((CU-4.0,V0+4.0),(CU+4.0,V0+4.0),[0.5],1.1,1.6,4.0,'gothic')
    W((CU-0.75,V1-1.9),(CU+0.75,V1-1.9),[0.5],0.9,6.6,7.8)  # belfry louver
    s.steps(((CU-1.7,V1-0.4),(CU+1.7,V1-0.4)),0.5,w=1.8,top=0.6,n=3)
    s.chimney(CU-4.0,CV-2.0,4.2,6.4,0.7,mat='wall'); s.chimney(CU+4.0,CV+2.0,4.2,6.4,0.7,mat='wall')
    s.band(CU-4.0,CU+4.0,V0+4.0,V1-2.6,4.35,4.6,mat='trim',off=0.08)
    # Stage 5 fix: larger louvered belfry, vestibule, Gothic doors/lancets.
    s.box(CU-1.0,CU+1.0,V1-3.65,V1-1.65,6.0,8.6,mat='trim')  # larger louvered belfry on front gable
    s.pyramid(CU,V1-2.65,1.3,1.3,8.6,10.0)
    W((CU-1.0,V1-1.65),(CU+1.0,V1-1.65),[0.5],1.1,6.5,8.2); W((CU-1.0,V1-3.65),(CU+1.0,V1-3.65),[0.5],1.1,6.5,8.2)
    W((CU-1.0,V1-3.65),(CU-1.0,V1-1.65),[0.5],1.1,6.5,8.2); W((CU+1.0,V1-3.65),(CU+1.0,V1-1.65),[0.5],1.1,6.5,8.2)  # louvers, four faces
    for u in (CU-1.7,CU+1.7): s.box(u-0.16,u+0.16,V1-2.85,V1-0.5,0.6,3.45,mat='trim')  # wood vestibule corner boards
    W((CU-1.7,V1-0.6),(CU+1.7,V1-0.6),[0.32,0.68],0.95,0.6,3.15,'gothic')  # paired Gothic doors
    s.box(CU-1.15,CU+1.15,V1-0.78,V1-0.42,3.18,3.5,mat='trim')  # glass transom band
    for t in (0.18,0.42,0.66,0.88): W((CU-4.0,V0+4.0),(CU-4.0,V1-2.6),[t],1.05,1.45,4.0,'gothic'); W((CU+4.0,V0+4.0),(CU+4.0,V1-2.6),[t],1.05,1.45,4.0,'gothic')  # lancets
    s.chimney(CU-4.0,CV-2.0,4.2,6.7,0.82,mat='wall'); s.chimney(CU+4.0,CV+2.0,4.2,6.7,0.82,mat='wall')  # wall chimneys
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/ridge 7.4, belfry 7.8+ m from photo vs 26 ft width; Overture height 4.28 m near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
