#!/usr/bin/env python3
"""Alarid, Ricardo, House (84003054), 534 Alarid St., Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. c.1902-11 Ricardo Alarid House, one-story ell-shaped adobe with cement plaster painted white, simple portal along entire main facade, flat roof front section, slightly pitched rear addition, large for neighbourhood, set back on large lot, dark pine wainscot/woodwork. Photos: long portal with posts, white walls, rear addition, deteriorated but little altered.
MATCH: ASSUMPTIVE nearest score 30.5 dist 9.5m 463m2 unnamed; ell/stepped outline (27.9x25.4m) fits large ell adobe + portal, neighbours are small houses 22m+ away. Provisional. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -87.6deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84003054'; NAME='Alarid, Ricardo, House'; GERS='2865f645-4ae7-4315-9474-607f1a055825'
ANG=-87.6; EAVE=3.4; TOTAL=3.8
WALL=[0.97, 0.95, 0.90, 1]; ROOF=[0.84, 0.80, 0.72, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-105.95275756,35.68244003)
FOOTPRINTS=[
 {'gersId': '2865f645-4ae7-4315-9474-607f1a055825', 'version': 2, 'outline': [[-105.9527731, 35.6824836], [-105.9527725, 35.682472], [-105.952799, 35.6824711], [-105.9527999, 35.6824896], [-105.9527942, 35.6824898], [-105.9527971, 35.6825465], [-105.9528778, 35.6825438], [-105.9528744, 35.6824749], [-105.9528631, 35.6824753], [-105.9528571, 35.6823548], [-105.9528016, 35.6823567], [-105.952726, 35.6823592], [-105.952725, 35.6823403], [-105.9526965, 35.6823412], [-105.9526943, 35.6822973], [-105.9525849, 35.6823009], [-105.9525942, 35.6824854], [-105.9527011, 35.6824818], [-105.9527007, 35.6824744], [-105.9527301, 35.6824734], [-105.9527307, 35.682485], [-105.9527731, 35.6824836]]},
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

PTS=footprint_from_wkb('010300000001000000160000008c40063cfa7c5ac03607639f5bd74140cd018239fa7c5ac0c537143e5bd74140562aa8a8fa7c5ac08a7b87365bd7414074886eacfa7c5ac018eeb7d15bd7414062348694fa7c5ac0426d65d35bd74140500eb0a0fa7c5ac0e8bf07af5dd7414067052bf3fb7c5ac0358b61985dd74140854ce8e4fb7c5ac0a2eb67565bd741402c0483b5fb7c5ac0f5e9c2595bd74140bb90589cfb7c5ac06222ef6657d74140e5e48fb3fa7c5ac06e5adf7657d7414021037976f97c5ac0f70fd88b57d7414039454772f97c5ac0159f4ced56d74140e0a0bdfaf87c5ac0515bd9f456d741407b6583f1f87c5ac016d3968455d74140760aa826f77c5ac004c4c9a255d74140fed6a94df77c5ac0ad7f7cae5bd741403fd7080ef97c5ac0bf8e49905bd7414015585b0cf97c5ac0b92d36525bd741408c5aab87f97c5ac0e9b1d2495bd741404b992f8af97c5ac05a8121ab5bd741408c40063cfa7c5ac03607639f5bd74140',-105.95275756,35.68244003)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-11,9,-10,3,0,3.4)
    flat_cap(s,-11,9,-10,3,3.28,3.54,mat='roof')  # flat roof/parapet cap
    s.walls(-4,16,3,15,0,2.9)  # rear addition demoted
    s.roof_gable(-4,16,3,15,2.9,3.55,axis='u',over=0.3)  # slight rear pitch only
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.18, 0.38, 0.62, 0.85): s.win(((9, -10), (-11, -10)),t,1.05,0.9,2.6,'rect')
    for t in (0.5,): s.win(((9, -10), (-11, -10)),t,1.15,0.15,2.6,'door')
    for t in (0.4, 0.7): s.win(((-11, -10), (-11, 3)),t,0.95,0.9,2.5,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((-4, 15), (16, 15)),t,0.95,0.9,2.5,'rect')
    for t in (0.4, 0.7): s.win(((16, 15), (16, 3)),t,0.95,0.9,2.5,'rect')
    for t in (0.3, 0.65): s.win(((16, 3), (-4, 3)),t,0.95,0.9,2.5,'rect')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    for u in range(-10,9,3): s.column(u,-12.2,0,2.9,0.11,mat='trim')  # facade portal posts
    flat_cap(s,-11.4,9.4,-13,-9.8,2.9,3.14,mat='trim')  # portal roof
    s.chimney(-5,-3,3.3,4.5,0.55); s.chimney(8,9,4.0,5.1,0.55)
def stage5(s):
# Stage 5: white ell, full-facade portal at scale, flat front parapet
    for u in range(-10,9,3):
        s.column(u,-12.6,0,2.9,0.19,mat='accent'); s.box(u-0.15,u+0.15,-13.1,-12.1,2.5,2.9,mat='accent')
    flat_cap(s,-11.4,9.4,-12.85,-12.35,2.65,2.95,mat='accent'); flat_cap(s,-11.6,9.6,-13.4,-9.7,2.95,3.28,mat='trim')
    s.band(-11,9,-10,3,3.05,3.55,mat='wall',off=0.16)
    for t in (0.14,0.34,0.66,0.86): s.win(((9,-10),(-11,-10)),t,1.3,0.8,2.75)
    s.win(((9,-10),(-11,-10)),0.5,1.35,0.1,2.75,'door')
    for t in (0.25,0.5,0.75): s.win(((-4,15),(16,15)),t,1.2,0.85,2.65)
def stage6(s):
# Stage 6: white plaster factor, flat front roof/parapet, portal openings at scale
    s.band(-11,9,-10,3,3.18,3.62,mat='wall',off=0.2)  # flat front parapet
    flat_cap(s,-11,9,-10,3,3.42,3.6,mat='roof')
    for t in (0.1,0.26,0.42,0.58,0.74,0.9):
        s.win(((9,-10),(-11,-10)),t,1.4,0.7,2.85)
        u=9-20*t; s.box(u-0.85,u+0.85,-10.35,-9.95,2.85,3.12,mat='accent')  # dark pine lintels
    s.win(((9,-10),(-11,-10)),0.5,1.45,0.05,2.85,'door')
    s.seg((-11,-10.12),(9,-10.12),0,0.85,mat='accent',off=0.06)  # dark pine wainscot
    for seg in (((-11,-10),(-11,3)),((-4,15),(16,15)),((16,15),(16,3)),((16,3),(-4,3))):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.25,0.8,2.6)
    for u in range(-10,10,2): s.column(u,-12.7,0,2.95,0.2,mat='accent')  # heavy portal posts, full facade
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m/total 3.8m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
