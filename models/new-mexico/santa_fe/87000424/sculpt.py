#!/usr/bin/env python3
"""Scottish Rite Cathedral (87000424), 463 Paseo de Peralta, Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1911-12 Scottish Rite Cathedral, pink stucco reinforced concrete, hipped orange-red clay tile roofs, rectangular plan wrapping open courtyard, Moorish/Alhambra ornament: pointed horseshoe-arched windows/entries, alfiz molding, stylized drains, eaves brackets; entrance tower with two-story horseshoe arch flanked by triple engaged columns, broad stairs; 1950 NE courtyard completion in same materials. Photos: crenellated entrance tower, arched openings, tile hip roofs, pink walls.
MATCH: named 'Scottish Rite Temple' score 109.8 point-in 2489m2; footprint outline fills courtyard (fill 0.84), modelled as perimeter wings around court with entrance tower, not solid slab. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -15.8deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='87000424'; NAME='Scottish Rite Cathedral'; GERS='05c32c15-3e75-471e-8afb-aa2356779e6f'
ANG=-15.8; EAVE=9.5; TOTAL=13.5
WALL=[0.90, 0.62, 0.55, 1]; ROOF=[0.65, 0.35, 0.22, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-105.93640968,35.69166651)
FOOTPRINTS=[
 {'gersId': '05c32c15-3e75-471e-8afb-aa2356779e6f', 'version': 3, 'outline': [[-105.9362318, 35.6916503], [-105.9362576, 35.6916556], [-105.9361372, 35.6919314], [-105.9362791, 35.6919715], [-105.9362791, 35.6919925], [-105.9366402, 35.6920762], [-105.9366785, 35.691972], [-105.9367561, 35.6917622], [-105.9368314, 35.6915596], [-105.9364983, 35.691486], [-105.9364682, 35.6914793], [-105.93645, 35.6914749], [-105.936388, 35.6914595], [-105.936339, 35.6914474], [-105.936325, 35.6914439], [-105.936311, 35.6914404], [-105.936272, 35.6915442], [-105.9362318, 35.6916503]]},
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

PTS=footprint_from_wkb('010300000002000000120000006a9ec838eb7b5ac061623dff87d841406a28ffa4eb7b5ac0310cb32b88d841406ba400ace97b5ac0aa09473591d84140699b2cffeb7b5ac0cd21a98592d84140699b2cffeb7b5ac0e449d23593d841409cc7bce9f17b5ac084abf2f395d841407217618af27b5ac0b5dfda8992d841400675dbcff37b5ac0f4cdeca98bd841406b37b00bf57b5ac00f9e640685d841409dd09096ef7b5ac028d2fd9c82d841409d2f5118ef7b5ac034aec96482d84140b515fbcbee7b5ac0a0c0e03f82d841407a17efc7ed7b5ac01781b1be81d841400abe69faec7b5ac0bef3305981d84140575bb1bfec7b5ac065c2d43b81d84140a5f8f884ec7b5ac00b91781e81d84140460a65e1eb7b5ac0875e358584d841406a9ec838eb7b5ac061623dff87d8414005000000036e275bee7b5ac0798a66af88d8414037bd303ef17b5ac06c4c3e2c8ad841400296010cf07b5ac0095a379490d84140690bbe1fed7b5ac06fc9bb348fd84140036e275bee7b5ac0798a66af88d84140',-105.93640968,35.69166651)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-33,16,-22,-8,0,9.5)
    hip_cap(s,-33,16,-22,-8,9.5,12.5,4.38,over=0.35)
    s.walls(-33,-18,-8,38,0,8.5)
    hip_cap(s,-33,-18,-8,38,8.5,11.5,4.69,over=0.35)
    s.walls(2,16,-8,36,0,8.5)
    hip_cap(s,2,16,-8,36,8.5,11.5,4.38,over=0.35)
    s.walls(-18,2,26,38,0,8.0)
    hip_cap(s,-18,2,26,38,8.0,11.0,3.75,over=0.35)
    s.walls(8.5,16.5,-25,-14,0,17.5)  # entrance tower, narrower/taller
    flat_cap(s,8.5,16.5,-25,-14,17.35,17.65,mat='wall')
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.12, 0.28, 0.44, 0.6): s.win(((16, -22), (-33, -22)),t,1.2,1.2,4.2,'arch')
    for t in (0.12, 0.28, 0.44, 0.6, 0.76): s.win(((16, -22), (-33, -22)),t,1.1,5.4,8.6,'arch')
    for t in (0.2, 0.45, 0.7, 0.9): s.win(((-33, -8), (-33, 38)),t,1.1,1.2,4.0,'arch')
    for t in (0.25, 0.55, 0.85): s.win(((-33, -8), (-33, 38)),t,1.1,5.2,8.0,'arch')
    for t in (0.25, 0.55, 0.85): s.win(((16, 36), (16, -8)),t,1.1,1.2,4.0,'arch')
    for t in (0.3, 0.6, 0.88): s.win(((16, 36), (16, -8)),t,1.1,5.2,8.0,'arch')
    for t in (0.5,): s.win(((17, -24), (8, -24)),t,2.4,0.3,6.4,'arch')
    for t in (0.3, 0.5, 0.7): s.win(((17, -24), (8, -24)),t,0.85,9.8,12.4,'arch')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    for u in (8.6,11,13.4,15.8): s.box(u-0.55,u+0.55,-24.4,-23.6,13.5,14.7,mat='wall')  # tower crenellation
    s.steps(((8,-24),(17,-24)),0.5,w=6.0,top=1.2,n=5)  # entrance stairs
    s.band(-33,16,-22,-8,9.1,9.5,mat='trim',off=0.09)
def stage5(s):
# Stage 5: entrance tower identity - horseshoe arch, alfiz, crenellation, pink stucco
    s.win(((17.5,-25),(7.5,-25)),0.5,3.6,0.2,8.2,'arch')  # two-story horseshoe arch
    s.win(((17.5,-25),(7.5,-25)),0.5,2.4,0.2,4.6,'door')
    for u in (10.2,12.5,14.8): s.win(((u+0.7,-25.05),(u-0.7,-25.05)),0.5,1.15,9.6,13.2,'arch')
    flat_cap(s,9.6,15.4,-25.35,-24.95,8.5,9.0,mat='trim'); s.box(9.6,10.05,-25.35,-24.95,0,9.0,mat='trim'); s.box(14.95,15.4,-25.35,-24.95,0,9.0,mat='trim')  # alfiz frame
    for u in range(9,17,2): s.box(u-0.55,u+0.55,-25.3,-24.5,17.5,18.6,mat='wall')
    for v in range(-24,-14,2): s.box(16.1,16.9,v-0.55,v+0.55,17.5,18.6,mat='wall'); s.box(8.1,8.9,v-0.55,v+0.55,17.5,18.6,mat='wall')
    for t in (0.1,0.26,0.42,0.58,0.74,0.9):
        s.win(((16,-22),(-33,-22)),t,1.5,1.1,4.6,'arch'); s.win(((16,-22),(-33,-22)),t,1.4,5.3,8.8,'arch')
    s.brackets(((16,-22.3),(-33,-22.3)),9.05,n=18)
def stage6(s):
# Stage 6: pink stucco factor, tower proportion, horseshoe arch/windows at scale, alfiz
    s.win(((16.5,-25),(8.5,-25)),0.5,4.7,0.1,9.8,'arch')  # two-story horseshoe arch at scale
    s.win(((16.5,-25.04),(8.5,-25.04)),0.5,2.9,0.05,5.2,'door')
    for u in (9.3,10.1,10.9,14.1,14.9,15.7): s.column(u,-25.45,0,9.8,0.26,mat='trim')  # triple engaged columns
    s.box(9.2,15.8,-25.5,-25.05,9.9,10.5,mat='trim'); s.box(9.2,9.75,-25.5,-25.05,0,10.5,mat='trim'); s.box(15.25,15.8,-25.5,-25.05,0,10.5,mat='trim')  # alfiz
    for u in (10.4,12.5,14.6): s.win(((u+0.85,-25),(u-0.85,-25)),0.5,1.45,11.2,15.6,'arch')
    s.steps(((8.5,-25),(16.5,-25)),0.5,w=7.0,top=1.3,n=5)
    for seg in (((16,-22),(-33,-22)),((-33,-8),(-33,38)),((16,36),(16,-8)),((-18,38),(2,38))):
        for t in (0.1,0.26,0.42,0.58,0.74,0.9):
            s.win(seg,t,1.65,1.0,4.9,'arch'); s.win(seg,t,1.5,5.25,8.9,'arch')
    for seg in (((-18,-8),(-18,26)),((2,26),(2,-8)),((-18,26),(2,26))):  # courtyard faces
        for t in (0.2,0.45,0.7,0.9):
            s.win(seg,t,1.45,1.1,4.5,'arch'); s.win(seg,t,1.35,5.2,8.2,'arch')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.5m/total 13.5m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
