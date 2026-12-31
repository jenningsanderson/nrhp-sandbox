#!/usr/bin/env python3
"""Fort Marcy Officer's Residence (75001168), 116 Lincoln Ave., Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Early-1870s Fort Marcy officer's residence (Edgar Lee Hewett House), 116 Lincoln Ave, Plan C twin of Bergere House; originally L-shaped cross-gabled tin roof, 3 brick chimneys, full front porch, 19 double-hung shuttered windows. 1916 Springer Spanish-Pueblo conversion: front porch removed, enclosed portal with rounded posts/corbels/protruding vigas, cross-gable retained behind raised firewall parapets, plastered chimneys, canales. Photos: sculptural two-story adobe masses, rounded parapets, small windows, enclosed portal.
MATCH: exact-name candidate score 47.7 dist 17.3m 317m2 chosen; nearer unnamed 709m2 (0.5m) and Lincoln Place 1446m2 rejected as adjacent merged/commercial footprints. Near-rectangular outline fill 0.95. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -18.9deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='75001168'; NAME="Fort Marcy Officer's Residence"; GERS='661f8ff2-d943-4f0a-8acf-536de37253a2'
ANG=-18.9; EAVE=6.6; TOTAL=7.0
WALL=[0.76, 0.62, 0.47, 1]; ROOF=[0.62, 0.50, 0.38, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-105.93887594,35.68850626)
FOOTPRINTS=[
 {'gersId': '661f8ff2-d943-4f0a-8acf-536de37253a2', 'version': 4, 'outline': [[-105.9389908, 35.6885909], [-105.9390414, 35.6884717], [-105.9388192, 35.6884095], [-105.9387877, 35.6884837], [-105.9387604, 35.6884761], [-105.9387413, 35.688521], [-105.9389908, 35.6885909]]},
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

PTS=footprint_from_wkb('01030000000100000007000000ac4fde6c187c5ac05fe921bf23d84140c3a51941197c5ac05bdc35d71fd84140d736209d157c5ac0bb6070cd1dd84140c6580119157c5ac01faadf3b20d84140ea3180a6147c5ac0f0c91efc1fd84140e4b96356147c5ac0fbcdc47421d84140ac4fde6c187c5ac05fe921bf23d84140',-105.93887594,35.68850626)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-12.5,8,-8.5,5.5,0,6.6)
    flat_cap(s,-12.5,8,-8.5,5.5,6.48,6.74,mat='roof')  # flat roof/parapet cap
    s.walls(8,11,-1,5.5,0,4.2)
    flat_cap(s,8,11,-1,5.5,4.08,4.34,mat='roof')  # flat roof/parapet cap
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.2, 0.45, 0.7, 0.88): s.win(((-12.5, 5.5), (8, 5.5)),t,1.0,1.0,2.8,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((-12.5, 5.5), (8, 5.5)),t,1.0,4.0,6.0,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((8, -8.5), (-12.5, -8.5)),t,1.0,1.0,2.8,'rect')
    for t in (0.3, 0.6): s.win(((8, -8.5), (-12.5, -8.5)),t,1.0,4.0,6.0,'rect')
    for t in (0.35, 0.65): s.win(((-12.5, -8.5), (-12.5, 5.5)),t,1.0,1.0,2.8,'rect')
    for t in (0.5,): s.win(((11, 5.5), (11, -1)),t,0.95,0.9,2.5,'rect')
    for t in (0.58,): s.win(((-12.5, 5.5), (8, 5.5)),t,1.25,0.15,2.9,'door')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    for u in range(-10,8,3): s.box(u-0.13,u+0.13,5.4,6.3,3.5,3.76,mat='accent')  # protruding vigas
    pass  # stage5 enclosed portal below
    s.chimney(-8,-2,6.4,7.8,0.7); s.chimney(4,-3,6.4,7.8,0.7)
def stage5(s):
# Stage 5: enclosed corbelled portal, cross-gable behind firewall parapets, canales
    s.walls(-4.5,3.5,5.5,7.8,0,3.5); flat_cap(s,-4.8,3.8,5.3,8.1,3.5,3.82,mat='trim')
    for t in (0.22,0.78): s.win(((3.5,7.8),(-4.5,7.8)),t,1.3,0.9,2.9,'arch')
    s.win(((3.5,7.8),(-4.5,7.8)),0.5,1.4,0.1,3.0,'door')
    for u in range(-4,4,2): s.box(u-0.16,u+0.16,7.5,8.5,3.15,3.5,mat='accent')  # corbels/vigas
    s.band(-12.5,8,-8.5,5.5,6.15,6.85,mat='wall',off=0.18); s.band(-12.5,8,-8.5,5.5,5.55,5.95,mat='wall',off=0.1)
    s.roof_gable(-10,5.5,-6,3,6.55,7.9,axis='u',over=0.15)  # retained cross-gable behind parapets
    for u in (-10,-4,2,7): s.box(u-0.14,u+0.14,5.45,6.15,5.95,6.18,mat='accent')  # canales, seated
    for t in (0.15,0.35,0.55,0.75,0.92):
        s.win(((-12.5,5.5),(8,5.5)),t,1.05,1.0,2.9); s.win(((-12.5,5.5),(8,5.5)),t,1.0,4.0,6.0)
def stage6(s):
# Stage 6: sculptural stepped rounded parapets, full enclosed portal, no blank elevations
    for u,v in ((-12.5,5.5),(8,5.5),(-12.5,-8.5),(8,-8.5)): s.cyl(u,v,0.72,0,6.7,mat='wall',seg=10)  # rounded corners
    for a,b,h in ((-12.5,-6,7.05),(-6,1,7.35),(1,8,7.05)):  # stepped parapet tiers, front
        flat_cap(s,a,b,4.9,5.75,h-0.55,h,mat='wall')
    s.walls(-10,6,5.5,7.8,0,3.5,sides='EW'); flat_cap(s,-10.3,6.3,5.3,8.1,3.5,3.82,mat='trim')  # portal widened
    for t in (0.12,0.3,0.7,0.88): s.win(((6,7.8),(-10,7.8)),t,1.45,0.75,3.0,'arch')
    s.win(((6,7.8),(-10,7.8)),0.5,1.6,0.05,3.1,'door')
    for u in range(-9,7,2): s.column(u,7.9,0,3.5,0.24,mat='wall')  # rounded portal posts
    for seg in (((-12.5,-8.5),(-12.5,5.5)),((8,-8.5),(-12.5,-8.5)),((11,-1),(11,5.5))):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.25,0.9,2.95); s.win(seg,t,1.2,3.95,6.05)
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(((-12.5,5.5),(8,5.5)),t,1.2,3.95,6.1)
        u=-12.5+20.5*t; s.box(u-0.15,u+0.15,5.35,6.35,3.55,3.85,mat='accent')  # vigas
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/total 7.0m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
