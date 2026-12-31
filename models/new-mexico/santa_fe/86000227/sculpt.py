#!/usr/bin/env python3
"""Roybal, Ignacio, House (86000227), CR 84 W of NM 4 and US 84/285, Jacona.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Ignacio Roybal House, Jacona Plaza SE corner, one-story flat-roofed adobe T-plan Spanish Colonial, mud plaster with straw, large canales below firewall, west portal on log posts/corbels sheltering kitchen/sala/study in tandem, rear portal, deep window/door reveals with pedimented Territorial lintels, numerous openings, low adobe wall, acequia/willows. Photos: thick adobe walls, portal, small pedimented windows, horno-like mass.
MATCH: score 37.4 dist 2.6m 243m2 unnamed; T/stepped outline 20.2x18.4m fits T-plan adobe. Accepted, identity by proximity+form. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -80.9deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='86000227'; NAME='Roybal, Ignacio, House'; GERS='b1245445-1dbd-43f1-b37d-44c0eebc56d6'
ANG=-80.9; EAVE=3.6; TOTAL=4.0
WALL=[0.76, 0.62, 0.47, 1]; ROOF=[0.62, 0.50, 0.38, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-106.04176584,35.89085519)
FOOTPRINTS=[
 {'gersId': 'b1245445-1dbd-43f1-b37d-44c0eebc56d6', 'version': 4, 'outline': [[-106.0418253, 35.8909304], [-106.0418713, 35.8909245], [-106.0418479, 35.8908058], [-106.0417642, 35.8908166], [-106.041752, 35.8907552], [-106.0416814, 35.8907643], [-106.041686, 35.8907876], [-106.0416389, 35.8907937], [-106.0416603, 35.8909018], [-106.0417884, 35.8908852], [-106.0417938, 35.8909128], [-106.0418211, 35.8909092], [-106.0418253, 35.8909304]]},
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

PTS=footprint_from_wkb('0103000000010000000d0000004ee90544ad825ac09081e1010af241400609f604ae825ac0425a63d009f24140007ad0a2ad825ac0270ba9ec05f241403149c043ac825ac0f1dd414706f24140baa29410ac825ac0f85e324404f241407f7676e8aa825ac0e078889004f24140deacc1fbaa825ac057d7fc5305f24140736f3436aa825ac0ce7d288705f24140a982f68faa825ac04979f71109f241408ad640a9ac825ac0c63eb78608f241403c0be7bfac825ac03dcb3d6e09f2414019326832ad825ac04fda0a5009f241404ee90544ad825ac09081e1010af24140',-106.04176584,35.89085519)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-9,4,-8,6,0,3.6)
    flat_cap(s,-9,4,-8,6,3.48,3.74,mat='roof')  # flat roof/parapet cap
    s.walls(4,11,-0.5,10,0,3.4)
    flat_cap(s,4,11,-0.5,10,3.28,3.54,mat='roof')  # flat roof/parapet cap
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.25, 0.5, 0.75): s.win(((-9, -8), (-9, 6)),t,0.95,0.9,2.5,'rect')
    for t in (0.62,): s.win(((-9, -8), (-9, 6)),t,1.1,0.15,2.5,'door')
    for t in (0.3, 0.65): s.win(((4, -8), (-9, -8)),t,0.95,0.9,2.5,'rect')
    for t in (0.3, 0.65): s.win(((4, 10), (11, 10)),t,0.95,0.9,2.4,'rect')
    for t in (0.4, 0.7): s.win(((11, 10), (11, -0.5)),t,0.95,0.9,2.4,'rect')
    for t in (0.35, 0.7): s.win(((-9, 6), (4, 6)),t,0.9,0.9,2.4,'rect')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    for v in range(-7,6,3): s.column(-11.2,v,0,3.0,0.13,mat='trim')  # west portal log posts
    flat_cap(s,-12,-8.8,-8.4,6.4,3.0,3.26,mat='trim')  # portal roof
    for v in range(-6,6,4): s.box(-9.8,-8.9,v-0.12,v+0.12,3.25,3.49,mat='accent')  # canales
    s.chimney(-2,0,3.5,4.6,0.55)
def stage5(s):
# Stage 5: west log portal, pedimented lintels, canales, rear portal, low wall
    for v in range(-7,6,2):
        s.column(-11.6,v,0,3.0,0.21,mat='accent'); s.box(-12.1,-11.1,v-0.16,v+0.16,2.55,3.0,mat='accent')
    flat_cap(s,-11.85,-11.35,-8.4,6.4,2.7,3.02,mat='accent'); flat_cap(s,-12.5,-8.7,-8.6,6.6,3.02,3.34,mat='trim')
    s.band(-9,4,-8,6,3.25,3.72,mat='wall',off=0.16); s.band(4,11,-0.5,10,3.05,3.52,mat='wall',off=0.14)
    for t in (0.18,0.42,0.82):
        s.win(((-9,-8),(-9,6)),t,1.15,0.85,2.65); v=-8+14*t
        s.box(-9.35,-8.95,v-0.8,v+0.8,2.65,2.92,mat='trim'); s.box(-9.3,-9.0,v-0.55,v+0.55,2.92,3.1,mat='trim')
    for v in range(-6,6,3): s.box(-10.1,-8.85,v-0.2,v+0.2,3.3,3.58,mat='accent')  # large canales
    for v in (1,4,7,9.5): s.column(12.2,v,0,2.9,0.17,mat='accent')  # rear portal
    flat_cap(s,10.8,12.8,-0.8,10.4,2.9,3.18,mat='trim')
    s.walls(-14.2,-13.7,-8,6,0,1.1,sides='W'); s.win(((-14.2,-1),(-14.2,2)),0.5,1.5,0.05,1.05,'arch')
def stage6(s):
# Stage 6: T-plan parapets, connected low wall, pedimented openings, canales at scale
    s.band(-9,4,-8,6,3.3,3.78,mat='wall',off=0.19); s.band(4,11,-0.5,10,3.1,3.58,mat='wall',off=0.17)
    for v in (-8,6): s.walls(-14.2,-11.6,v-0.25,v+0.25,0,1.1)  # low-wall returns to portal
    flat_cap(s,-14.45,-13.45,-8.2,6.2,1.1,1.32,mat='wall')
    for t in (0.25,0.75): s.win(((-14.2,-8),(-14.2,6)),t,1.5,0.05,1.05,'arch')
    for t in (0.14,0.34,0.54,0.74,0.9):
        s.win(((-9,-8),(-9,6)),t,1.3,0.75,2.75)
        v=-8+14*t; s.box(-9.42,-8.92,v-0.9,v+0.9,2.75,3.04,mat='trim'); s.box(-9.36,-8.98,v-0.6,v+0.6,3.04,3.24,mat='trim')
    s.win(((-9,-8),(-9,6)),0.44,1.3,0.05,2.7,'door')
    for seg in (((4,-8),(-9,-8)),((-9,6),(4,6)),((11,10),(11,-0.5)),((4,10),(11,10))):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.2,0.8,2.6)
    for v in range(-6,7,3): s.box(-10.3,-8.8,v-0.22,v+0.22,3.28,3.62,mat='accent')  # large canales below firewall
    s.cyl(7,12.2,1.05,0,1.7,mat='wall',seg=10)  # horno mass
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/total 4.0m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
