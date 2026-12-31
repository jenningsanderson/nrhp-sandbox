#!/usr/bin/env python3
"""Crespin, Gregorio, House (75001167), 132 E. De Vargas St., Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Early-18th-century adobe Gregorio Crespin House, five rooms+portal in 1867 enlarged to twelve rooms by 1914, flat roof on vigas (carved center viga), brick-color plaster with traced mortar lines (later), fired-brick coping on N/S/W walls, slender rectangular portal posts, rounded adobe fireplaces, smaller similar house on south. Photos: long low one-story adobe, front facing NE, deep portal along front.
MATCH: named 'Gregorio Crespín House' score 48 dist 7.9m, 340m2; stepped outline fits enlarged twelve-room adobe + portal. Smaller south house not separately modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 73.8deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='75001167'; NAME='Crespin, Gregorio, House'; GERS='0aa6cbbb-f59a-4537-8c66-d8ef5cc0e8d9'
ANG=73.8; EAVE=3.4; TOTAL=3.8
WALL=[0.68, 0.42, 0.32, 1]; ROOF=[0.58, 0.40, 0.30, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='brick'
ANCHOR=(-105.93907898,35.68387459)
FOOTPRINTS=[
 {'gersId': '0aa6cbbb-f59a-4537-8c66-d8ef5cc0e8d9', 'version': 3, 'outline': [[-105.9390215, 35.6839658], [-105.9391549, 35.6840049], [-105.9392346, 35.68378], [-105.9390268, 35.6837314], [-105.9390221, 35.6837449], [-105.9389984, 35.6838117], [-105.9390761, 35.6838299], [-105.9390674, 35.6838543], [-105.9391447, 35.6838724], [-105.9391307, 35.683912], [-105.9390932, 35.6839032], [-105.9390804, 35.6839395], [-105.9390334, 35.6839285], [-105.9390215, 35.6839658]]},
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

PTS=footprint_from_wkb('0103000000010000000e0000006a2fa2ed187c5ac08f4afb308cd741403458271d1b7c5ac0e1e6f9788dd741406391706b1c7c5ac056d4601a86d741405204dd03197c5ac0c81fb18284d74140296e26f0187c5ac04527f0f384d74140c4bfbe8c187c5ac0a30f4c2487d74140227da4d2197c5ac07343f8bc87d7414058ef26ae197c5ac04fdda68988d741408d2d5ff21a7c5ac08a517c2189d74140dbcaa6b71a7c5ac0c5abac6d8ad7414058795d1a1a7c5ac09cd0da238ad741402294ade4197c5ac0a7785c548bd7414082b68b1f197c5ac0b32616f88ad741406a2fa2ed187c5ac08f4afb308cd74140',-105.93907898,35.68387459)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-13,10,-8,6,0,3.4)
    flat_cap(s,-13,10,-8,6,3.28,3.54,mat='roof')  # flat roof/parapet cap
    s.walls(-13,-2,6,10.5,0,2.4)  # smaller south house demoted
    flat_cap(s,-13,-2,6,10.5,2.28,2.54,mat='roof')  # flat roof/parapet cap
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.15, 0.35, 0.55, 0.75, 0.9): s.win(((-13, 6), (10, 6)),t,0.95,0.9,2.5,'rect')
    for t in (0.45,): s.win(((-13, 6), (10, 6)),t,1.1,0.15,2.5,'door')
    for t in (0.2, 0.45, 0.7): s.win(((10, -8), (-13, -8)),t,0.9,0.9,2.4,'rect')
    for t in (0.5,): s.win(((10, 6), (10, -8)),t,0.9,0.9,2.4,'rect')
    for t in (0.3, 0.65): s.win(((-13, 10.5), (-2, 10.5)),t,0.9,0.9,2.4,'rect')
    for t in (0.5,): s.win(((-13, 6), (-13, 10.5)),t,0.9,0.9,2.4,'rect')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    for u in range(-12,10,3): s.column(u,8.2,0,2.9,0.11,mat='trim')  # portal posts
    flat_cap(s,-13.4,10.4,5.8,8.8,2.9,3.15,mat='trim')  # portal roof
    s.band(-13,10,-8,6,3.15,3.42,mat='accent',off=0.07)  # brick coping
    s.chimney(-6,-3,3.3,4.4,0.55)
def stage5(s):
# Stage 5: deep front portal, brick coping, rounded fireplaces, south house separated
    for u in range(-12,10,3):
        s.column(u,8.6,0,2.9,0.18,mat='accent'); s.box(u-0.14,u+0.14,8.1,9.1,2.55,2.9,mat='accent')
    flat_cap(s,-13.4,10.4,8.35,8.85,2.7,3.0,mat='accent'); flat_cap(s,-13.6,10.6,5.8,9.2,3.0,3.3,mat='trim')
    s.box(-0.25,0.25,5.6,9.4,2.75,3.15,mat='accent')  # carved centre viga, oversized
    s.band(-13,10,-8,6,3.05,3.55,mat='accent',off=0.18)
    s.cyl(-7,-4,0.55,3.3,4.7,mat='wall',seg=10); s.cyl(5,-3,0.55,3.3,4.7,mat='wall',seg=10)
    s.band(-13,-2,6,10.5,2.1,2.5,mat='wall',off=0.15)
    for t in (0.12,0.3,0.5,0.7,0.88):
        s.win(((-13,6),(10,6)),t,1.15,0.8,2.65)
        u=-13+23*t; s.box(u-0.75,u+0.75,5.85,6.2,2.65,2.9,mat='accent')
def stage6(s):
# Stage 6: brick-colour plaster (baseColorFactor+brick texture), deep portal, flat roof, coping
    s.band(-13,10,-8,6,3.32,3.62,mat='trim',off=0.22)  # fired-brick coping line at parapet top
    s.band(-13,-2,6,10.5,3.02,3.3,mat='trim',off=0.2)
    for t in (0.1,0.26,0.42,0.58,0.74,0.9):
        s.win(((-13,6),(10,6)),t,1.3,0.7,2.7)
        u=-13+23*t; s.box(u-0.85,u+0.85,5.8,6.25,2.7,2.98,mat='accent')
    for t in (0.34,0.66): s.win(((-13,6),(10,6)),t,1.25,0.05,2.65,'door')
    for seg in (((10,-8),(-13,-8)),((10,6),(10,-8)),((-13,10.5),(-2,10.5))):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.2,0.8,2.6)
    s.box(-0.3,0.3,5.4,9.6,2.68,3.18,mat='accent')  # carved centre viga at scale
    for u in range(-12,11,3): s.box(u-0.16,u+0.16,7.9,9.3,2.5,2.86,mat='accent')  # portal corbels
    for u in (-10,-4,3,8): s.box(u-0.18,u+0.18,-8.9,-7.7,2.95,3.28,mat='accent')  # canales, rear
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m/total 3.8m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
