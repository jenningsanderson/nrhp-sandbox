#!/usr/bin/env python3
"""Connor Hall (88001561), 1060 Cerrillos Rd., NMSD, Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1927-28 Connor Hall, NMSD dormitory, three-story masonry/stucco Spanish Pueblo Revival, irregular stepped massing, recessed fenestration, flat roof rounded parapets, double-hung windows with wood lintels, entry recessed under buttressed mission-like arch, third-floor SE arcade, 1956-57 rear addition, original L-shaped. Photo: east facade, tall glazed entry, stepped parapets, small windows.
MATCH: exact-name score 115 point-in 1334m2; stepped L outline modelled as three stepped blocks. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -50.9deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='88001561'; NAME='Connor Hall'; GERS='2b1d23ee-4b7d-42f9-9037-cbb909982a3b'
ANG=-50.9; EAVE=10.2; TOTAL=10.7
WALL=[0.85, 0.78, 0.66, 1]; ROOF=[0.68, 0.58, 0.46, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-105.95760540,35.67606666)
FOOTPRINTS=[
 {'gersId': '2b1d23ee-4b7d-42f9-9037-cbb909982a3b', 'version': 3, 'outline': [[-105.9575511, 35.6758989], [-105.9574351, 35.675974], [-105.9574049, 35.675941], [-105.9572919, 35.6760094], [-105.957343, 35.6760651], [-105.95739, 35.6761122], [-105.9574411, 35.6760785], [-105.9574824, 35.6761251], [-105.9574823, 35.6761276], [-105.957424, 35.6761658], [-105.9576029, 35.6763456], [-105.9577176, 35.6762703], [-105.9576903, 35.6762428], [-105.9578115, 35.6762523], [-105.9578223, 35.6761608], [-105.957801, 35.676159], [-105.9578071, 35.6761164], [-105.9577882, 35.6761164], [-105.9577951, 35.676053], [-105.9577435, 35.6760525], [-105.9577505, 35.6759879], [-105.957697, 35.675987], [-105.9576539, 35.6759384], [-105.9576733, 35.6759256], [-105.9576263, 35.6758786], [-105.9575685, 35.6759166], [-105.9575511, 35.6758989]]},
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

PTS=footprint_from_wkb('0103000000010000001b000000edaf6884487d5ac08173ebda83d64140b8a2de9d467d5ac02079e75086d64140eea1331f467d5ac04583143c85d6414072ce3e45447d5ac0f064dc7987d641407d03931b457d5ac0c63b1b4d89d641401ee1b4e0457d5ac09bb635d88ad64140291609b7467d5ac0ae8383bd89d64140b89f4264477d5ac09b406c448bd64140ed3fd763477d5ac024f664598bd64140f419506f467d5ac03bd6d6998cd641408183ac5d497d5ac091651c7e92d641406eb3c23e4b7d5ac0c8e0720690d64140928c41cc4a7d5ac0e613c31f8fd64140e50e9bc84c7d5ac0222c746f8fd641404a78e7f54c7d5ac0296be56f8cd64140dfc4909c4c7d5ac0b2f2cb608cd641401a9826b64c7d5ac0062571fb8ad64140a9dfe0664c7d5ac0062571fb8ad6414038b1d1834c7d5ac06dae9ae788d64140399d64ab4b7d5ac084f068e388d6414092cec0c84b7d5ac0f17e81c586d641408c9e5be84a7d5ac0b5c2f4bd86d64140c25895334a7d5ac0270e452685d6414027f0f3844a7d5ac0bc43e5ba84d641408712d2bf497d5ac07b88a13083d6414081cb63cd487d5ac069e9656f84d64140edaf6884487d5ac08173ebda83d64140',-105.95760540,35.67606666)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-24,8,-14,19,0,10.2)
    flat_cap(s,-24,8,-14,19,10.08,10.34,mat='roof')  # flat roof/parapet cap
    s.walls(8,23,-14,18,0,8.6)
    flat_cap(s,8,23,-14,18,8.48,8.74,mat='roof')  # flat roof/parapet cap
    s.walls(-24,-8,6,19.6,0,6.8)  # rear addition demoted
    flat_cap(s,-24,-8,6,19.6,6.68,6.94,mat='roof')  # flat roof/parapet cap
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.15, 0.35, 0.55, 0.75, 0.9): s.win(((8, -14), (-24, -14)),t,1.1,1.0,2.9,'rect')
    for t in (0.15, 0.35, 0.55, 0.75): s.win(((8, -14), (-24, -14)),t,1.1,4.2,6.1,'rect')
    for t in (0.2, 0.45, 0.7): s.win(((8, -14), (-24, -14)),t,1.1,7.4,9.4,'rect')
    for t in (0.3, 0.6, 0.85): s.win(((23, 18), (23, -14)),t,1.1,1.0,2.9,'rect')
    for t in (0.3, 0.6): s.win(((23, 18), (23, -14)),t,1.1,4.2,6.1,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((-24, 19), (8, 19)),t,1.1,1.0,2.9,'rect')
    for t in (0.5,): s.win(((23, -14), (8, -14)),t,2.0,0.15,3.6,'arch')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    pass
    for u in range(-20,6,4): s.box(u-0.13,u+0.13,-14.8,-13.9,9.5,9.76,mat='accent')  # vigas
    pass  # stage5 SE arcade below
def stage5(s):
# Stage 5: buttressed mission-arch entry, SE third-floor arcade, stepped parapets
    for a,b,c,d,h in ((-24,8,-14,19,10.2),(8,23,-14,18,8.6),(-24,-8,6,19.6,6.8)):
        s.band(a,b,c,d,h-0.45,h+0.18,mat='wall',off=0.17)
    flat_cap(s,11.5,19.5,-15.6,-13.9,0,7.0,mat='wall')
    s.box(10.8,12.2,-16.2,-13.9,0,5.2,mat='wall'); s.box(18.8,20.2,-16.2,-13.9,0,5.2,mat='wall')  # buttresses
    flat_cap(s,12.8,18.2,-15.7,-13.9,7.0,7.9,mat='wall'); s.box(14.2,16.8,-15.7,-13.9,7.9,8.6,mat='wall')
    s.win(((19.5,-15.65),(11.5,-15.65)),0.5,3.4,0.1,6.4,'arch')  # tall glazed mission arch
    s.win(((19.5,-15.7),(11.5,-15.7)),0.5,1.9,0.1,3.6,'door')
    for u in range(9,23,3): s.column(u,-15.6,6.4,8.6,0.17,mat='accent')  # SE arcade
    flat_cap(s,8,23,-16.2,-13.9,8.6,8.92,mat='trim'); s.rail(((8,-15.9),(23,-15.9)),6.4,7.25,n=16)
    for t in (0.12,0.3,0.48,0.66,0.84):
        for h0,h1 in ((1.0,3.1),(4.2,6.3),(7.4,9.6)): s.win(((8,-14),(-24,-14)),t,1.3,h0,h1)
    for u in range(-21,7,3): s.box(u-0.16,u+0.16,-15.1,-13.8,9.45,9.8,mat='accent')
def stage6(s):
# Stage 6: three-story stepped massing + window rhythm every elevation, SE arcade legible
    for seg in (((8,-14),(-24,-14)),((23,18),(23,-14)),((-24,19),(8,19)),((-24,-14),(-24,19)),((8,18),(23,18))):
        for t in (0.1,0.26,0.42,0.58,0.74,0.9):
            for h0,h1 in ((0.95,3.2),(4.15,6.4),(7.35,9.7)): s.win(seg,t,1.4,h0,h1)
    for a,b,c,d,h in ((-24,8,-14,19,10.2),(8,23,-14,18,8.6),(-24,-8,6,19.6,6.8)):
        s.band(a,b,c,d,h-0.45,h+0.2,mat='wall',off=0.19)  # stepped parapets at three heights
    for u in range(9,24,2): s.column(u,-15.8,6.3,8.6,0.2,mat='accent')  # SE arcade columns
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(((23,-14),(8,-14)),t,1.5,6.45,8.45,'arch')  # arcade arches
    s.win(((19.5,-15.68),(11.5,-15.68)),0.5,3.8,0.05,6.9,'arch')  # mission entry at scale
    for u in range(-21,8,3): s.box(u-0.17,u+0.17,-15.2,-13.7,9.4,9.78,mat='accent')  # vigas
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.2m/total 10.7m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
