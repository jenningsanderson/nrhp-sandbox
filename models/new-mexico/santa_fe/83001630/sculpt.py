#!/usr/bin/env python3
"""Laboratory of Anthropology (83001630), 708 Camino Lejo, Santa Fe.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1930-31 John Gaw Meem Laboratory of Anthropology, Spanish-Pueblo Revival; central entrance lobby, three galleries + tall two-story lounge/library wing with sculptural buttresses and apse-like rear buttress, L-shaped office wing subdivided in three parts with differing parapet heights/fenestration/projecting vigas, portal before galleries, irregular small office windows, adobe masses. Photos: long stepped adobe elevations, portal columns, buttressed lounge wing.
MATCH: named (Museum of Indian Arts and Culture Laboratory of Anthropology) score 105 point-in, 1322m2; outline is a bent/L complex (fill 0.36 of bbox), modelled as lounge/gallery/office wings following outline arms, not bbox slab. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 30.8deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83001630'; NAME='Laboratory of Anthropology'; GERS='c732883d-0257-4652-a68f-811dbd3787cb'
ANG=30.8; EAVE=5.6; TOTAL=7.4
WALL=[0.76, 0.62, 0.47, 1]; ROOF=[0.62, 0.50, 0.38, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='stucco'
ANCHOR=(-105.92512405,35.66413354)
FOOTPRINTS=[
 {'gersId': 'c732883d-0257-4652-a68f-811dbd3787cb', 'version': 2, 'outline': [[-105.9251151, 35.6639128], [-105.9251569, 35.6638925], [-105.9251143, 35.6638348], [-105.9250848, 35.6638492], [-105.9250795, 35.663842], [-105.9250717, 35.6638457], [-105.9250545, 35.6638224], [-105.924997, 35.6638504], [-105.9250151, 35.663875], [-105.9250077, 35.6638786], [-105.9250117, 35.663884], [-105.9249996, 35.6638899], [-105.9251157, 35.664048], [-105.9250789, 35.6640658], [-105.9252417, 35.6642875], [-105.9251477, 35.6643331], [-105.9251296, 35.6643085], [-105.9249803, 35.664381], [-105.9249927, 35.6643979], [-105.9249422, 35.6644225], [-105.9249175, 35.6643889], [-105.9248434, 35.664425], [-105.9249488, 35.664568], [-105.9252232, 35.6644344], [-105.9253073, 35.6643935], [-105.9253178, 35.6644078], [-105.9254205, 35.6643578], [-105.9253956, 35.664324], [-105.9254126, 35.6643157], [-105.9253116, 35.6641791], [-105.9253018, 35.6641839], [-105.9251778, 35.6640163], [-105.9251879, 35.6640114], [-105.9251151, 35.6639128]]},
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

PTS=footprint_from_wkb('010300000001000000220000004ae2f615357b5ac0a9b23918fbd44140cd4a49c5357b5ac0a4c7ef6dfad44140f7e39b12357b5ac02df9e989f8d44140b581e096347b5ac0e6bcb502f9d44140cdaca580347b5ac00adb4fc6f8d44140217dee5f347b5ac08d8b59e5f8d441402121ca17347b5ac0162de521f8d441407bf99d26337b5ac0e0b7c60cf9d4414098b38872337b5ac0e5d022dbf9d4414015037f53337b5ac0d3c155f9f9d44140b6fa4564337b5ac0392ba226fad441400ab48531337b5ac086522058fad4414009217b18357b5ac0b37c5d86ffd441400f6e217e347b5ac030b2ae1b00d541404f99f628377b5ac020d26f5f07d541400edeb29e357b5ac03d13f5dd08d54140f123c852357b5ac037fa980f08d541406f7c92e0327b5ac0b98ac56f0ad541407be29414337b5ac0fa038afd0ad541402eecc440327b5ac0001de6cb0bd54140e17f2bd9317b5ac0a7a90ab20ad54140f93a5fa2307b5ac089d2dee00bd541405d9e735c327b5ac0ecfb709010d5414008605edb367b5ac02f2bb92f0cd5414001101c3c387b5ac06616a1d80ad54140075a2668387b5ac0891a96500bd5414012a3e7163a7b5ac0d7eb27ad09d54140307777ae397b5ac055f99e9108d541409b13c5f5397b5ac014dcfe4b08d541400127254e387b5ac0e6971cd203d54140847b0a25387b5ac0ce8360fa03d541400e7ff21c367b5ac06641727cfed44140ea494f47367b5ac0e9955753fed441404ae2f615357b5ac0a9b23918fbd44140',-105.92512405,35.66413354)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-16,-4,-32,-9,0,5.2)
    flat_cap(s,-16,-4,-32,-9,5.08,5.34,mat='roof')  # flat roof/parapet cap
    s.walls(-12,9,-9,20,0,6.2)
    flat_cap(s,-12,9,-9,20,6.08,6.34,mat='roof')  # flat roof/parapet cap
    s.walls(9,38,14,33,0,7.4)
    flat_cap(s,9,38,14,33,7.28,7.54,mat='roof')  # flat roof/parapet cap
    s.walls(-12,0,20,35,0,5.6)
    flat_cap(s,-12,0,20,35,5.48,5.74,mat='roof')  # flat roof/parapet cap
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.2, 0.4, 0.6, 0.8): s.win(((-12, -9), (-12, 20)),t,1.0,1.1,3.0,'rect')
    for t in (0.3, 0.55, 0.8): s.win(((-12, -9), (-12, 20)),t,1.0,3.9,5.6,'rect')
    for t in (0.15, 0.35, 0.55, 0.75, 0.9): s.win(((38, 14), (9, 14)),t,1.15,1.1,3.4,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((38, 14), (9, 14)),t,1.15,4.2,6.6,'rect')
    for t in (0.25, 0.5, 0.75): s.win(((-16, -32), (-16, -9)),t,0.9,1.0,2.7,'rect')
    for t in (0.3, 0.6): s.win(((-12, 35), (0, 35)),t,0.95,1.0,2.8,'rect')
    for t in (0.5,): s.win(((-12, -9), (-12, 20)),t,1.7,0.15,3.1,'door')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    for v in range(-6,19,4): s.column(-13.8,v,0,3.2,0.15,mat='trim')  # gallery portal
    flat_cap(s,-14.6,-12,-8,20,3.2,3.5,mat='trim')  # portal roof
    pass  # stage5 stepped buttresses below
    for u in range(12,37,5): s.box(u-0.13,u+0.13,13.3,14.1,6.6,6.86,mat='accent')  # vigas
def stage5(s):
# Stage 5: sculptural stepped buttresses + apse, gallery portal, stepped parapets
    for u in (13,20,27,34):
        s.box(u-1.1,u+1.1,11.2,14.2,0,2.4,mat='wall'); s.box(u-0.85,u+0.85,11.9,14.2,2.4,4.6,mat='wall'); s.box(u-0.6,u+0.6,12.6,14.2,4.6,6.8,mat='wall')
    s.cyl(38,23.5,3.2,0,6.6,mat='wall',seg=12)  # apse-like rear buttress
    for v in range(-6,19,3):
        s.column(-14.2,v,0,3.2,0.2,mat='accent'); s.box(-14.7,-13.7,v-0.16,v+0.16,2.75,3.2,mat='accent')
    flat_cap(s,-15,-11.8,-9,20.5,3.2,3.55,mat='trim')
    for a,b,c,d,h in ((-16,-4,-32,-9,5.2),(-12,9,-9,20,6.2),(9,38,14,33,7.4),(-12,0,20,35,5.6)):
        s.band(a,b,c,d,h-0.4,h+0.16,mat='wall',off=0.16)
    for t,w,h0,h1 in ((0.14,0.8,1.2,2.6),(0.3,1.3,3.9,5.7),(0.48,0.75,1.4,2.8),(0.66,1.2,4.1,5.8),(0.84,0.85,1.1,2.5)):
        s.win(((-12,-9),(-12,20)),t,w,h0,h1)
    for u in range(12,37,4): s.box(u-0.17,u+0.17,13.1,14.3,6.55,6.9,mat='accent')
def stage6(s):
# Stage 6: fenestration + vigas on every wing, gallery portal, lounge tall windows
    for t in (0.1,0.24,0.38,0.52,0.66,0.8,0.92):
        s.win(((-12,-9),(-12,20)),t,1.35,0.95,3.3); s.win(((-12,-9),(-12,20)),t,1.25,3.95,5.85)
    s.win(((-12,-9),(-12,20)),0.45,2.0,0.05,3.4,'door')  # entrance lobby
    for u in (16.5,23.5,30.5):  # tall lounge windows between buttresses
        s.win(((u+2.2,14),(u-2.2,14)),0.5,1.7,1.0,5.9)
    for seg in (((38,33),(9,33)),((38,14),(38,33)),((-16,-32),(-16,-9)),((-16,-32),(-4,-32)),((-12,35),(0,35)),((0,35),(0,20))):
        for t in (0.2,0.45,0.7,0.9): s.win(seg,t,1.2,1.0,3.1)
    for v in range(-7,20,3): s.box(-12.9,-11.8,v-0.16,v+0.16,5.65,6.0,mat='accent')  # office vigas
    for u in range(11,38,3): s.box(u-0.16,u+0.16,13.1,14.3,6.8,7.15,mat='accent')  # lounge vigas
    for v in range(-30,-9,4): s.box(-16.9,-15.8,v-0.15,v+0.15,4.7,5.02,mat='accent')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/total 7.4m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
