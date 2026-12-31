#!/usr/bin/env python3
"""Robles Ranch House (04001157), 16130 W. Ajo Hwy, Robles Junction.
Evidence: Robles Ranch House, Sonoran Revival: flat white plain-stuccoed parapet walls of varying height, concrete-brick/terra-cotta parapet caps, flat roofs, scuppers/conductor heads, projecting burnt-adobe arched entry with belt courses, angled masonry buttresses at west front corner, open framed porch east with red Mission-tile roof, irregular steel-casement windows painted turquoise (six original on south facade). Section 7 read; Photos PDF not digitized (1.9KB stub), text-only.
MATCH: score 57.0, dist 0.1m, area 607.4m2, name 'Robles Ranch Community Center'; footprint bbox 48x23m includes east restroom addition/breezeway, modelled ranch house shrunk to 42x16m centred. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 42m at 0deg, v depth 16m; openings on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04001157"; NAME='Robles Ranch House'; GERS="31e6160c-89fc-45f5-a0c1-fe8f5d21dbdd"
ANG=0; EAVE=4.2; TOTAL=5.25; W=42; D=16
WALL=[0.95, 0.92, 0.85, 1]; ROOF=[0.62, 0.34, 0.24, 1]; ACCENT=[0.09, 0.36, 0.38, 1]; TEXTURE="stucco"
ANCHOR=(-111.30992557,32.07938455)
FOOTPRINTS=[
 {'gersId': '31e6160c-89fc-45f5-a0c1-fe8f5d21dbdd', 'version': 2, 'outline': [[-111.3097262, 32.0793555], [-111.3097399, 32.0794362], [-111.3098092, 32.0794277], [-111.3098116, 32.0794422], [-111.3098609, 32.0794362], [-111.3098639, 32.0794539], [-111.3099178, 32.0794473], [-111.3099239, 32.0794812], [-111.310012, 32.0794699], [-111.3100727, 32.0794771], [-111.3100807, 32.079429], [-111.3102008, 32.0794418], [-111.3102034, 32.0794242], [-111.3102304, 32.0794271], [-111.3102397, 32.0793642], [-111.3099519, 32.0793335], [-111.309951, 32.0793282], [-111.3099274, 32.079331], [-111.309918, 32.0792756], [-111.3098363, 32.0792855], [-111.3098426, 32.0793232], [-111.3098193, 32.079326], [-111.3098129, 32.0792883], [-111.3097884, 32.0792913], [-111.3097978, 32.0793468], [-111.3097262, 32.0793555]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001a000000b8edd68dd2d35bc0fda02e52280a40400b314dc7d2d35bc02c8f24f72a0a4040ff7ff7e9d3d35bc0c0f2d6af2a0a4040f97a08f4d3d35bc00e7679292b0a4040c9f3cfc2d4d35bc02c8f24f72a0a4040812d65cfd4d35bc013059f8b2b0a4040b0dc77b1d5d35bc0b4a041542b0a4040ecaf0dcbd5d35bc0cb52a1702c0a40408657923cd7d35bc019c2d6112c0a40407a782a3bd8d35bc0f5a33c4e2c0a4040bb67b85cd8d35bc04fadbeba2a0a40405bcc7454dad35bc0ba771e262b0a4040ea865c5fdad35bc067c17a922a0a4040668e9bd0dad35bc04375ceaa2a0a4040ef5a9df7dad35bc092bc299b280a404051757e40d6d35bc015fda199270a40403317b83cd6d35bc045532c6d270a404099c8bbd9d5d35bc08d47a984270a4040459c4eb2d5d35bc076afeeb3250a404046e7a15bd4d35bc004c6fa06260a4040167a0e76d4d35bc033e83a43270a4040db4a5414d4d35bc07bdcb75a270a404040587cf9d3d35bc04cba771e260a404088abb992d3d35bc0bd2da237260a4040dbd726bad3d35bc069853309280a4040b8edd68dd2d35bc0fda02e52280a4040",-111.30992557,32.07938455)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))

def pwalls(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized walls (~3.5m panels) so openings render legibly, no shard quads
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1,mat=mat); s.seg((b,v0),(a,v0),h0,h1,mat=mat)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1,mat=mat); s.seg((u0,b),(u0,a),h0,h1,mat=mat)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.2)
    # Stage 5 fix: white parapet walls of VARYING height with pale asphalt
    # (trim) flat roof inset behind them, terra-cotta caps, burnt-adobe
    # arched entry on the south-facing entry facade, turquoise-dark
    # casements, open porch on south facade toward east end, tapered
    # stepped west buttresses. Documented 160x35ft: modelled 37x11m.
    pwalls(s,-21,16,-5.5,5.5,0,EAVE)
    for i in range(7):
        s.box(-20.5+i*36/7,-20.5+(i+1)*36/7,-5,5,EAVE-0.05,EAVE+0.09,mat='trim')
    heights=[4.55,4.95,4.65,5.15,4.7,4.9,4.6]
    for i,h in enumerate(heights):
        u0=-21+i*37/7; u1=-21+(i+1)*37/7
        for v in (-5.5,5.5):
            s.box(u0,u1,v-0.22,v+0.22,EAVE,h,mat='wall')
            s.box(u0,u1,v-0.30,v+0.30,h,h+0.14,mat='roof')
    for v0,v1,h in [(-5.5,0,4.8),(0,5.5,4.6)]:
        s.box(-21.22,-20.78,v0,v1,EAVE,h,mat='wall'); s.box(-21.3,-20.7,v0,v1,h,h+0.14,mat='roof')
    pwalls(s,-4.5,-0.5,-7.2,-5.5,0,4.75,mat='roof')  # burnt-adobe entry, south
    s.box(-4.75,-0.25,-7.45,-5.5,4.75,5.0,mat='trim')
    for h in (1.6,3.2): s.box(-4.62,-0.38,-7.32,-7.12,h,h+0.18,mat='trim')
    s.win(((-0.5,-7.2),(-4.5,-7.2)),0.5,1.8,0.15,3.7,'arch')
    SF=((-21,-5.5),(16,-5.5)); SB=((16,5.5),(-21,5.5))
    for t in (0.07,0.17,0.33,0.58,0.72,0.88):  # six south turquoise casements
        s.win(SF,t,1.5,1.1,3.1); s.win(SB,t,1.5,1.1,3.1)
    # open framed porch, south facade toward east end, tile shed roof
    s.roof_shed_v(9.5,16.5,-8.8,-5.5,3.15,3.95,over=0.2)
    for u in (10,13,16): s.column(u,-8.45,0,3.2,0.14)
    s.box(9.5,16.5,-8.8,-5.5,0,0.28,mat='trim')
    for v in (-3.5,3.5):
        for k in range(3):
            d=1.7-k*0.45; hh=1.25+k*1.05
            s.prism([(-21-d,v-0.95+k*0.18),(-20.9,v-0.42),(-20.9,v+0.42),(-21-d,v+0.95-k*0.18)],
                    0,hh,mat='wall',cap='roof')
    for u in range(-18,16,8):
        s.box(u-0.16,u+0.16,-6.25,-5.3,3.55,3.9,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 4.8m from nomination stories/dimensions and photo/text proportion; Overture height 3.8003077507019043 not used as sole source.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
