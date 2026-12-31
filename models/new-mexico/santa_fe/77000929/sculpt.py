#!/usr/bin/env python3
"""Hayt--Wientge House (77000929), 620 Paseo de la Cuma, Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1882 Hayt-Wientge House, two-story hand-molded brick Victorian, one of two Santa Fe houses retaining mansard roof; arched double-hung first-floor windows and arched front doors, second-floor windows in gabled dormers, originally near-square main block + one-story NW kitchen + small SW porch, 1899 one-story flat-roof brick NE addition, 1920s west porch extension and adobe workshop incorporated, bay window plastered 1950s, reddish-brown asphalt mansard shingles. Photos: mansard with dormers, arched bay, columned porch, stone terrace.
MATCH: named 'Hayt-Wientge Mansion' score 46.2 dist 12.3m 222m2; long outline (29.2x10.1m) includes additions/workshop, main mansard block modelled at south end with flat additions north. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 78.4deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='77000929'; NAME='Hayt--Wientge House'; GERS='a9884863-c317-4b5f-822b-97a76e68e486'
ANG=78.4; EAVE=4.2; TOTAL=8.2
WALL=[0.58, 0.30, 0.22, 1]; ROOF=[0.42, 0.3, 0.24, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='brick'
ANCHOR=(-105.93996893,35.69435321)
FOOTPRINTS=[
 {'gersId': 'a9884863-c317-4b5f-822b-97a76e68e486', 'version': 2, 'outline': [[-105.9399864, 35.6942377], [-105.9399542, 35.6942349], [-105.9399391, 35.6942488], [-105.9399198, 35.694326], [-105.9398788, 35.6944892], [-105.9399464, 35.6945004], [-105.9399515, 35.6944799], [-105.9399937, 35.6944869], [-105.9400021, 35.6944535], [-105.9399769, 35.6944493], [-105.9400042, 35.6943402], [-105.9400189, 35.6942815], [-105.9399853, 35.6942759], [-105.9399902, 35.6942563], [-105.9399864, 35.6942377]]},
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

PTS=footprint_from_wkb('0103000000010000000f000000d3abb7bc287c5ac03c93ecc7dcd84140392fa935287c5ac0f49e6fb0dcd84140d4ae53f6277c5ac0c4a40925ddd84140397760a5277c5ac09961a3acdfd841400a0d69f9267c5ac06db6a805e5d841408cfff114287c5ac08b879c63e5d84140e014562a287c5ac05b1da5b7e4d841408cfc55db287c5ac00e805df2e4d84140f76a91fe287c5ac0df8b2fdae3d84140b61fdf94287c5ac0741df4b6e3d8414092466007297c5ac028a6c123e0d84140cd470845297c5ac0e25b5837ded84140218e1ab8287c5ac053735e08ded84140dfe3a7cc287c5ac05fc5f363ddd84140d3abb7bc287c5ac03c93ecc7dcd84140',-105.93996893,35.69435321)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-12,-1,-5,3,0,4.2)
    hip_cap(s,-12,-1,-5,3,4.2,6.7,1.15,over=0.35)  # mansard lower (steep)
    s.walls(-10.9,-2.1,-3.9,1.9,6.55,6.85)
    hip_cap(s,-10.9,-2.1,-3.9,1.9,6.85,8.2,2.2,over=0.2)  # mansard upper (shallow)
    s.walls(-1,10,-5,2.8,0,2.7)  # flat addition demoted
    flat_cap(s,-1,10,-5,2.8,2.58,2.84,mat='roof')  # flat roof/parapet cap
    s.walls(10,15,-5,1.3,0,2.5)  # workshop addition demoted/shortened
    flat_cap(s,10,15,-5,1.3,2.38,2.64,mat='roof')  # flat roof/parapet cap
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.3, 0.55, 0.8): s.win(((-12, -5), (-12, 3)),t,1.05,0.9,3.0,'arch')
    for t in (0.35, 0.65): s.win(((-1, -5), (-12, -5)),t,1.05,0.9,3.0,'arch')
    for t in (0.5,): s.win(((-12, -5), (-12, 3)),t,1.4,0.15,3.0,'door')
    for t in (0.25, 0.55, 0.85): s.win(((-1, -5), (-1, 2.8)),t,1.1,0.9,2.6,'rect')
    for t in (0.3, 0.65): s.win(((10, 2.8), (10, -5)),t,1.0,0.9,2.5,'rect')
    for t in (0.5,): s.win(((10, -5), (10, 1.3)),t,1.0,0.9,2.4,'rect')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    s.dormer(-9,-5,'S',4.6,w=1.1,h=1.7,depth=1.4); s.dormer(-4,-5,'S',4.6,w=1.1,h=1.7,depth=1.4)
    s.dormer(-12,-1,'W',4.6,w=1.1,h=1.7,depth=1.4)
    for v in (-4,-1,2): s.column(-13.4,v,0,3.4,0.13,mat='trim')  # porch columns
    flat_cap(s,-14,-12,-5.4,3.4,3.4,3.65,mat='trim')  # porch roof
    s.chimney(-6,-1,7.6,9.0,0.65)
def stage5(s):
# Stage 5: arched bay, porch at scale, arched openings (mansard rebuilt in massing)
    s.prism([(-12,-3.2),(-13.5,-2.2),(-13.5,0.6),(-12,1.6)],0,3.9,mat='wall',cap='roof')
    s.win(((-13.5,-2.2),(-13.5,0.6)),0.5,1.4,0.9,3.3,'arch')
    s.win(((-12,-3.2),(-13.5,-2.2)),0.5,0.95,0.9,3.3,'arch'); s.win(((-13.5,0.6),(-12,1.6)),0.5,0.95,0.9,3.3,'arch')
    for v in (-4.5,-1,2.5): s.column(-14.6,v,0,3.4,0.19,mat='trim')
    flat_cap(s,-15,-11.9,-5.6,3.6,3.4,3.72,mat='trim'); s.brackets(((-15,-5.6),(-15,3.6)),3.4,n=9)
    for t in (0.25,0.55,0.85): s.win(((-1,-5),(-12,-5)),t,1.25,0.85,3.2,'arch')
    s.band(-12,-1,-5,3,3.85,4.25,mat='trim',off=0.14)
def stage6(s):
# Stage 6: hand-moulded brick via baseColorFactor+brick texture; additions demoted, arches at scale
    for t in (0.22,0.5,0.78):
        s.win(((-12,-5),(-12,3)),t,1.35,0.75,3.35,'arch'); s.win(((-1,-5),(-12,-5)),t,1.35,0.75,3.35,'arch')
        s.win(((-1,3),(-12,3)),t,1.25,0.85,3.1,'arch')
    s.dormer(-9,3,'N',4.6,w=1.15,h=1.7,depth=1.4); s.dormer(-4,3,'N',4.6,w=1.15,h=1.7,depth=1.4)
    s.dormer(-1,-1,'E',4.6,w=1.15,h=1.7,depth=1.4)
    for seg in (((-1,-5),(10,-5)),((10,2.8),(-1,2.8)),((10,-5),(15,-5))):
        for t in (0.2,0.45,0.7,0.9): s.win(seg,t,1.25,0.7,2.35)
    s.band(-1,10,-5,2.8,2.42,2.82,mat='wall',off=0.13); s.band(10,15,-5,1.3,2.22,2.62,mat='wall',off=0.13)
    s.chimney(-9,0,7.4,8.9,0.7,mat='wall')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m/total 8.2m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
