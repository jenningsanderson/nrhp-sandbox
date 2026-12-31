#!/usr/bin/env python3
"""Wheelwright Museum of the American Indian (90001917), 704 Camino Lejo, Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1937 Wheelwright Museum, Navajo hooghan form: elongated octagon (N/S sides 30ft, other sides 16.5ft) with truncated pyramidal roof, flat-roofed rectangular east entrance (10.5x12ft, recessed double doors, stacked vigas above) and west extension, adobe-colored monolithic walls/roof, no visible doors/windows from public approach, lower story south, skylight in east roof hip. Photos: octagonal mass, entrance block, pyramidal roof.
MATCH: score 34.4 dist 5.6m 908m2 unnamed civic; outline merges large modern east/north museum additions with historic octagon at SW portion. Historic hooghan modelled within footprint, additions not modelled as historic fabric. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 1.0deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='90001917'; NAME='Wheelwright Museum of the American Indian'; GERS='64b566d8-b5dc-43b2-8c56-ae9ecf647480'
ANG=1.0; EAVE=4.8; TOTAL=8.6
WALL=[0.76, 0.62, 0.47, 1]; ROOF=[0.70, 0.56, 0.42, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-105.92767647,35.66240316)
FOOTPRINTS=[
 {'gersId': '64b566d8-b5dc-43b2-8c56-ae9ecf647480', 'version': 3, 'outline': [[-105.9274077, 35.6625829], [-105.9275821, 35.6625804], [-105.9275811, 35.6625313], [-105.927677, 35.6625299], [-105.9277184, 35.6624973], [-105.9277844, 35.6624977], [-105.9277848, 35.6624546], [-105.9278896, 35.6624553], [-105.9278902, 35.6623975], [-105.9278301, 35.6622912], [-105.9277886, 35.6622594], [-105.9278006, 35.6622491], [-105.9277184, 35.6621861], [-105.9276496, 35.6622453], [-105.9276825, 35.6622705], [-105.9276316, 35.6623144], [-105.9276636, 35.6623389], [-105.9276433, 35.6623761], [-105.927673, 35.6623867], [-105.9276738, 35.6624191], [-105.9274042, 35.662423], [-105.9274077, 35.6625829]]},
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

PTS=footprint_from_wkb('01030000000100000016000000c063d3a55a7b5ac0c5313784cfd44140b8f64f815d7b5ac03d7c3e6fcfd44140d0381e7d5d7b5ac0c6095dd3cdd4414017105a0f5f7b5ac0a38f9ec7cdd4414070f9febc5f7b5ac01a9826b6ccd441404befd1d1607b5ac06e9681b9ccd44140756e7fd3607b5ac0d90af54fcbd441401b930f8b627b5ac0eb47d455cbd44140d9d1938d627b5ac0e0b9f770c9d44140a4ef7f91617b5ac0dc3642f5c5d4414081a66fe3607b5ac0fb3b80eac4d44140638dc415617b5ac018271994c4d4414070f9febc5f7b5ac0d2ae9d83c2d4414070896d9c5e7b5ac001b73874c4d4414094a46b265f7b5ac0834d9d47c5d441401d2fee505e7b5ac0bed5dfb7c6d4414023ec25d75e7b5ac02f2f6585c7d44140a0f600825e7b5ac0769373bdc8d44140761893fe5e7b5ac016e75e16c9d44140c916ee015f7b5ac0755f2926cad44140134b25975a7b5ac0218fe046cad44140c063d3a55a7b5ac0c5313784cfd44140',-105.92767647,35.66240316)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.prism([(-17,-13),(-4,-13),(-2,-8),(-2,3),(-5,6),(-16,6),(-19,2),(-19,-9)],0,4.9,mat='wall',cap='roof')  # elongated octagon hooghan
    s.walls(-2,3,-7,2,0,4.2)
    flat_cap(s,-2,3,-7,2,4.08,4.34,mat='roof')  # flat roof/parapet cap
    s.walls(-19,-10,-23,-16,0,3.0)  # west extension/addition demoted
    flat_cap(s,-19,-10,-23,-16,2.88,3.14,mat='roof')  # flat roof/parapet cap
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.5,): s.win(((3, 2), (3, -7)),t,1.8,0.15,3.0,'door')
    for t in (0.3, 0.65): s.win(((-2, -16), (-19, -16)),t,0.9,1.2,2.6,'rect')
    for t in (0.35, 0.65): s.win(((-8, -23), (-19, -23)),t,0.9,0.9,2.4,'rect')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    pass  # stage6: smooth truncated-pyramid frustum replaces stepped rings
    flat_cap(s,-2.4,3.4,-7.4,2.4,4.2,4.5,mat='trim')  # entrance flat roof
    for i in range(5): s.box(2.6,3.3,-3.4,0.4,3.05+i*0.24,3.25+i*0.24,mat='accent')  # stacked vigas over door
def stage5(s):
# Stage 5: octagon read - parapet ring, east entrance stacked vigas, additions demoted
    s.prism([(-17.3,-13.3),(-3.7,-13.3),(-1.7,-8.2),(-1.7,3.2),(-4.8,6.3),(-16.2,6.3),(-19.3,2.2),(-19.3,-9.2)],4.65,5.05,mat='wall')
    flat_cap(s,-2.2,3.6,-7.6,2.6,4.2,4.55,mat='trim')
    for i in range(6): s.box(2.4,3.7,-3.8,0.8,2.95+i*0.26,3.18+i*0.26,mat='accent')  # stacked vigas
    s.win(((3.65,1.6),(3.65,-6.6)),0.5,2.1,0.1,3.1,'door')
    s.band(-19,-10,-23,-16,2.68,3.14,mat='wall',off=0.14); s.band(-2,3,-7,2,3.9,4.35,mat='wall',off=0.12)
def stage6(s):
# Stage 6: smooth truncated-pyramid roof (single frustum, no wedding-cake rings), additions demoted
    eave=[(-17,-13),(-4,-13),(-2,-8),(-2,3),(-5,6),(-16,6),(-19,2),(-19,-9)]
    cu,cv=-10.5,-3.5; top=[(cu+(u-cu)*0.42,cv+(v-cv)*0.42) for u,v in eave]
    for i in range(8):
        a,b=eave[i],eave[(i+1)%8]; ta,tb=top[i],top[(i+1)%8]
        for j in range(3):
            ea=(a[0]+(b[0]-a[0])*j/3,a[1]+(b[1]-a[1])*j/3); eb=(a[0]+(b[0]-a[0])*(j+1)/3,a[1]+(b[1]-a[1])*(j+1)/3)
            ra=(ta[0]+(tb[0]-ta[0])*j/3,ta[1]+(tb[1]-ta[1])*j/3); rb=(ta[0]+(tb[0]-ta[0])*(j+1)/3,ta[1]+(tb[1]-ta[1])*(j+1)/3)
            s.B.roof_quad('roof',(s.T(*ea),5.02),(s.T(*eb),5.02),(s.T(*rb),8.35),(s.T(*ra),8.35))
    s.prism(top,8.35,8.5,mat='roof',cap='roof')  # flat truncated top
    s.win(((3.68,1.8),(3.68,-6.8)),0.5,2.3,0.05,3.2,'door')  # recessed east entrance
    for i in range(6): s.box(2.35,3.85,-3.9,0.9,2.9+i*0.27,3.14+i*0.27,mat='accent')  # stacked vigas
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m/total 8.6m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
