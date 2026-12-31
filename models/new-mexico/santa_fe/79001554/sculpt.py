#!/usr/bin/env python3
"""Vierra, Carlos, House (79001554), 1002 Old Pecos Trail, Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1918-20 Carlos Vierra House, two-story adobe Spanish-Pueblo Revival prototype, rectangular plan, portales on both levels (west ground enclosed as office, north open; upper sealed, walled balconies remain), waist-high adobe front wall with archways, eleven ground rooms, two-story eastern art studio with large upper windows, vigas/corner fireplaces. Photos: stepped adobe masses behind wall, east elevation, tall studio mass.
MATCH: ASSUMPTIVE nearest score 31.6 dist 8.4m 324m2 unnamed; accepted as nearest house-scale footprint at 1002 Old Pecos Trail, stepped outline fits two-story adobe + studio. Northern 343m2 neighbour rejected as farther. Provisional. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 77.9deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='79001554'; NAME='Vierra, Carlos, House'; GERS='6a278a37-d161-4f94-83a4-49f9fba67bde'
ANG=77.9; EAVE=6.4; TOTAL=6.9
WALL=[0.76, 0.62, 0.47, 1]; ROOF=[0.62, 0.50, 0.38, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-105.93724297,35.67439938)
FOOTPRINTS=[
 {'gersId': '6a278a37-d161-4f94-83a4-49f9fba67bde', 'version': 2, 'outline': [[-105.9372482, 35.6744739], [-105.937342, 35.6744894], [-105.9373824, 35.6743351], [-105.9372091, 35.6743004], [-105.9372067, 35.6743216], [-105.9371628, 35.6743158], [-105.9371319, 35.6744325], [-105.9372554, 35.6744518], [-105.9372482, 35.6744739]]},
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

PTS=footprint_from_wkb('0103000000010000000900000008cfdfdffb7b5ac0b740272955d64140b4ca4c69fd7b5ac0d43f2dab55d6414025f6bf12fe7b5ac0bf85d09c50d64140df80e03bfb7b5ac001d7ba794fd64140e585cf31fb7b5ac0427e912b50d64140c741ae79fa7b5ac08a16eafa4fd6414074a213f8f97b5ac0056eddcd53d64140f6bf12fefb7b5ac03addc36f54d6414008cfdfdffb7b5ac0b740272955d64140',-105.93724297,35.67439938)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-9.5,5,-9,10.5,0,5.6)
    flat_cap(s,-9.5,5,-9,10.5,5.48,5.74,mat='roof')  # flat roof/parapet cap
    s.walls(5,8,-5,10.8,0,7.7)  # tall eastern studio
    flat_cap(s,5,8,-5,10.8,7.58,7.84,mat='roof')  # flat roof/parapet cap
    s.walls(-9.5,-2,5,10.8,0,6.4)
    flat_cap(s,-9.5,-2,5,10.8,6.28,6.54,mat='roof')  # flat roof/parapet cap
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.25, 0.5, 0.75): s.win(((5, 10.5), (5, -9)),t,1.05,1.0,2.7,'rect')
    for t in (0.3, 0.6): s.win(((5, 10.5), (5, -9)),t,1.05,3.8,5.4,'rect')
    for t in (0.3, 0.6): s.win(((8, 10.8), (8, -5)),t,1.5,3.6,6.2,'rect')
    for t in (0.3, 0.6): s.win(((-9.5, -9), (-9.5, 10.5)),t,1.0,1.0,2.7,'rect')
    for t in (0.35, 0.65): s.win(((-9.5, 10.8), (-2, 10.8)),t,1.05,3.9,5.9,'rect')
    for t in (0.35, 0.65): s.win(((5, -9), (-9.5, -9)),t,1.0,1.0,2.7,'rect')
    for t in (0.5,): s.win(((5, 10.5), (5, -9)),t,1.2,0.15,2.7,'door')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    for v in range(-7,10,4): s.column(9.2,v,0,3.0,0.13,mat='trim')  # portal posts
    flat_cap(s,7.8,9.8,-8,10.8,3.0,3.28,mat='trim')  # portal roof
    for u in range(-8,5,3): s.box(u-0.13,u+0.13,10.4,11.2,5.0,5.26,mat='accent')  # vigas
    s.chimney(-4,0,5.5,6.9,0.6)
def stage5(s):
# Stage 5: stepped masses, portales both levels, walled balconies, front wall, studio glass
    s.band(-9.5,5,-9,10.5,5.2,5.75,mat='wall',off=0.16); s.band(5,8,-5,10.8,7.3,7.85,mat='wall',off=0.16); s.band(-9.5,-2,5,10.8,6.0,6.55,mat='wall',off=0.14)
    for t in (0.22,0.5,0.78): s.win(((8,10.8),(8,-5)),t,2.2,3.7,7.0)
    for v in range(-7,10,3):
        s.column(9.6,v,0,3.0,0.18,mat='accent'); s.box(9.1,10.1,v-0.15,v+0.15,2.6,3.0,mat='accent')
    flat_cap(s,7.8,10.2,-8.4,11.2,3.0,3.32,mat='trim')
    s.walls(7.8,10.2,-8.4,11.2,3.32,4.15)  # walled upper balcony parapet (east)
    s.walls(-9.5,5,10.5,11.3,3.3,4.2)  # walled balcony parapet (north)
    for u in range(-8,5,3): s.column(u,11.6,0,3.3,0.16,mat='accent')
    flat_cap(s,-9.8,5.3,10.4,12.2,3.3,3.6,mat='trim')
    s.walls(11.2,11.7,-8,10,0,1.25,sides='E')  # waist-high front wall
    s.win(((11.7,-1),(11.7,2)),0.5,1.6,0.05,1.2,'arch')
    for t in (0.2,0.45,0.7,0.9): s.win(((5,10.5),(5,-9)),t,1.2,3.8,5.4)
def stage6(s):
# Stage 6: stepped adobe masses, front wall connected with returns, openings every elevation
    for v in (-8,10): s.walls(10.2,11.7,v-0.25,v+0.25,0,1.25)  # front-wall returns to portal
    flat_cap(s,11.1,11.85,-8.2,10.2,1.25,1.45,mat='wall')
    for t in (0.22,0.5,0.78): s.win(((11.7,-8),(11.7,10)),t,1.7,0.05,1.2,'arch')  # wall archways
    for a,b,c,d,h in ((-9.5,-2,5,10.8,6.4),(-9.5,5,-9,10.5,5.6),(5,8,-5,10.8,7.7)):
        s.band(a,b,c,d,h-0.4,h+0.18,mat='wall',off=0.18)  # stepped parapets
    for seg in (((-9.5,-9),(-9.5,10.5)),((5,-9),(-9.5,-9)),((-9.5,10.8),(-2,10.8))):
        for t in (0.2,0.45,0.7,0.9):
            s.win(seg,t,1.25,0.9,2.85); s.win(seg,t,1.2,3.7,5.35)
    for t in (0.2,0.5,0.8): s.win(((8,10.8),(8,-5)),t,2.4,3.55,7.1)  # studio glass at scale
    for v in range(-7,11,3): s.box(7.7,8.8,v-0.16,v+0.16,7.05,7.4,mat='accent')  # studio vigas
    s.chimney(-7,8,6.3,7.6,0.65,mat='wall')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 6.9m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
