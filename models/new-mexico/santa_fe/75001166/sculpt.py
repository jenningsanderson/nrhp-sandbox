#!/usr/bin/env python3
"""Bergere, Alfred M., House (75001166), 135 Grant Ave., Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Early-1870s Fort Marcy officers' quarters Plan C at 135 Grant Ave, one of two survivors; originally L-shaped cross-gabled tin roof, 3 brick chimneys, full front porch on 8 squared beams with railing, L rear porch, 18 double-hung windows with dark green shutters, paneled/glazed front door. 1926: cross-gable removed, upper story squared, flat roof Spanish-Pueblo conversion, 5 second-floor bedrooms, new front porch and large-pane first-floor windows, south sunroom, east utility/bath additions and garage. Photos: two-story flat-roof front facing west with two-level porch/balcony, rear pitched kitchen wing and chimneys.
MATCH: ASSUMPTIVE nearest: score 27.6, dist 12.4m, 409m2, no name; accepted because it is the large two-story house form east of Grant Ave opposite the named Tully House, L/stepped outline (42.5x14.4m incl. east additions/garage) fits main block + east wing. Provisional identity. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -16.6deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='75001166'; NAME='Bergere, Alfred M., House'; GERS='8488861f-84ec-4339-85ea-7eb97035be19'
ANG=-16.6; EAVE=6.8; TOTAL=7.2
WALL=[0.85, 0.78, 0.66, 1]; ROOF=[0.62, 0.52, 0.42, 1]; ACCENT=[0.1, 0.2, 0.14, 1]; TEXTURE='stucco'
ANCHOR=(-105.93973872,35.68942883)
FOOTPRINTS=[
 {'gersId': '8488861f-84ec-4339-85ea-7eb97035be19', 'version': 2, 'outline': [[-105.9395004, 35.689432], [-105.9399506, 35.6895418], [-105.9399967, 35.6894171], [-105.9398807, 35.6893888], [-105.9398524, 35.6894652], [-105.9397128, 35.6894311], [-105.9397245, 35.6893995], [-105.93953, 35.689352], [-105.9395004, 35.689432]]},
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

PTS=footprint_from_wkb('010300000001000000090000000d2549c6207c5ac06e68ca4e3fd84140c2b68f26287c5ac0cc1cdce742d841404436ebe7287c5ac0cee6ccd13ed8414010296101277c5ac0461d67e43dd841404c44ae8a267c5ac074dd4a6540d841407ce82741247c5ac033ac3d473fd84140ffaf3a72247c5ac07b30293e3ed8414019e76f42217c5ac052b7b3af3cd841400d2549c6207c5ac06e68ca4e3fd84140',-105.93973872,35.68942883)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-20,-6,-7,6,0,6.8)
    flat_cap(s,-20,-6,-7,6,6.68,6.94,mat='roof')  # flat roof/parapet cap
    s.walls(-6,8,-3,6,0,4.4)  # east addition demoted below two-story front
    flat_cap(s,-6,8,-3,6,4.28,4.54,mat='roof')  # flat roof/parapet cap
    s.walls(8,20,-2,6,0,3.0)  # rear kitchen wing demoted
    s.roof_gable(8,20,-2,6,3.0,3.9,axis='u',over=0.3)
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.25, 0.5, 0.75): s.win(((-20, -7), (-20, 6)),t,1.2,0.9,2.9,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(((-20, -7), (-20, 6)),t,1.1,3.9,6.1,'rect')
    for t in (0.3, 0.6): s.win(((-6, -7), (-20, -7)),t,1.1,1.0,2.8,'rect')
    for t in (0.3, 0.6): s.win(((-6, -7), (-20, -7)),t,1.1,4.0,6.0,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((8, -3), (-6, -3)),t,1.1,1.0,2.8,'rect')
    for t in (0.3, 0.6): s.win(((-6, 6), (8, 6)),t,1.0,1.0,2.7,'rect')
    for t in (0.3, 0.65): s.win(((20, -2), (8, -2)),t,1.0,0.9,2.5,'rect')
    for t in (0.5,): s.win(((-20, -7), (-20, 6)),t,1.3,0.15,2.9,'door')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    for v in range(-6,7,3): s.column(-21.6,v,0,3.2,0.13,mat='trim')  # front porch posts
    flat_cap(s,-22.4,-20,-7.4,6.4,3.2,3.45,mat='trim'); flat_cap(s,-22.4,-20,-7.4,6.4,6.2,6.45,mat='trim')  # porch/balcony roofs
    s.rail(((-22.3,-7),(-22.3,6)),3.45,4.3,n=14)
    s.chimney(-14,0,6.6,8.2,0.7); s.chimney(14,2,4.6,6.0,0.65)
def stage5(s):
# Stage 5: two-level west porch/balcony at full scale, sunroom, flat parapet front
    s.band(-20,-6,-7,6,6.4,6.95,mat='wall',off=0.16); s.band(-6,8,-3,6,4.05,4.55,mat='wall',off=0.14)
    for v in range(-6,7,3):
        s.column(-22.2,v,0,3.2,0.2,mat='accent'); s.column(-22.2,v,3.45,6.2,0.17,mat='accent')
        s.box(-22.5,-21.9,v-0.15,v+0.15,2.8,3.2,mat='accent')
    flat_cap(s,-22.6,-19.8,-7.5,6.5,3.2,3.5,mat='trim'); flat_cap(s,-22.6,-19.8,-7.5,6.5,6.2,6.5,mat='trim')
    s.rail(((-22.4,-7),(-22.4,6)),3.5,4.4,n=16); s.rail(((-22.4,-7),(-22.4,6)),0.1,0.95,n=16)
    s.walls(-18,-10,-9.2,-7,0,3.0); flat_cap(s,-18.3,-9.7,-9.5,-6.8,3.0,3.28,mat='trim')  # south sunroom
    for t in (0.2,0.5,0.8): s.win(((-10,-9.2),(-18,-9.2)),t,1.9,0.7,2.7)
    for t in (0.18,0.42,0.66,0.88):
        s.win(((-20,-7),(-20,6)),t,1.45,0.8,3.0); s.win(((-20,-7),(-20,6)),t,1.3,3.9,6.2)
        for v in (-5.5,-1.5,2.5,5.0): pass
def stage6(s):
# Stage 6: flat-roof Spanish-Pueblo front dominant, shuttered rhythm, additions demoted
    s.band(-20,-6,-7,6,6.35,7.0,mat='wall',off=0.2)  # raised flat parapet, front block only
    for t in (0.16,0.38,0.62,0.84):
        s.win(((-20,-7),(-20,6)),t,1.55,0.75,3.05); s.win(((-20,-7),(-20,6)),t,1.45,3.85,6.25)
        v=-7+13*t
        for dv in (-1.05,1.05): s.box(-20.32,-19.98,v+dv-0.32,v+dv+0.32,0.8,3.0,mat='accent')  # dark-green shutters
        for dv in (-0.98,0.98): s.box(-20.32,-19.98,v+dv-0.3,v+dv+0.3,3.9,6.2,mat='accent')
    s.win(((-20,-7),(-20,6)),0.5,1.5,0.05,3.0,'door')
    for seg in (((8,-3),(-6,-3)),((-6,6),(8,6)),((20,-2),(8,-2)),((8,6),(20,6))):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.3,0.85,2.75)
    s.chimney(-16,3,6.7,8.3,0.75,mat='roof'); s.chimney(-10,-3,6.7,8.3,0.75,mat='roof')  # brick chimneys
    for v in range(-6,7,3): s.box(-20.9,-19.9,v-0.15,v+0.15,6.35,6.68,mat='accent')  # vigas
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 7.2m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
