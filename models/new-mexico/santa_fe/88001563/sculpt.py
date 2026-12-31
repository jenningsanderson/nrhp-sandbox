#!/usr/bin/env python3
"""Superintendent's Residence (88001563), 1060 Cerrillos Rd., NMSD, Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1906 Superintendent's Residence, NMSD, two-story masonry/stucco Spanish-Pueblo Revival, flat roof rounded parapets, recessed metal casements with exposed wood lintels, main entrance porch round wood columns/corbels, small wood balcony SE side, vigas through walls between stories, rear addition, original L-shaped. Photo: south facade, portal, balcony, stepped parapet.
MATCH: exact-name score 58 dist 7.0m 306m2; near-rectangular outline 20.8x15.4m fits residence+addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -10.9deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='88001563'; NAME="Superintendent's Residence"; GERS='96258210-c22c-49cf-ab69-8a42ff24bb6a'
ANG=-10.9; EAVE=6.6; TOTAL=7.1
WALL=[0.85, 0.78, 0.66, 1]; ROOF=[0.68, 0.58, 0.46, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-105.95531809,35.67720597)
FOOTPRINTS=[
 {'gersId': '96258210-c22c-49cf-ab69-8a42ff24bb6a', 'version': 2, 'outline': [[-105.9552107, 35.6772715], [-105.9554362, 35.6773071], [-105.9554661, 35.677182], [-105.9553642, 35.6771658], [-105.9553671, 35.6771539], [-105.9553363, 35.677149], [-105.9553341, 35.6771581], [-105.9552414, 35.6771435], [-105.9552141, 35.6772573], [-105.9552107, 35.6772715]]},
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

PTS=footprint_from_wkb('0103000000010000000a00000083520f2c227d5ac0a6811fd5b0d64140871ae0dd257d5ac09fecc1ffb1d64140f2fb485b267d5ac04eb857e6add641403bb1e2af247d5ac01e7c725eadd64140298b0cbc247d5ac0ef6d9ffaacd64140a04bdd3a247d5ac072c284d1acd641403b10a331247d5ac05adcda1dadd641404232d3ac227d5ac0789961a3acd64140660b523a227d5ac0173d015eb0d6414083520f2c227d5ac0a6811fd5b0d64140',-105.95531809,35.67720597)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-12.5,8,0,9,0,6.6)  # L-plan back wing
    flat_cap(s,-12.5,8,0,9,6.48,6.74)
    s.walls(-3,8,-6,0,0,6.0)  # L-plan front wing (SW court left open)
    flat_cap(s,-3,8,-6,0,5.88,6.14)
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.2, 0.42, 0.68, 0.88): s.win(((8, -6), (-12.5, -6)),t,1.05,1.0,2.8,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((8, -6), (-12.5, -6)),t,1.05,4.0,6.0,'rect')
    for t in (0.55,): s.win(((8, -6), (-12.5, -6)),t,1.25,0.15,2.9,'door')
    for t in (0.35, 0.65): s.win(((8, 9), (8, -6)),t,1.0,1.0,2.8,'rect')
    for t in (0.5,): s.win(((8, 9), (8, -6)),t,1.0,4.0,6.0,'rect')
    for t in (0.3, 0.6): s.win(((-12.5, 9), (-3, 9)),t,1.0,1.0,2.8,'rect')
    for t in (0.4, 0.7): s.win(((-12.5, -6), (-12.5, 9)),t,1.0,1.0,2.8,'rect')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    for u in range(-2,8,3): s.column(u,-8.0,0,3.1,0.13,mat='trim')  # entrance porch columns
    flat_cap(s,-3,8.4,-8.8,-5.8,3.1,3.36,mat='trim')  # porch roof
    s.box(4,8,-8.6,-6,3.36,3.55,mat='trim'); s.rail(((4,-8.5),(8,-8.5)),3.55,4.4,n=7)  # SE balcony
    for u in range(-10,7,3): s.box(u-0.12,u+0.12,-6.7,-5.9,3.45,3.69,mat='accent')  # through vigas
def stage5(s):
# Stage 5: L-plan stepped parapets, south portal, SE balcony, casements+lintels
    s.band(-12.5,8,0,9,6.15,6.78,mat='wall',off=0.17); s.band(-3,8,-6,0,5.55,6.18,mat='wall',off=0.16)
    for u in range(-2,8,3):
        s.column(u,-8.4,0,3.1,0.19,mat='accent'); s.box(u-0.15,u+0.15,-8.9,-7.9,2.65,3.1,mat='accent')
    flat_cap(s,-3.2,8.6,-8.65,-8.15,2.8,3.12,mat='accent'); flat_cap(s,-3.4,8.8,-9.3,-5.7,3.12,3.45,mat='trim')
    s.box(3.8,8.2,-8.9,-5.9,3.45,3.68,mat='trim'); s.rail(((3.9,-8.8),(8.1,-8.8)),3.68,4.6,n=9); s.rail(((8.1,-8.8),(8.1,-6.0)),3.68,4.6,n=6)
    for t in (0.16,0.38,0.62,0.86):
        s.win(((8,-6),(-3,-6)),t,1.25,0.95,2.95); s.win(((8,-6),(-3,-6)),t,1.2,3.8,5.75)
        u=8-11*t; s.box(u-0.75,u+0.75,-6.35,-5.95,2.95,3.22,mat='accent'); s.box(u-0.75,u+0.75,-6.35,-5.95,5.75,6.02,mat='accent')
    for u in range(-11,8,3): s.box(u-0.15,u+0.15,-6.9,-5.8,3.4,3.72,mat='accent')  # through vigas
def stage6(s):
# Stage 6: L-plan legible (open SW court), stepped parapets, casements every elevation
    flat_cap(s,-12.5,-3,-6,0,0,0.12,mat='trim')  # court floor in L notch
    s.band(-12.5,8,0,9,6.2,6.82,mat='wall',off=0.2); s.band(-3,8,-6,0,5.6,6.2,mat='wall',off=0.19)
    for seg in (((8,-6),(-3,-6)),((8,9),(8,-6)),((-12.5,9),(8,9)),((-12.5,0),(-12.5,9)),((-3,-6),(-3,0)),((-12.5,0),(-3,0))):
        for t in (0.2,0.45,0.7,0.9):
            s.win(seg,t,1.3,0.9,2.95); s.win(seg,t,1.25,3.85,5.85)
    s.win(((8,-6),(-3,-6)),0.5,1.45,0.05,2.95,'door')
    for u in range(-11,8,3): s.box(u-0.16,u+0.16,-0.9,0.35,3.35,3.7,mat='accent')  # through vigas, court face
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/total 7.1m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
