#!/usr/bin/env python3
"""Nuestra Senora de Luz Church and Cemetery (95001452), 13 mi. SE of Santa Fe, N of I-25 frontage rd., Canoncito.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1880s Nuestra Senora de Luz Church, Canoncito, modest rectangular Territorial adobe church, cement stucco over adobe, stone foundation, pitched metal roof over traditional flat dirt roof, pedimented lintels, paneled doors, wood-lined openings, small bell tower/cupola with cross at front, side addition/sacristy, cemetery around. Photos: white gabled nave, front door with cross, small tower, side windows, lower side wing.
MATCH: named OSM candidate score 35.7 dist 16.9m 164m2 chosen over nearer unnamed ML rectangle (145m2, 6.4m) because named outline includes nave+side addition matching photos; ML rectangle is nave only. Identity provisional between the two overlapping footprints. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -77.3deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='95001452'; NAME='Nuestra Senora de Luz Church and Cemetery'; GERS='a79b8ec2-3854-4bc4-8fa1-58807fe2afef'
ANG=-77.3; EAVE=4.4; TOTAL=6.8
WALL=[0.96, 0.94, 0.9, 1]; ROOF=[0.62, 0.63, 0.65, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-105.82611766,35.54930469)
FOOTPRINTS=[
 {'gersId': 'a79b8ec2-3854-4bc4-8fa1-58807fe2afef', 'version': 1, 'outline': [[-105.8260326, 35.5492441], [-105.826074, 35.5493948], [-105.826222, 35.5493679], [-105.8262088, 35.54932], [-105.826141, 35.5493324], [-105.8261126, 35.5492295], [-105.8260326, 35.5492441]]},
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

PTS=footprint_from_wkb('01030000000100000007000000839bd6b7dd745ac0af8273a14dc64140dc847b65de745ac0d64b9d9152c64140164f3dd2e0745ac071fcf5af51c64140b7eadf9ae0745ac0f584251e50c64140a038807edf745ac00c512a8650c6414011f46107df745ac0cd3ffa264dc64140839bd6b7dd745ac0af8273a14dc64140',-105.82611766,35.54930469)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-8.8,8.2,-1.4,6,0,4.4)
    s.roof_gable(-8.8,8.2,-1.4,6,4.4,6.8,axis='u',over=0.3)
    s.walls(-3.5,8.2,-7.7,-1.4,0,3.2)
    s.roof_shed_v(-3.5,8.2,-7.7,-1.4,3.0,4.15,over=0.25)  # sacristy shed roof, clear of nave
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.5,): s.win(((-8.8, -1.4), (-8.8, 6)),t,1.3,0.15,2.9,'door')
    for t in (0.3, 0.6, 0.85): s.win(((-8.8, 6), (8.2, 6)),t,0.85,1.4,3.2,'arch')
    for t in (0.35, 0.7): s.win(((8.2, -1.4), (-8.8, -1.4)),t,0.85,1.4,3.2,'arch')
    for t in (0.35, 0.7): s.win(((8.2, -7.7), (-3.5, -7.7)),t,0.85,1.1,2.6,'rect')
    for t in (0.5,): s.win(((8.2, 6), (8.2, -1.4)),t,0.8,2.2,3.8,'arch')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    s.box(-9.6,-7.6,1.2,3.4,5.6,7.6,mat='wall')  # bell tower
    s.pyramid(-8.6,2.3,1.25,1.35,7.6,8.7,mat='roof')  # tower cap
    s.box(-8.72,-8.48,2.18,2.42,8.7,9.7,mat='accent'); s.box(-9.05,-8.15,2.18,2.42,9.25,9.45,mat='accent')  # cross
    s.steps(((-8.8,1.4),(-8.8,3.4)),0.5,w=2.0,top=0.45,n=2)
def stage5(s):
# Stage 5: white stucco, stone foundation, pedimented lintels, tower arch
    s.band(-8.8,8.2,-1.4,6,0,0.65,mat='roof',off=0.12); s.band(-3.5,8.2,-7.7,-1.4,0,0.55,mat='roof',off=0.1)  # stone foundation, grey not near-black
    for t in (0.3,0.6,0.85):
        s.win(((-8.8,6),(8.2,6)),t,1.0,1.35,3.35,'arch'); u=-8.8+17*t
        s.box(u-0.7,u+0.7,5.85,6.25,3.35,3.62,mat='trim'); s.box(u-0.45,u+0.45,5.85,6.25,3.62,3.82,mat='trim')
    s.win(((-8.85,1.2),(-8.85,3.4)),0.5,1.45,0.1,3.1,'arch')
    s.win(((-9.65,1.2),(-9.65,3.4)),0.5,0.95,5.9,7.3,'arch')  # bell opening
    s.band(-8.8,8.2,-1.4,6,4.05,4.45,mat='trim',off=0.12)
def stage6(s):
# Stage 6: clean sacristy shed plane, grey stone foundation, white stucco factor, regular openings
    s.roof_shed_v(-3.5,8.2,-7.7,-1.4,3.02,4.18,over=0.28)  # single clean shed plane over sacristy
    s.band(-8.8,8.2,-1.4,6,0,0.7,mat='roof',off=0.16); s.band(-3.5,8.2,-7.7,-1.4,0,0.6,mat='roof',off=0.14)
    for seg in (((-8.8,6),(8.2,6)),((8.2,-1.4),(-8.8,-1.4))):
        for t in (0.18,0.42,0.66,0.88):
            s.win(seg,t,1.05,1.3,3.45,'arch')
    for t in (0.25,0.5,0.75): s.win(((8.2,-7.7),(-3.5,-7.7)),t,1.0,1.05,2.7,'arch')
    s.win(((-8.85,1.1),(-8.85,3.5)),0.5,1.55,0.05,3.2,'arch')
    s.win(((-9.68,1.1),(-9.68,3.5)),0.5,1.05,5.85,7.4,'arch')  # bell opening
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6,shed_v_step=4.0); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/total 6.8m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
