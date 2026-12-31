#!/usr/bin/env python3
"""Digneo-Valdes House (78001827), 1231 Paseo de Peralta, Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1889 Digneo-Valdes House, 1.5-story hand-moulded brick on sandstone foundation, cross-gabled red composition roof, corbeled brick chimneys, large bay window, Eastlake porch, semi-circular louvered windows under eaves, colored-glass corner panes, sandstone lintels, south additions c.1900 and c.1920, basement office addition. Photos: front gable with bay, ornate porch columns/arches, side gable with semicircular vent, brick side elevation.
MATCH: REASSIGNED to exact-name 'Digneo-Valdes House' candidate (score 43.6 dist 21.4m 232m2); nearer top candidate is the distinct 'Digneo-Moore House' (154m2) rejected despite NRHP point proximity. Long outline includes south additions. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 82.8deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='78001827'; NAME='Digneo-Valdes House'; GERS='329413e1-a6c2-45ee-8aac-996b3983b8cb'
ANG=82.8; EAVE=3.8; TOTAL=6.4
WALL=[0.55, 0.28, 0.20, 1]; ROOF=[0.45, 0.22, 0.18, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='brick'
ANCHOR=(-105.93973289,35.68132993)
FOOTPRINTS=[
 {'gersId': '329413e1-a6c2-45ee-8aac-996b3983b8cb', 'version': 3, 'outline': [[-105.9396975, 35.6813935], [-105.9397528, 35.6813991], [-105.9397587, 35.6813608], [-105.9397751, 35.6813625], [-105.9397839, 35.6813059], [-105.9397685, 35.6813044], [-105.9397876, 35.6811813], [-105.9396863, 35.6811709], [-105.9396544, 35.6813763], [-105.9396995, 35.681381], [-105.9396975, 35.6813935]]},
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

PTS=footprint_from_wkb('0103000000010000000b00000082a8fb00247c5ac07e1af7e637d74140c394ede8247c5ac00d03f11538d741406aa8ac01257c5ac06163a8d436d7414017067646257c5ac0431cebe236d74140abf35e6b257c5ac032891f0835d74140e753c72a257c5ac07a4f8afb34d74140edcbe37a257c5ac0c912e7f230d74140f4bf01d2237c5ac0523ea99b30d74140b862354c237c5ac07e62ae5637d7414053245f09247c5ac0d28e1b7e37d7414082a8fb00247c5ac07e1af7e637d74140',-105.93973289,35.68132993)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-4,7,-6.4,4.2,0,3.8)
    s.roof_gable(-4,7,-6.4,4.2,3.8,6.4,axis='u',over=0.3)
    s.walls(-17,-4,-6.4,2.8,0,3.0)  # south additions demoted
    s.roof_gable(-17,-4,-6.4,2.8,3.0,4.6,axis='u',over=0.3)
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.3, 0.6): s.win(((7, 4.2), (7, -6.4)),t,1.15,0.9,2.9,'rect')
    for t in (0.45,): s.win(((7, 4.2), (7, -6.4)),t,1.5,0.8,2.9,'rect')
    for t in (0.3, 0.65): s.win(((-4, 4.2), (7, 4.2)),t,1.0,0.9,2.7,'rect')
    for t in (0.35, 0.7): s.win(((7, -6.4), (-4, -6.4)),t,1.0,0.9,2.7,'rect')
    for t in (0.25, 0.55, 0.85): s.win(((-17, 2.8), (-4, 2.8)),t,0.95,0.9,2.5,'rect')
    for t in (0.3, 0.65): s.win(((-4, -6.4), (-17, -6.4)),t,0.95,0.9,2.5,'rect')
    for t in (0.5,): s.win(((-4, 4.2), (7, 4.2)),t,1.2,0.15,2.8,'door')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    for v in (-5,-1,3): s.column(8.6,v,0,3.1,0.12,mat='trim')  # Eastlake porch columns
    flat_cap(s,7,9.2,-6.8,4.6,3.1,3.35,mat='trim')  # porch roof
    s.win(((7,-2),(7,2)),0.5,0.8,4.6,5.4,'arch')  # semicircular gable vent
    s.chimney(1,-1,5.8,7.2,0.65); s.chimney(-11,-2,4.8,6.0,0.6)
def stage5(s):
# Stage 5: front cross-gable bay + Eastlake porch arches, lintels, vents
    s.prism([(7,-3.4),(8.6,-2.4),(8.6,1.4),(7,2.4)],0,3.8,mat='wall',cap='roof')
    s.roof_gable(6.8,8.8,-3.2,2.2,3.8,5.6,axis='u',over=0.25)
    s.win(((8.6,-2.4),(8.6,1.4)),0.5,1.9,0.8,3.1); s.win(((7,-3.4),(8.6,-2.4)),0.5,1.0,0.8,3.1); s.win(((8.6,1.4),(7,2.4)),0.5,1.0,0.8,3.1)
    s.win(((8.85,-1.6),(8.85,0.6)),0.5,0.85,4.15,5.0,'arch')  # semicircular vent, front gable
    for v in (-5.5,-1,3.5):
        s.column(9.8,v,0,3.1,0.17,mat='trim'); s.box(9.45,10.15,v-0.16,v+0.16,2.6,3.1,mat='trim')
    flat_cap(s,8.4,10.3,-6.9,4.7,3.1,3.42,mat='trim'); s.brackets(((10.3,-6.9),(10.3,4.7)),3.1,n=11)
    for t in (0.28,0.72): s.win(((10.32,-6.5),(10.32,4.3)),t,2.6,1.5,3.05,'arch')
    for v in (-4.5,0.5,3.8): s.box(6.85,7.25,v-0.8,v+0.8,2.95,3.25,mat='trim')  # sandstone lintels
    s.chimney(1,-0.8,5.5,7.3,0.85,mat='wall')  # corbelled chimney seated on ridge (was floating slab)
def stage6(s):
# Stage 6: cross-gabled brick read - front gable raised, vents, regular openings, brick factor
    s.roof_gable(6.6,9.0,-3.4,2.4,3.8,6.0,axis='u',over=0.25)  # front cross-gable at full height
    s.win(((9.02,-1.7),(9.02,0.7)),0.5,0.95,4.35,5.45,'arch')  # semicircular vent, front gable
    s.win(((-4.02,-2.2),(-4.02,0.2)),0.5,0.9,4.3,5.35,'arch')
    for seg in (((7,4.2),(7,-6.4)),((-4,4.2),(7,4.2)),((7,-6.4),(-4,-6.4))):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.3,0.8,3.0)
    for seg in (((-17,2.8),(-4,2.8)),((-4,-6.4),(-17,-6.4)),((-17,-6.4),(-17,2.8))):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.15,0.75,2.6)
    s.win(((7,4.2),(7,-6.4)),0.5,1.5,0.05,2.95,'door')
    for v in (-4.5,0.5,3.8): s.box(6.8,7.3,v-0.9,v+0.9,3.0,3.32,mat='trim')  # sandstone lintels
    s.band(-4,7,-6.4,4.2,0,0.55,mat='trim',off=0.14)  # sandstone foundation
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8m/total 6.4m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
