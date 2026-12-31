#!/usr/bin/env python3
"""Second Ward School (78001828), 312 Sandoval St., Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1886 Second Ward School, one-story 55x40ft brick, two classrooms; facade sandstone quoins/lintels/head moldings, four front 2/2 double-hung windows flanking central double door with transom, low front platform with railing, hipped standing-seam galvanized roof formerly with flagpole/cupola bell c.1907, corbeled brick chimneys (3 remain of 6), 1910 light-brown pebble-dash stucco, larger north windows. Photos: hip roof, quoins, signs, platform/railing, historic cupola view.
MATCH: named score 110 point-in dist 0, 396m2; outline 27.1x14.7m is larger than 55x40ft (16.8x12.2m) school, includes later rear/side additions, modelled as main hip block + rear addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -18.5deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='78001828'; NAME='Second Ward School'; GERS='82a63a15-0d61-4581-82dc-aa6df453bdbb'
ANG=-18.5; EAVE=4.6; TOTAL=6.8
WALL=[0.80, 0.68, 0.52, 1]; ROOF=[0.62, 0.63, 0.65, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-105.94408391,35.68579008)
FOOTPRINTS=[
 {'gersId': '82a63a15-0d61-4581-82dc-aa6df453bdbb', 'version': 4, 'outline': [[-105.9440931, 35.6858492], [-105.9441687, 35.6858699], [-105.9442167, 35.6857546], [-105.9441366, 35.6857326], [-105.9441383, 35.6857285], [-105.9439352, 35.6856728], [-105.943883, 35.6857985], [-105.9440905, 35.6858554], [-105.9440931, 35.6858492]]},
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

PTS=footprint_from_wkb('01030000000100000009000000463877056c7c5ac06ffe15e8c9d741400a1a8e426d7c5ac0c8e7ba95cad7414092b5e10b6e7c5ac0710a86cec6d7414039fdeabb6c7c5ac08966f915c6d74140ab590cc36c7c5ac0b3b794f3c5d74140c4622f6f697c5ac0dde05520c4d7414006103e94687c5ac0ab92c83ec8d74140b77d8ffa6b7c5ac07b64181ccad74140463877056c7c5ac06ffe15e8c9d74140',-105.94408391,35.68579008)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-10,8,-8,6.7,0,4.6)
    hip_cap(s,-10,8,-8,6.7,4.6,6.8,4.59,over=0.35)
    s.walls(8,15.5,-6,5,0,2.3)  # merged addition demoted/shrunk below historic school
    flat_cap(s,8,15.5,-6,5,2.18,2.44,mat='roof')
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.18, 0.36, 0.64, 0.82): s.win(((-10, -8), (-10, 6.7)),t,1.05,1.1,3.4,'rect')
    for t in (0.5,): s.win(((-10, -8), (-10, 6.7)),t,1.6,0.2,3.4,'door')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(((-10, 6.7), (8, 6.7)),t,1.15,1.0,3.6,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((8, -8), (-10, -8)),t,0.95,1.2,3.2,'rect')
    for t in (0.3, 0.65): s.win(((8, 5), (15.5, 5)),t,1.0,0.8,2.2,'rect')
    for t in (0.4, 0.7): s.win(((15.5, 5), (15.5, -6)),t,0.95,0.8,2.2,'rect')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    flat_cap(s,-11.2,-10,-8,6.7,0,0.55,mat='trim')  # front platform
    s.rail(((-11.1,-8),(-11.1,6.7)),0.55,1.35,n=16)
    for u,v in ((-6,5),(-1,-6),(4,5)): s.chimney(u,v,5.6,7.2,0.6)
    s.cyl(-1,-0.5,0.75,6.6,7.9,mat='trim',seg=8); s.cone(-1,-0.5,1.05,7.9,8.9,mat='roof',seg=8)  # bell cupola (historic)
def stage5(s):
# Stage 5: historic 55x40 facade read - quoins, head mouldings, 4 windows + door
    for v in (-8,6.7):
        for i in range(6): s.box(-10.35,-9.75,v-0.35,v+0.35,i*0.75,i*0.75+0.42,mat='trim')
    for t in (0.16,0.36,0.64,0.84):
        s.win(((-10,-8),(-10,6.7)),t,1.35,1.05,3.6)
        v=-8+14.7*t; s.box(-10.3,-9.85,v-0.85,v+0.85,3.6,3.92,mat='trim')
    s.win(((-10,-8),(-10,6.7)),0.5,1.9,0.15,3.6,'door'); s.win(((-10.05,-1.4),(-10.05,0.1)),0.5,1.5,3.65,4.25,'arch')
    s.band(-10,8,-8,6.7,4.25,4.65,mat='trim',off=0.13)
    s.rail(((-11.1,-8),(-11.1,6.7)),0.55,1.4,n=20)
def stage6(s):
# Stage 6: 55x40 school dominant, addition demoted, cupola at scale, regular tall windows
    s.cyl(-1,-0.5,1.0,6.5,8.2,mat='trim',seg=8); s.cone(-1,-0.5,1.4,8.2,9.5,mat='roof',seg=8)  # bell cupola enlarged
    s.box(-1.09,-0.91,-0.59,-0.41,9.5,10.3,mat='accent')
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(((-10,6.7),(8,6.7)),t,1.4,0.95,3.8); s.win(((8,-8),(-10,-8)),t,1.3,1.05,3.5)
    for t in (0.3,0.7): s.win(((8,5),(15.5,5)),t,1.0,0.8,2.1)
    s.band(8,15.5,-6,5,2.0,2.42,mat='wall',off=0.12)
    for u,v in ((-6,5),(-1,-6),(4,5)): s.chimney(u,v,5.8,7.5,0.7,mat='wall')  # corbelled chimneys seated
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 6.8m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
