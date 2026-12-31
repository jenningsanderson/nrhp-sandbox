#!/usr/bin/env python3
"""Tully, Pinckney R., House (74001209), 136 Grant Ave., Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1851 one-story adobe Tully House, originally nine rooms (four north, two south, three-room NW extension), 1884 bay-window room at SE making main house rectangular, east front portal and covered south entry added then, vigas, differing floor levels, 2ft adobe walls, large wood-panel window frames, fireplaces. Photos: long low stucco house behind trees, columned east portal, bay at SE, picket fence in early view.
MATCH: REASSIGNED: top candidate (score 90 point-in) is the 3151m2 Santa Fe County Administration Complex, rejected as wrong building; candidate 3 named 'Pinckney R. Tully House' (371m2, 101m from erroneous NRHP point, across Grant Ave from Bergere House) chosen by exact name + house scale. Outline includes a spike toward Grant Ave; modelled main rectangle + NW extension only. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 16.2deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='74001209'; NAME='Tully, Pinckney R., House'; GERS='daa5d705-bd57-4645-a113-7bcf78a5d015'
ANG=16.2; EAVE=3.6; TOTAL=4.0
WALL=[0.88, 0.80, 0.68, 1]; ROOF=[0.70, 0.60, 0.47, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-105.94099453,35.68950371)
FOOTPRINTS=[
 {'gersId': 'daa5d705-bd57-4645-a113-7bcf78a5d015', 'version': 3, 'outline': [[-105.9409963, 35.6895586], [-105.9411742, 35.6895596], [-105.9411754, 35.6895169], [-105.9410241, 35.6895168], [-105.9410157, 35.6894856], [-105.9410436, 35.6894799], [-105.9410267, 35.6894219], [-105.9410001, 35.6894272], [-105.9409993, 35.6894245], [-105.9407241, 35.68949], [-105.9407581, 35.6895832], [-105.940995, 35.6895254], [-105.9409963, 35.6895586]]},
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

PTS=footprint_from_wkb('0103000000010000000d0000000c8a8b48397c5ac078d6c97443d84140b235b6323c7c5ac049522d7d43d841402fb3be373c7c5ac008c5fb1642d84140dd8f25bd397c5ac07305251642d841407121ea99397c5ac00e886b1041d841400c87ef0e3a7c5ac0ebdf9ae040d841406b4a0dc8397c5ac0b6d210fa3ed8414018c27b58397c5ac0867c86263fd84140c5c32055397c5ac0d447e00f3fd84140c703dbd2347c5ac0a375543541d841409d3c7661357c5ac07eef254344d84140c5ac1743397c5ac07361495e42d841400c8a8b48397c5ac078d6c97443d84140',-105.94099453,35.68950371)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-14,2,-8,3,0,3.6)
    flat_cap(s,-14,2,-8,3,3.48,3.74,mat='roof')  # flat roof/parapet cap
    s.walls(-15,-4,3,10,0,3.3)
    flat_cap(s,-15,-4,3,10,3.18,3.44,mat='roof')  # flat roof/parapet cap
    s.walls(2,6,-8,-3,0,3.4)
    flat_cap(s,2,6,-8,-3,3.28,3.54,mat='roof')  # flat roof/parapet cap
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.3, 0.55, 0.8): s.win(((2, 3), (2, -8)),t,1.1,0.9,2.7,'rect')
    for t in (0.2, 0.45, 0.7): s.win(((2, -8), (-14, -8)),t,1.0,0.9,2.6,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((-14, 3), (2, 3)),t,1.0,0.9,2.6,'rect')
    for t in (0.3, 0.6): s.win(((-15, 10), (-4, 10)),t,0.95,0.9,2.5,'rect')
    for t in (0.5,): s.win(((-15, 3), (-15, 10)),t,1.0,0.2,2.4,'door')
    for t in (0.5,): s.win(((6, -8), (2, -8)),t,1.4,0.8,2.7,'rect')
    for t in (0.5,): s.win(((6, -3), (6, -8)),t,1.2,0.8,2.7,'rect')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    for v in range(-7,3,2): s.column(3.2,v,0,3.0,0.11,mat='trim')  # east portal posts
    flat_cap(s,1.8,3.9,-8.4,3.4,3.0,3.25,mat='trim')  # portal roof
    s.chimney(-10,-2,3.4,4.6,0.6); s.chimney(-3,6,3.2,4.3,0.6)
def stage5(s):
# Stage 5: long east portal at full depth + SE bay window room
    for v in range(-7,3,2):
        s.column(4.4,v,0,3.0,0.19,mat='accent'); s.box(3.9,4.9,v-0.14,v+0.14,2.65,3.0,mat='accent')
    flat_cap(s,4.15,4.65,-8.2,3.2,2.85,3.15,mat='accent'); flat_cap(s,1.8,5.0,-8.4,3.4,3.15,3.42,mat='trim')
    s.prism([(6,-7.2),(7.4,-6.2),(7.4,-3.8),(6,-2.8)],0,3.3,mat='wall',cap='roof')
    s.win(((7.4,-6.2),(7.4,-3.8)),0.5,1.5,0.8,2.8); s.win(((6,-7.2),(7.4,-6.2)),0.5,1.0,0.8,2.8); s.win(((7.4,-3.8),(6,-2.8)),0.5,1.0,0.8,2.8)
    s.band(-14,2,-8,3,3.25,3.62,mat='wall',off=0.14); s.band(-15,-4,3,10,2.95,3.32,mat='wall',off=0.14)
    for v in range(-6,3,3): s.box(1.7,2.7,v-0.15,v+0.15,3.15,3.45,mat='accent')
    for t in (0.18,0.42,0.66,0.88): s.win(((2,3),(2,-8)),t,1.35,0.8,2.85)
def stage6(s):
# Stage 6: full-length east portal + south entry portal, nine-room bay rhythm, flat parapets
    for v in range(-8,4,2): s.column(4.7,v,0,3.0,0.2,mat='accent')
    s.box(4.45,4.95,-8.4,3.4,2.82,3.14,mat='accent'); flat_cap(s,1.8,5.2,-8.5,3.5,3.14,3.42,mat='trim')
    for u in range(-13,3,3): s.column(u,-10.3,0,2.9,0.18,mat='accent')  # covered south entry
    flat_cap(s,-14.4,2.4,-10.9,-7.8,2.9,3.18,mat='trim'); s.box(-14.4,2.4,-10.75,-10.25,2.6,2.9,mat='accent')
    for v in (-5.5,-2.5,0.5): s.box(1.85,2.15,v-0.18,v+0.18,0,3.55,mat='trim')  # room divisions, east wall
    for t in (0.14,0.36,0.58,0.8):
        s.win(((2,3),(2,-8)),t,1.45,0.75,2.9); s.win(((2,-8),(-14,-8)),t,1.35,0.8,2.8)
        s.win(((-14,3),(2,3)),t,1.3,0.8,2.8)
    s.win(((2,3),(2,-8)),0.47,1.3,0.05,2.75,'door'); s.win(((2,-8),(-14,-8)),0.5,1.3,0.05,2.7,'door')
    s.band(2,6,-8,-3,3.05,3.58,mat='wall',off=0.15)
    for v in range(-7,3,2): s.box(1.6,2.8,v-0.16,v+0.16,3.2,3.52,mat='accent')  # vigas
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/total 4.0m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
