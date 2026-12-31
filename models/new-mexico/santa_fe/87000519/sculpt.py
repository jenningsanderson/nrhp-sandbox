#!/usr/bin/env python3
"""Pflueger General Merchandise Store and Annex Saloon (87000519), NM 41, Lamy.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Pflueger Store (26x65.5ft) and Annex Saloon (15.7x38.5ft), Lamy, attached one-story sandstone commercial buildings, rectangular, pitched corrugated metal roofs behind false-front facades, symmetrical centered doors, bracketed Italianate cornices; store large display windows (six fixed lights each side) with transoms/kick plates, saloon smaller sash windows and rusticated ashlar alternating courses, 1953 Territorial Revival porch. Photos: false fronts with arched saloon parapet, porch across front, stone side walls.
MATCH: ASSUMPTIVE merged: score 17.8 dist 22.2m, 675m2 retail footprint is far larger than documented store+saloon (~214m2) and merges neighbouring Lamy commercial buildings; accepted only as containing footprint, documented pair modelled at its street edge. Provisional identity/footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -51.4deg from east; explicit blocks/openings below.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='87000519'; NAME='Pflueger General Merchandise Store and Annex Saloon'; GERS='af02c5ce-126b-4c18-8245-a0e06e8499ab'
ANG=-51.4; EAVE=4.6; TOTAL=6.2
WALL=[0.78, 0.66, 0.50, 1]; ROOF=[0.62, 0.63, 0.65, 1]; ACCENT=[0.12, 0.09, 0.07, 1]; TEXTURE='ashlar'
ANCHOR=(-105.88083398,35.48116331)
FOOTPRINTS=[
 {'gersId': 'af02c5ce-126b-4c18-8245-a0e06e8499ab', 'version': 2, 'outline': [[-105.8809436, 35.481179], [-105.8810354, 35.4811167], [-105.8809947, 35.4810784], [-105.8809599, 35.4810446], [-105.8809345, 35.4810612], [-105.8809105, 35.4810778], [-105.880858, 35.4811131], [-105.8808308, 35.4810863], [-105.8807987, 35.4810576], [-105.8807645, 35.4810783], [-105.8807342, 35.4810967], [-105.8807209, 35.4811049], [-105.8807128, 35.4810961], [-105.880704, 35.4810874], [-105.880672, 35.4811074], [-105.8806834, 35.4811193], [-105.8806971, 35.4811337], [-105.8807087, 35.4811271], [-105.8807438, 35.4811647], [-105.8807205, 35.4811789], [-105.8807118, 35.4811851], [-105.880672, 35.4812108], [-105.8808431, 35.4813867], [-105.880857, 35.4813779], [-105.8808944, 35.4813542], [-105.8809718, 35.4813039], [-105.8809268, 35.481258], [-105.8809107, 35.4812415], [-105.880941, 35.4812212], [-105.8809559, 35.4812112], [-105.8809312, 35.4811873], [-105.8809436, 35.481179]]},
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

PTS=footprint_from_wkb('01030000000100000020000000b6e7436161785ac0d042024697bd414092674de262785ac09c07663b95bd4140c21c983762785ac0f0671dfa93bd414098e5a1a561785ac06d7594de92bd4140c2da183b61785ac0f0afd46993bd4140fe0c6fd660785ac073ea14f593bd4140e19a3bfa5f785ac0ae16331d95bd4140cfd325885f785ac0de86623c94bd4140ffb682015f785ac002bfa14b93bd414094be10725e785ac05ba846f993bd4140005efaf25d785ac0555ba09394bd4140d69931bb5d785ac001b969d894bd4140ca4a38995d785ac0d8dd978e94bd4140355d4f745d785ac043c29c4594bd414030a017ee5c785ac08a6e62ed94bd41405348e81d5d785ac0ba7c355195bd4140a78b5e575d785ac0724001ca95bd41405ff305885d785ac013dca39295bd4140e8493e1b5e785ac0ad3e0dce96bd4140ac1a84b95d785ac03c832b4597bd4140e28c06955d785ac047e92d7997bd414030a017ee5c785ac0b23dc45098bd414011dabcbb5f785ac05c9d52149ebd4140f9dc09f65f785ac032c280ca9dbd4140b1cee79260785ac06865b1039dbd4140b06c8bd761785ac0f8f7be5d9bbd4140e00acd1a61785ac01c78b5dc99bd414093cc45d760785ac02ffd4b5299bd4140282d5c5661785ac0291202a898bd4140f8edda9461785ac0053c1f5498bd4140ab81412d61785ac01260a28b97bd4140b6e7436161785ac0d042024697bd4140',-105.88083398,35.48116331)
T,_th=uv_transform(ANG)
def massing(s):
    # Stage 1: footprint lock + massing (explicit blocks in footprint frame)
    s.walls(-19,-7,-1,14.8,0,4.6)
    gable_v_cap(s,-19,-7,-1,14.8,4.6,5.2,axis='v',over=0.3)  # pitched roof behind false front, lowered
    s.walls(-7,1,-1,10,0,4.2)
    gable_v_cap(s,-7,1,-1,10,4.2,4.7,axis='v',over=0.3)
def openings(s):
    # Stage 2: openings/features (bay rhythm from Section 7/photos)
    for t in (0.22, 0.78): s.win(((-7, -1), (-19, -1)),t,3.4,0.7,3.4,'rect')
    for t in (0.5,): s.win(((-7, -1), (-19, -1)),t,1.7,0.15,3.4,'door')
    for t in (0.25, 0.75): s.win(((1, -1), (-7, -1)),t,1.15,1.0,3.1,'rect')
    for t in (0.5,): s.win(((1, -1), (-7, -1)),t,1.2,0.15,3.1,'door')
    for t in (0.3, 0.6): s.win(((-19, -1), (-19, 14.8)),t,1.0,1.1,3.0,'rect')
    for t in (0.4, 0.7): s.win(((1, 10), (1, -1)),t,0.95,1.1,2.9,'rect')
def refinement(s):
    # Stage 3: materials/refinement (portal/vigas/chimneys/towers as documented)
    flat_cap(s,-19.4,-6.6,-1.6,-0.85,4.6,5.9,mat='wall')  # store false front (thin parapet)
    flat_cap(s,-7.4,1.4,-1.6,-0.85,4.2,5.2,mat='wall')  # saloon false front
    flat_cap(s,-6.2,-0.8,-1.6,-0.85,5.2,5.75,mat='wall')  # arched saloon parapet step
    for u in range(-18,1,4): s.column(u,-3.4,0,3.2,0.11,mat='trim')  # 1953 porch posts
    flat_cap(s,-19.4,1.4,-4.2,-0.8,3.2,3.45,mat='trim')  # porch roof
    s.band(-19,-7,-1,14.8,4.25,4.6,mat='trim',off=0.08)  # bracketed cornice band
def stage5(s):
# Stage 5: false fronts as thin parapets, bracketed cornices, display windows/transoms
    s.brackets(((-19.4,-1.7),(-6.6,-1.7)),5.55,n=12); s.brackets(((-7.4,-1.7),(1.4,-1.7)),4.9,n=8)
    flat_cap(s,-19.5,-6.5,-1.75,-0.75,5.9,6.15,mat='trim'); flat_cap(s,-7.5,1.5,-1.75,-0.75,5.2,5.45,mat='trim')
    for t in (0.2,0.8):
        s.win(((-7,-1),(-19,-1)),t,3.8,0.6,3.2); s.win(((-7,-1),(-19,-1)),t,3.8,3.3,4.15)
    s.win(((-7,-1),(-19,-1)),0.5,1.9,0.1,3.6,'door')
    for t in (0.22,0.78): s.win(((1,-1),(-7,-1)),t,1.6,0.9,3.4,'arch')
    s.win(((1,-1),(-7,-1)),0.5,1.5,0.1,3.4,'door')
    for h in (1.2,2.4,3.6): s.seg((-7,-1.06),(1,-1.06),h,h+0.24,mat='trim',off=0.05)  # saloon rusticated courses, front only
    for u in range(-18,1,3): s.column(u,-3.8,0,3.2,0.16,mat='accent')
def stage6(s):
# Stage 6: documented pair dominant in merged footprint; false fronts, display glass, stone factor
    s.brackets(((-19.4,-1.75),(-6.6,-1.75)),5.75,n=14); s.brackets(((-7.4,-1.75),(1.4,-1.75)),5.05,n=9)
    for t in (0.2,0.8):
        s.win(((-7,-1),(-19,-1)),t,4.1,0.55,3.25); s.win(((-7,-1),(-19,-1)),t,4.1,3.35,4.3)  # display + transom
        u=-7-12*t; s.box(u-2.15,u+2.15,-1.35,-0.95,0.35,0.62,mat='accent')  # kick plates
    for t in (0.22,0.78): s.win(((1,-1),(-7,-1)),t,1.75,0.85,3.55,'arch')
    for seg in (((-19,-1),(-19,14.8)),((1,10),(1,-1)),((-19,14.8),(-7,14.8)),((-7,10),(1,10))):
        for t in (0.2,0.45,0.7,0.9): s.win(seg,t,1.25,1.0,3.2)
    flat_cap(s,-19.6,1.6,-4.4,-0.7,3.28,3.56,mat='trim')  # porch roof at scale
    for u in range(-18,2,3): s.column(u,-4.0,0,3.28,0.18,mat='accent')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.6); massing(s); openings(s); refinement(s); stage5(s); stage6(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 6.2m from nomination form + photo proportion; Overture height not relied on.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
