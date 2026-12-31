#!/usr/bin/env python3
"""Lujan--Ortiz House (99001680), 1 mi. from NM 502 on Co. Rd. 84, Jaconita.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Lujan-Ortiz House, Jaconita, Northern NM vernacular adobe, four rooms in north-south row, walls 22-24in thick slightly over 11ft tall, adobe gable ends, pitched metal roof, each room exterior door on east under full-length dropped portal with turned posts, pedimented window lintels, mud plaster, pole barn parallel 65ft away (not modelled). Photos: long gabled adobe, east portal, small windows, barn separate.
MATCH: point-in score 90 dist 0, 305m2; outline 19.4x18.9m includes portal/additions, main four-room row modelled with east portal. Barn is separate footprint, excluded. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -74.3deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='99001680'; NAME='Lujan--Ortiz House'; GERS='0150eed8-d5ec-42aa-9281-4be1e9f1a6b6'
ANG=-74.3; EAVE=3.5; TOTAL=6.4
WALL=[0.74, 0.62, 0.48, 1]; ROOF=[0.62, 0.63, 0.65, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-106.05911018,35.88639318)
FOOTPRINTS=[
 {'gersId': '0150eed8-d5ec-42aa-9281-4be1e9f1a6b6', 'version': 2, 'outline': [[-106.059183, 35.886314], [-106.059067, 35.88634], [-106.059057, 35.886311], [-106.058971, 35.88633], [-106.059027, 35.886493], [-106.059079, 35.886482], [-106.059081, 35.886487], [-106.059188, 35.886463], [-106.059167, 35.8864], [-106.059209, 35.886391], [-106.059183, 35.886314]]},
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

PTS=footprint_from_wkb('0103000000010000000b000000ab5e7ea7c9835ac054feb5bc72f141407651f4c0c7835ac07d91d09673f1414064e60297c7835ac0e38a8ba372f14140651a4d2ec6835ac05abbed4273f141402fa52e19c7835ac00491459a78f14140583849f3c7835ac0103fff3d78f1414029b4acfbc7835ac022aaf06778f14140341477bcc9835ac0990e9d9e77f1414028806264c9835ac05396218e75f141403fa88b14ca835ac0003ca24275f14140ab5e7ea7c9835ac054feb5bc72f14140',-106.05911018,35.88639318)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-4,3.5,-8.7,10.2,0,3.5)  # four-room row, narrow N-S bar
    gable_v_cap(s,-4,3.5,-8.7,10.2,3.5,5.7,axis='v',over=0.3)  # ridge N-S, adobe gable ends
    s.walls(-8.7,-4,-8.7,10.2,0,2.6)  # west addition demoted
    flat_cap(s,-8.7,-4,-8.7,10.2,2.48,2.74)
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.16, 0.38, 0.62, 0.86): s.win(((3.5, 10.2), (3.5, -8.7)),t,1.1,0.15,2.6,'door')
    for t in (0.27, 0.5, 0.74): s.win(((3.5, 10.2), (3.5, -8.7)),t,0.95,1.1,2.7,'rect')
    for t in (0.2, 0.45, 0.7, 0.9): s.win(((-8.7, -8.7), (-8.7, 10.2)),t,0.95,1.1,2.7,'rect')
    for t in (0.5,): s.win(((-4, 10.2), (3.5, 10.2)),t,0.9,1.2,2.7,'rect')
    for t in (0.5,): s.win(((3.5, -8.7), (-4, -8.7)),t,0.9,1.2,2.7,'rect')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    for v in range(-8,11,3): s.column(6.6,v,0,2.8,0.11,mat='trim')  # turned portal posts
    flat_cap(s,3.3,7.2,-9,10.6,2.8,3.05,mat='trim')  # dropped portal roof
    s.chimney(0,0,5.3,6.6,0.55,mat='wall'); s.chimney(0,7,5.3,6.6,0.55,mat='wall')
def stage5(s):
# Stage 5: four-room row read - room doors, pedimented lintels, dropped portal
    for v in range(-8,11,3):
        s.column(6.9,v,0,2.8,0.17,mat='accent'); s.box(6.4,7.4,v-0.14,v+0.14,2.4,2.8,mat='accent')
    flat_cap(s,6.65,7.15,-9.2,10.8,2.55,2.85,mat='accent'); flat_cap(s,3.3,7.5,-9.4,11.0,2.85,3.15,mat='trim')
    for t in (0.16,0.38,0.62,0.86):
        s.win(((3.5,10.2),(3.5,-8.7)),t,1.25,0.1,2.7,'door'); v=10.2-18.9*t
        s.box(3.35,3.75,v-0.8,v+0.8,2.7,2.97,mat='trim'); s.box(3.35,3.75,v-0.5,v+0.5,2.97,3.16,mat='trim')
    for t in (0.27,0.5,0.74): s.win(((3.5,10.2),(3.5,-8.7)),t,1.05,1.05,2.75)
    s.band(-4,3.5,-8.7,10.2,3.2,3.55,mat='wall',off=0.12)
def stage6(s):
# Stage 6: narrow four-room row legible, room doors under dropped east portal, addition demoted
    for t in (0.13,0.37,0.61,0.85):  # one exterior door per room, east wall plane
        s.win(((3.5,10.2),(3.5,-8.7)),t,1.4,0.05,2.8,'door')
        v=10.2-18.9*t; s.box(3.32,3.78,v-0.95,v+0.95,2.8,3.1,mat='trim')
    for v in (-4.2,0.6,5.4): s.box(3.35,3.7,v-0.16,v+0.16,0,3.5,mat='trim')  # room divisions
    for t in (0.25,0.5,0.75):
        s.win(((-8.7,-8.7),(-8.7,10.2)),t,1.15,0.9,2.4)
        s.win(((-4,10.2),(3.5,10.2)),t,1.1,1.1,2.8); s.win(((3.5,-8.7),(-4,-8.7)),t,1.1,1.1,2.8)
    for v in range(-8,11,2): s.column(7.0,v,0,2.85,0.19,mat='accent')  # turned posts, full length
    s.band(-8.7,-4,-8.7,10.2,2.35,2.72,mat='wall',off=0.12)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.5m/total 6.4m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
