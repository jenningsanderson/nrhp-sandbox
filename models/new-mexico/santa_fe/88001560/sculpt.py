#!/usr/bin/env python3
"""School Building Number 2 (88001560), 1060 Cerrillos Rd., NMSD, Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1936 School Building Number 2, NMSD, two-story masonry/stucco Spanish Pueblo Revival, symmetrical stepped massing, flat roof rounded parapets, 6/6 double-hung windows with exposed wood lintels, entry portal with projecting vigas/round columns/corbel beams, paired doors with sidelites+transom, French doors above entry, 1955 rear addition, original somewhat I-shaped. Photo: south facade stepped masses, portal, vigas, tall entry bay.
MATCH: point-in score 90, Overture name 'Dillon Hall' (present name), 1402m2 two-story school form fits; Connor Hall (3-story, named) is separate candidate. Identity by point-in + two-story stepped form, renamed. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 38.1deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='88001560'; NAME='School Building Number 2'; GERS='c3645cd9-c09e-457f-908a-586e4cfbb422'
ANG=38.1; EAVE=7.2; TOTAL=7.7
WALL=[0.85, 0.78, 0.66, 1]; ROOF=[0.68, 0.58, 0.46, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-105.95734656,35.67649526)
FOOTPRINTS=[
 {'gersId': 'c3645cd9-c09e-457f-908a-586e4cfbb422', 'version': 3, 'outline': [[-105.9571347, 35.6764711], [-105.9571882, 35.6764368], [-105.957326, 35.6765787], [-105.9572706, 35.6766142], [-105.9572572, 35.6766227], [-105.9574134, 35.6767835], [-105.9575846, 35.6766738], [-105.9574919, 35.6765784], [-105.957539, 35.6765479], [-105.9575872, 35.6765173], [-105.9575216, 35.6764498], [-105.957456, 35.6764918], [-105.9573183, 35.6763501], [-105.957388, 35.6763054], [-105.9572677, 35.6761816], [-105.9570124, 35.6763452], [-105.9571347, 35.6764711]]},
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

PTS=footprint_from_wkb('010300000001000000110000007997e6b1417d5ac03698e19a96d641407fc74b92427d5ac0cbe7267b95d64140126745d4447d5ac0c9d57e219ad64140071be8eb437d5ac02e814a4b9bd6414013f7b3b3437d5ac0991d98929bd641402370da42467d5ac0787c7bd7a0d64140cf09eb10497d5ac0b087403f9dd64140d52b1b8c477d5ac00a97fa1e9ad641404069a851487d5ac0b856201f99d641405ec4d21b497d5ac0d0566f1e98d64140ac4dad08487d5ac0603134e895d64140f9d687f5467d5ac08f81864897d641403097f9b3447d5ac0bb12dca392d641404d6551d8457d5ac0d98de32c91d641401941bedf437d5ac01714611e8dd6414074f7efb03f7d5ac03e67c17a92d641407997e6b1417d5ac03698e19a96d64140',-105.95734656,35.67649526)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-15,14,-31,-14,0,6.4)
    flat_cap(s,-15,14,-31,-14,6.28,6.54,mat='roof')  # flat roof/parapet cap
    s.walls(-8,13,-14,7,0,7.6)
    flat_cap(s,-8,13,-14,7,7.48,7.74,mat='roof')  # flat roof/parapet cap
    s.walls(-15,15,7,29,0,6.4)
    flat_cap(s,-15,15,7,29,6.28,6.54,mat='roof')  # flat roof/parapet cap
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.2, 0.38, 0.62, 0.8): s.win(((13, -14), (-8, -14)),t,1.25,1.0,3.0,'rect')
    for t in (0.2, 0.38, 0.62, 0.8): s.win(((13, -14), (-8, -14)),t,1.25,4.2,6.6,'rect')
    for t in (0.5,): s.win(((13, -14), (-8, -14)),t,1.9,0.15,3.2,'door')
    for t in (0.3, 0.6): s.win(((-15, -31), (-15, -14)),t,1.15,1.0,2.9,'rect')
    for t in (0.3, 0.6): s.win(((-15, -31), (-15, -14)),t,1.15,4.0,6.0,'rect')
    for t in (0.3, 0.6): s.win(((15, 29), (15, 7)),t,1.15,1.0,2.9,'rect')
    for t in (0.3, 0.6): s.win(((15, 29), (15, 7)),t,1.15,4.0,6.0,'rect')
    for t in (0.3, 0.55, 0.8): s.win(((-15, 29), (15, 29)),t,1.15,1.0,2.9,'rect')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    for u in range(-6,13,3): s.column(u,-16.2,0,3.4,0.14,mat='trim')  # entry portal columns
    flat_cap(s,-8,13,-17,-13.8,3.4,3.68,mat='trim')  # portal roof
    for u in range(-6,13,3): s.box(u-0.13,u+0.13,-14.8,-13.9,6.9,7.16,mat='accent')  # vigas
def stage5(s):
# Stage 5: symmetrical stepped south facade, entry portal/vigas, paired+Franch doors
    for a,b,c,d,h in ((-15,14,-31,-14,6.4),(-8,13,-14,7,7.6),(-15,15,7,29,6.4)):
        s.band(a,b,c,d,h-0.45,h+0.18,mat='wall',off=0.17)
    for u in range(-5,12,3):
        s.column(u,-17.0,0,3.5,0.22,mat='accent'); s.box(u-0.17,u+0.17,-17.6,-16.4,3.05,3.5,mat='accent')
    flat_cap(s,-7.5,12.5,-17.3,-16.7,3.2,3.55,mat='accent'); flat_cap(s,-8,13,-18,-13.7,3.55,3.9,mat='trim')
    for u in range(-6,13,2): s.box(u-0.16,u+0.16,-15.2,-13.8,6.85,7.2,mat='accent')  # projecting vigas
    for t in (0.14,0.3,0.7,0.86):
        s.win(((13,-14),(-8,-14)),t,1.45,1.0,3.2); s.win(((13,-14),(-8,-14)),t,1.45,4.3,6.8)
        u=13-21*t; s.box(u-0.85,u+0.85,-14.35,-13.95,3.2,3.48,mat='accent'); s.box(u-0.85,u+0.85,-14.35,-13.95,6.8,7.08,mat='accent')
    s.win(((13,-14),(-8,-14)),0.5,2.3,0.1,3.5,'door')
    for t in (0.42,0.58): s.win(((13,-14),(-8,-14)),t,0.85,0.8,3.4)
    s.win(((13,-14),(-8,-14)),0.5,2.0,4.1,6.9,'door')  # French doors above entry
def stage6(s):
# Stage 6: stepped symmetrical facade moved to exterior south face (was buried at internal seam)
    for a,b,h in ((-15,-6,6.9),(-6,4,7.5),(4,14,6.9)):  # stepped parapet tiers, south face
        flat_cap(s,a,b,-31.6,-30.7,h-0.6,h,mat='wall')
    for u in range(-5,6,2): s.column(u,-33.2,0,3.6,0.24,mat='accent')  # entry portal, exterior
    flat_cap(s,-7,7,-34,-30.8,3.6,3.95,mat='trim'); s.box(-7,7,-33.5,-32.9,3.15,3.6,mat='accent')
    for u in range(-6,7,2): s.box(u-0.17,u+0.17,-32.2,-30.7,6.7,7.05,mat='accent')  # projecting vigas
    for t in (0.1,0.24,0.76,0.9):
        s.win(((-15,-31),(14,-31)),t,1.55,0.95,3.3); s.win(((-15,-31),(14,-31)),t,1.55,4.2,6.7)
        u=-15+29*t; s.box(u-0.9,u+0.9,-31.38,-30.95,3.3,3.6,mat='accent'); s.box(u-0.9,u+0.9,-31.38,-30.95,6.7,7.0,mat='accent')
    s.win(((-15,-31),(14,-31)),0.5,2.5,0.05,3.6,'door')
    for t in (0.42,0.58): s.win(((-15,-31),(14,-31)),t,0.95,0.8,3.5)  # sidelites
    s.win(((-15,-31),(14,-31)),0.5,2.2,4.1,6.9,'door')  # French doors above entry
    for seg in (((-15,-31),(-15,-14)),((14,-14),(14,-31)),((-15,7),(-15,29)),((15,29),(15,7)),((-15,29),(15,29)),((-8,-14),(-8,7)),((13,7),(13,-14))):
        for t in (0.2,0.45,0.7,0.9):
            s.win(seg,t,1.4,0.95,3.2); s.win(seg,t,1.4,4.15,6.55)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/total 7.7m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
