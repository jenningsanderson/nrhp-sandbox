#!/usr/bin/env python3
"""Hulett Farm (86003220), Wallingford, Rutland County, VT.
Evidence: Hulett Farm house c.1810: vernacular Federal wood-frame clapboard 2.5 stories, marble slab foundation, slate gable roof parallel to highway, saltbox rear extension, two interior chimneys, symmetrical 5-bay east facade, sidelighted central entrance, 12/8 upper sash, south porch.
Match: Chosen 1eb7bf30 score 22.2, dist 17.8m, area 173m2; evidence ['dist 17.8m']. Rejected neighbours: 002ed43c (0, 128m), 1c303060 (0, 94m).
Footprint problem: assumptive nearest (17.8m); farm outbuildings/barn separate, not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 3 deg
(long axis of footprint), front facade on N side. Explicit dimensions
from evidence; rounds stage-1 massing, stage-2 identity/openings, stage-3 candidate judged HELD; stage-5 fix round applied (pending independent re-judge, no self-score).Stage-5 fix (judge HELD, pending re-judge): Saltbox rear slope built as a long shed roof down the rear elevation; sidelighted central entrance surround (pilasters, entablature, narrow sidelights) on the symmetrical five-bay front with regular narrower sash and a horizontal muntin strip marking the 12/8 upper sash; partition strips and a lower side-segment roof so the oversize merged outline reads as house plus secondary segment, marble slab foundation in trim.
"""
import math, sys
from pathlib import Path
REF="86003220"; NAME='Hulett Farm'; GERS="1eb7bf30-c808-4e34-bb96-541d57e19fc2"
ANG=3; EAVE=6.0; TOTAL=9.2; FRONT="N"
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-72.99019319375, 43.433782075)
FOOTPRINTS=[{'gersId': '1eb7bf30-c808-4e34-bb96-541d57e19fc2', 'version': 1, 'outline': [[-72.9900906, 43.4337375], [-72.9900951, 43.4337761], [-72.9901007, 43.4338239], [-72.9901008, 43.4338244], [-72.9901138, 43.4338238], [-72.9901515, 43.4338222], [-72.9902546, 43.4338178], [-72.99027, 43.4338172], [-72.9902864, 43.4338165], [-72.9903354, 43.4338144], [-72.9903288, 43.4337649], [-72.9902424, 43.4337698], [-72.9902421, 43.4337383], [-72.9901989, 43.433743], [-72.9901925, 43.4337115], [-72.9900875, 43.4337119], [-72.9900906, 43.4337375]]}]
U0,U1,V0,V1=(-11.29, 8.13, -8.19, 4.28)  # footprint bounds in frame (m)
BANDS=[(1.0, 2.8), (3.9, 5.5)]; BAYS_FRONT=5; BAYS_SIDE=3; KIND="rect"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000400000011000000eec4f6a45d3f52c03fc6dcb584b74540839bd6b75d3f52c0aaa4a9f985b74540ca8f53cf5d3f52c0915ca38a87b7454094efbecf5d3f52c0791ad58e87b745405f9445065e3f52c0fc9ccc8987b7454076a565a45e3f52c0afa3607c87b74540ab6dd454603f52c01ab6775787b745406f0d6c95603f52c09d386f5287b745401c6b35da603f52c08bfb8f4c87b745408dc4baa7613f52c05644f23a87b745405d120c8c613f52c08cd3b59b85b7454034c7a821603f52c0097fd0c485b74540d5a76620603f52c0e6c292bc84b745404002356b5f3f52c039efffe384b74540a60f5d505f3f52c01633c2db83b745406b2bf6975d3f52c069311ddf83b74540eec4f6a45d3f52c03fc6dcb584b74540040000009a50d20d5e3f52c09ee2827d85b74540a643a7e75d3f52c0f1e0dd8085b74540a643a7e75d3f52c033a2597e85b745409a50d20d5e3f52c09ee2827d85b7454004000000b866e1a15e3f52c0a44396bb85b74540a03b1cb85e3f52c0eb7992cf86b74540e70187ab5e3f52c0a9b816d286b74540b866e1a15e3f52c0a44396bb85b74540050000000663e9e85d3f52c0d365d6f786b745403b037ee85d3f52c0d9b27c5d86b74540e2ff33ef5d3f52c056e8cdf286b74540ee4e2d115e3f52c002ea72ef86b745400663e9e85d3f52c0d365d6f786b74540",-72.99019319375,43.433782075)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    u0,u1,v0,v1=U0+0.12,U1-0.12,V0+0.12,V1-0.12
    uc,vc=(u0+u1)/2,(v0+v1)/2
    # massing (footprint-rooted)
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='u')


    # porch/veranda massing: 1 level(s), front width fraction 0.2
    for lv in range(1):
        ph=0.35+lv*3.1; pr=min(ph+2.75,EAVE-0.15)
        if FRONT in 'NS':
            pw=(u1-u0)*0.2; pa,pb=uc-pw/2,uc+pw/2; pv=v1 if FRONT=='N' else v0; sgn=1 if FRONT=='N' else -1
            s.box(pa,pb,min(pv,pv+sgn*1.9),max(pv,pv+sgn*1.9),ph-0.35,ph,mat='trim')
            s.box(pa-0.15,pb+0.15,min(pv,pv+sgn*2.05),max(pv,pv+sgn*2.05),pr,pr+0.28,mat='roof')
            for i in range(max(2,int(pw//2.4)+1)):
                s.column(pa+pw*i/max(1,int(pw//2.4)),pv+sgn*1.7,ph,pr,r=0.13)
            s.rail(((pa,pv+sgn*1.8),(pb,pv+sgn*1.8)),ph,ph+0.85,n=max(5,int(pw//0.9)))
        else:
            pw=(v1-v0)*0.2; pa,pb=vc-pw/2,vc+pw/2; pu=u1 if FRONT=='E' else u0; sgn=1 if FRONT=='E' else -1
            s.box(min(pu,pu+sgn*1.9),max(pu,pu+sgn*1.9),pa,pb,ph-0.35,ph,mat='trim')
            s.box(min(pu,pu+sgn*2.05),max(pu,pu+sgn*2.05),pa-0.15,pb+0.15,pr,pr+0.28,mat='roof')
            for i in range(max(2,int(pw//2.4)+1)):
                s.column(pu+sgn*1.7,pa+pw*i/max(1,int(pw//2.4)),ph,pr,r=0.13)
            s.rail(((pu+sgn*1.8,pa),(pu+sgn*1.8,pb)),ph,ph+0.85,n=max(5,int(pw//0.9)))
    # openings / identity features
    segs={'N':((u0,v1),(u1,v1)),'S':((u1,v0),(u0,v0)),'E':((u1,v0),(u1,v1)),'W':((u0,v1),(u0,v0))}
    back={'N':'S','S':'N','E':'W','W':'E'}[FRONT]
    side_bays=BAYS_SIDE  # stage-5: documented front/side bay counts (were swapped on E/W fronts)
    front_bays=BAYS_FRONT
    for bi,(h0,h1) in enumerate(BANDS):
        for i in range(front_bays):
            t=(i+0.5)/front_bays
            if bi==0 and front_bays%2==1 and i==front_bays//2:  # single centre door
                s.win(segs[FRONT],t,1.5,0.15,min(h1,2.9),'door')
            else:
                s.win(segs[FRONT],t,0.9,h0,h1,KIND)
        for i in range(front_bays):
            s.win(segs[back],(i+0.5)/front_bays,0.85,h0,h1,KIND)
        for sd in ('E','W') if FRONT in 'NS' else ('N','S'):
            for i in range(side_bays):
                s.win(segs[sd],(i+0.5)/side_bays,0.85,h0,h1,KIND)
    # materials / refinement
    s.band(u0,u1,v0,v1,0,0.65,mat='accent',off=0.07)  # foundation/water table
    s.band(u0,u1,v0,v1,EAVE-0.38,EAVE,mat='trim',off=0.1)  # cornice/entablature
    s.chimney(u0+(u1-u0)*0.3,v0+(v1-v0)*0.42,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    s.chimney(u0+(u1-u0)*0.7,v0+(v1-v0)*0.42,TOTAL-1.6,TOTAL+0.55,w=0.85,mat='accent')
    s.steps(segs[FRONT],0.5,w=2.6,top=0.75,n=4)

    # stage-5 fix: saltbox rear slope, sidelighted entrance, 12/8 upper sash
    s.roof_shed_v(u0-0.15,u1+0.15,v0-0.35,vc+0.6,3.55,TOTAL-0.35)
    s.win(segs['N'],0.5,1.2,0.12,2.8,'door')
    for du in (-0.92,0.92):
        s.win(((uc+du-0.28,v1),(uc+du+0.28,v1)),0.5,0.42,0.55,2.65,'rect')  # sidelights
        s.box(uc+du*1.45-0.15,uc+du*1.45+0.15,v1-0.02,v1+0.24,0,3.35,mat='trim')
    s.box(uc-1.7,uc+1.7,v1-0.02,v1+0.3,3.35,3.68,mat='trim')  # entrance entablature
    for i in range(5):  # 12/8 upper-sash meeting-rail strips
        uu=u0+(u1-u0)*(i+0.5)/5
        s.box(uu-0.48,uu+0.48,v1-0.01,v1+0.13,4.62,4.78,mat='trim')
    for uu in (uc-6.2,uc+6.2):
        s.box(uu-0.13,uu+0.13,v0-0.05,v1+0.05,0,EAVE,mat='trim')
    s.roof_gable(uc+6.2,u1,v0,v1,4.7,6.7,axis='u')  # secondary segment roof
    s.band(u0,u1,v0,v1,0,0.85,mat='trim',off=0.13)  # marble slab foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/total 9.2m from documented stories/roof form in Section 7; Overture height 7.0 corroborates order of magnitude (towers/spires excluded there).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__": main()
