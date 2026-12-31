#!/usr/bin/env python3
"""Allison Dormitory (84000431), 433 Paseo de Peralta, Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1929 Allison-James Dormitory/Dining Hall, two-story clay-tile Mission style, I-shaped plan long dimension N-S, gray-brown stucco, hipped Spanish-tile roof 5:10 pitch with 2ft overhang on exposed rafters, 4 west + 2 east hipped dormers, 3 stuccoed chimneys with cast-stone caps, 6/6 double-hung windows many double-ganged, principal west entrance double doors + fanlight, cast-stone lancet-arch surround/engaged columns, shaped gable above entrance with round attic window, concrete foundation. Photos: I-plan wings, dormers, arched entry.
MATCH: exact-name score 62.4 dist 2.6m 857m2; outline 22.2x44.1m I-shape modelled as central spine + end wings. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -16.2deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84000431'; NAME='Allison Dormitory'; GERS='7aa40c50-e9d7-4c30-afea-6fef2c03cf07'
ANG=-16.2; EAVE=7.0; TOTAL=10.2
WALL=[0.68, 0.59, 0.48, 1]; ROOF=[0.62, 0.34, 0.22, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-105.93679297,35.69291309)
FOOTPRINTS=[
 {'gersId': '7aa40c50-e9d7-4c30-afea-6fef2c03cf07', 'version': 2, 'outline': [[-105.9366124, 35.693092], [-105.9368452, 35.6931474], [-105.9368833, 35.6930437], [-105.9368531, 35.6930366], [-105.9369174, 35.6928594], [-105.9369447, 35.6928657], [-105.9369827, 35.6927691], [-105.9369229, 35.6927537], [-105.9367713, 35.6927146], [-105.9367527, 35.6927098], [-105.9367137, 35.6928095], [-105.9367478, 35.6928174], [-105.9366816, 35.6929963], [-105.9366533, 35.6929891], [-105.9366124, 35.693092]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, P, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PANEL=[True,2.6]; install_panelization(Builder,PANEL)
def flat_cap(s,u0,u1,v0,v1,h0,h1,mat='roof'):
    # flat/parapet/portal slab tiled ~3m so painter-sorted renders read flat, not pyramidal
    nu=max(1,round(abs(u1-u0)/3.0)); nv=max(1,round(abs(v1-v0)/3.0))
    for i in range(nu):
        for j in range(nv):
            s.box(u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu,v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv,h0,h1,mat=mat)
def hip_cap(s,u0,u1,v0,v1,eave,ridge,inset,over=0.3,mat='roof'):
    # roof_hip geometry with eave/ridge edges subdivided ~2.6m (regular roof planes)
    u0-=over; u1+=over; v0-=over; v1+=over
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2; a,b=u0+inset,u1-inset; n=max(1,round((u1-u0)/2.6)); m=max(1,round((v1-v0)/2.6))
        for i in range(n):
            ea,eb=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n; ra,rb=a+(b-a)*i/n,a+(b-a)*(i+1)/n
            s.B.roof_quad(mat,(s.T(ea,v0),eave),(s.T(eb,v0),eave),(s.T(rb,vm),ridge),(s.T(ra,vm),ridge))
            s.B.roof_quad(mat,(s.T(eb,v1),eave),(s.T(ea,v1),eave),(s.T(ra,vm),ridge),(s.T(rb,vm),ridge))
        for j in range(m):
            va,vb=v0+(v1-v0)*j/m,v0+(v1-v0)*(j+1)/m
            s.B.g.triangle(mat,P(s.T(u1,va),eave),P(s.T(u1,vb),eave),P(s.T(b,vm),ridge))
            s.B.g.triangle(mat,P(s.T(u0,vb),eave),P(s.T(u0,va),eave),P(s.T(a,vm),ridge))
    else:
        um=(u0+u1)/2; a,b=v0+inset,v1-inset; n=max(1,round((v1-v0)/2.6)); m=max(1,round((u1-u0)/2.6))
        for i in range(n):
            ea,eb=v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n; ra,rb=a+(b-a)*i/n,a+(b-a)*(i+1)/n
            s.B.roof_quad(mat,(s.T(u1,ea),eave),(s.T(u1,eb),eave),(s.T(um,rb),ridge),(s.T(um,ra),ridge))
            s.B.roof_quad(mat,(s.T(u0,eb),eave),(s.T(u0,ea),eave),(s.T(um,ra),ridge),(s.T(um,rb),ridge))
        for j in range(m):
            ua,ub=u0+(u1-u0)*j/m,u0+(u1-u0)*(j+1)/m
            s.B.g.triangle(mat,P(s.T(ub,v1),eave),P(s.T(ua,v1),eave),P(s.T(um,b),ridge))
            s.B.g.triangle(mat,P(s.T(ua,v0),eave),P(s.T(ub,v0),eave),P(s.T(um,a),ridge))
def gable_v_cap(s,u0,u1,v0,v1,eave,ridge,axis='v',over=0.3,mat='roof',gable='wall'):
    # axis-v gable with slope planes subdivided along v; gable ends fanned in panels
    u0-=over; u1+=over; v0-=over; v1+=over; um=(u0+u1)/2; n=max(1,round((v1-v0)/2.6)); m=max(1,round((u1-u0)/2.6))
    for i in range(n):
        va,vb=v0+(v1-v0)*i/n,v0+(v1-v0)*(i+1)/n
        s.B.roof_quad(mat,(s.T(u1,va),eave),(s.T(u1,vb),eave),(s.T(um,vb),ridge),(s.T(um,va),ridge))
        s.B.roof_quad(mat,(s.T(u0,vb),eave),(s.T(u0,va),eave),(s.T(um,va),ridge),(s.T(um,vb),ridge))
    for v in (v0+over,v1-over):
        for j in range(m):
            ua,ub=(u0+over)+(u1-u0-2*over)*j/m,(u0+over)+(u1-u0-2*over)*(j+1)/m
            s.B.g.triangle(gable,P(s.T(ua,v),eave),P(s.T(ub,v),eave),P(s.T(um,v),ridge))

PTS=footprint_from_wkb('0103000000010000000f000000ccc12275f17b5ac0438f183db7d8414088da9145f57b5ac05a27d30db9d84140ca6a5fe5f57b5ac07319eda7b5d84140ff69b466f57b5ac02cf75d6cb5d841406a036674f67b5ac0f4dce79dafd84140462ae7e6f67b5ac09402c1d2afd84140bd5a4986f77b5ac0f5166aa8acd84140e797778bf67b5ac06cd73a27acd8414036559c0ff47b5ac01a3b3cdfaad8414024bc98c1f37b5ac0324ff8b6aad84140c5cd041ef37b5ac0d76d50fbadd8414066660badf37b5ac0c58c953daed84140f5b06197f27b5ac0df5f4e1ab4d8414031ccae20f27b5ac0037ee8ddb3d84140ccc12275f17b5ac0438f183db7d84140',-105.93679297,35.69291309)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-9,7,-12,12,0,7.0)
    hip_cap(s,-9,7,-12,12,7.0,10.2,5.0,over=0.35)
    s.walls(-12,10,12,23.6,0,7.0)
    hip_cap(s,-12,10,12,23.6,7.0,10.0,3.63,over=0.35)
    s.walls(-12,10,-20.6,-12,0,7.0)
    hip_cap(s,-12,10,-20.6,-12,7.0,10.0,2.69,over=0.35)
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.15, 0.35, 0.65, 0.85): s.win(((-9, -12), (-9, 12)),t,1.5,1.1,3.2,'rect')
    for t in (0.15, 0.35, 0.65, 0.85): s.win(((-9, -12), (-9, 12)),t,1.5,4.1,6.2,'rect')
    for t in (0.2, 0.45, 0.7, 0.9): s.win(((7, 12), (7, -12)),t,1.4,1.1,3.2,'rect')
    for t in (0.2, 0.45, 0.7): s.win(((7, 12), (7, -12)),t,1.4,4.1,6.2,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((-12, 23.6), (10, 23.6)),t,1.3,1.1,3.1,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((-12, 23.6), (10, 23.6)),t,1.3,4.1,6.1,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((10, -20.6), (-12, -20.6)),t,1.3,1.1,3.1,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((10, -20.6), (-12, -20.6)),t,1.3,4.1,6.1,'rect')
    for t in (0.5,): s.win(((-9, -12), (-9, 12)),t,1.8,0.2,3.3,'arch')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    s.dormer(-9,-6,'W',7.6,w=1.2,h=1.6,depth=1.5); s.dormer(-9,6,'W',7.6,w=1.2,h=1.6,depth=1.5)
    s.dormer(7,-5,'E',7.6,w=1.2,h=1.6,depth=1.5); s.dormer(7,5,'E',7.6,w=1.2,h=1.6,depth=1.5)
    s.win(((-9.2,-1.6),(-9.2,1.6)),0.5,1.0,7.8,8.8,'disc')  # round attic window in shaped gable
    pass  # stage5 shaped gable below
    for u,v in ((4,18),(5,0),(4,-16)): s.chimney(u,v,9.2,11.0,0.75)
    s.steps(((-9,-1.5),(-9,1.5)),0.5,w=2.6,top=0.6,n=3)
def stage5(s):
# Stage 5: principal west entrance - shaped gable, lancet surround, engaged columns
    flat_cap(s,-10.3,-8.9,-2.6,2.6,0,7.2,mat='wall')
    s.box(-10.3,-8.9,-2.2,2.2,7.2,8.6,mat='wall'); s.box(-10.3,-8.9,-1.4,1.4,8.6,9.5,mat='wall'); s.box(-10.3,-8.9,-0.6,0.6,9.5,10.1,mat='wall')
    s.win(((-10.32,-2.6),(-10.32,2.6)),0.5,2.5,0.15,5.2,'arch')  # lancet-arch cast-stone surround
    s.win(((-10.36,-1.2),(-10.36,1.2)),0.5,1.7,0.15,3.6,'door')
    s.win(((-10.36,-1.0),(-10.36,1.0)),0.5,1.3,3.7,4.9,'arch')  # fanlight
    s.win(((-10.36,-1.0),(-10.36,1.0)),0.5,1.05,7.7,8.9,'disc')
    for v in (-2.15,2.15): s.column(-10.45,v,0,5.4,0.24,mat='trim')
    s.brackets(((-9.3,-12),(-9.3,12)),6.75,n=16); s.brackets(((7.3,12),(7.3,-12)),6.75,n=16)  # exposed rafters
    s.steps(((-10.3,-1.8),(-10.3,1.8)),0.5,w=3.2,top=0.65,n=3)
def stage6(s):
# Stage 6: principal entrance at scale + regular double-ganged 6/6 fenestration, no blank ends
    flat_cap(s,-10.6,-8.9,-3.3,3.3,0,7.2,mat='wall')  # widened entrance bay
    flat_cap(s,-10.6,-8.9,-2.7,2.7,7.2,8.7,mat='wall'); flat_cap(s,-10.6,-8.9,-1.7,1.7,8.7,9.7,mat='wall')
    flat_cap(s,-10.6,-8.9,-0.75,0.75,9.7,10.35,mat='wall')  # shaped gable tiers
    s.win(((-10.62,-3.3),(-10.62,3.3)),0.5,3.3,0.1,6.1,'arch')  # lancet surround at scale
    s.win(((-10.66,-1.6),(-10.66,1.6)),0.5,2.2,0.05,3.9,'door')
    s.win(((-10.66,-1.3),(-10.66,1.3)),0.5,1.7,4.05,5.5,'arch')  # fanlight
    s.win(((-10.66,-1.2),(-10.66,1.2)),0.5,1.25,7.9,9.15,'disc')
    for v in (-2.75,2.75): s.column(-10.8,v,0,6.2,0.3,mat='trim')  # engaged columns
    s.steps(((-10.6,-2.4),(-10.6,2.4)),0.5,w=4.2,top=0.7,n=3)
    for seg in (((-9,-12),(-9,12)),((7,12),(7,-12))):
        for t in (0.1,0.24,0.38,0.62,0.76,0.9):
            s.win(seg,t,1.65,1.0,3.35); s.win(seg,t,1.65,4.05,6.4)  # double-ganged 6/6
    for seg in (((-12,23.6),(10,23.6)),((10,-20.6),(-12,-20.6)),((-12,12),(-12,23.6)),((10,23.6),(10,12)),((-12,-20.6),(-12,-12)),((10,-12),(10,-20.6))):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.5,1.0,3.3); s.win(seg,t,1.5,4.05,6.35)
    s.dormer(-9,0,'W',7.7,w=1.25,h=1.6,depth=1.5); s.dormer(7,0,'E',7.7,w=1.25,h=1.6,depth=1.5)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/total 10.2m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
