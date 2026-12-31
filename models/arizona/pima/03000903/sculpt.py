#!/usr/bin/env python3
"""El Paso and Southwestern Railroad Depot (03000903), 419 W. Congress St., Tucson.
Evidence: Neo-Classical Revival depot, buff brick with terra-cotta entablature/trim, central terminal pitched roof in red Mexican channel tile, flat portico roofs, main entries flanked by four large Indiana limestone columns, smaller columns around portico, two-story arcuated openings with terra-cotta trim, skylight drum. Section 7 read; Photos PDF fetched, text-led.
MATCH: score 33.2, dist 6.8m, area 1277.9m2; nearest <=25m assumptive match on Congress St, margin over 292.2m2 neighbour. identity_held: score below 34, assumptive nearest-footprint match; footprint bbox 42x43m includes porticos/platform, modelled terminal+porticos shrunk centred. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 30m at 0deg, v depth 18m; openings on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000903"; NAME='El Paso and Southwestern Railroad Depot'; GERS="9abdcd68-0c8f-4315-85a5-307f442d6777"
ANG=0; EAVE=6.2; TOTAL=8.5; W=52; D=16
WALL=[0.78, 0.66, 0.48, 1]; ROOF=[0.62, 0.26, 0.16, 1]; ACCENT=[0.15, 0.19, 0.21, 1]; TEXTURE="brick"
ANCHOR=(-110.97842159,32.23127821)
FOOTPRINTS=[
 {'gersId': '9abdcd68-0c8f-4315-85a5-307f442d6777', 'version': 2, 'outline': [[-110.978195, 32.2314581], [-110.9786323, 32.2314539], [-110.9786309, 32.2313547], [-110.9785464, 32.2313555], [-110.9785451, 32.2312594], [-110.9784673, 32.2312601], [-110.978466, 32.2311607], [-110.9783855, 32.2311615], [-110.9783842, 32.2310682], [-110.9781898, 32.2310701], [-110.978195, 32.2314581]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000168733bf9abe5bc078f2446ba01d4040cbd35ee9a1be5bc00d840948a01d4040b9967fe3a1be5bc05023e3079d1d404096671481a0be5bc0f71f990e9d1d40404f8aa07ba0be5bc040f273e8991d4040266d4f359fbe5bc0522f53ee991d4040de8fdb2f9fbe5bc06b4f7fac961d40405c5837de9dbe5bc0124c35b3961d4040147bc3d89dbe5bc0a3128da4931d4040f81164a99abe5bc0ae4a7db4931d4040168733bf9abe5bc078f2446ba01d4040",-110.97842159,32.23127821)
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
    # Stage 5 fix: low horizontal depot per Section 7 -- central terminal
    # 106x57ft with modest pitched tile roof, flat-roofed porticos 45x57ft at
    # either END (not front/back slabs, not one large gable over all).
    # Modelled shrunk: central -14..14, porticos to +-26, depth 16m.
    pwalls(s,-14,14,-8,8,0,EAVE)
    s.roof_gable(-14,14,-8,8,EAVE,8.1,axis='u',over=0.35)  # modest central roof only
    s.band(-14,14,-8,8,5.5,EAVE,mat='trim',off=0.14)       # terra-cotta entablature read
    s.cyl(0,0,2.0,7.55,8.32,mat='trim',seg=16)             # low skylight drum on ridge
    s.cyl(0,0,2.12,8.32,8.5,mat='accent',seg=16)
    for sgn in (1,-1):
        u0,u1=(14,26) if sgn>0 else (-26,-14)
        # recessed dark glass wall inside the open portico
        pwalls(s,u0+1.3 if sgn>0 else u0,u1 if sgn>0 else u1-1.3,-6.7,6.7,0.25,4.85,mat='accent')
        s.box(u0,u1,-8,8,5.35,5.68,mat='trim')             # flat composition portico roof
        for v in (-8,8): s.box(u0,u1,v-0.22,v+0.22,4.85,5.4,mat='trim')   # entablature
        s.box(sgn*26-0.22,sgn*26+0.22,-8,8,4.85,5.4,mat='trim')
        for u in [u0+0.7+i*2.75 for i in range(5)]:         # smaller portico columns
            s.column(u,7.55,0,4.9,0.24); s.column(u,-7.55,0,4.9,0.24)
        for v in (-5.2,-2.6,0,2.6,5.2): s.column(sgn*25.55,v,0,4.9,0.24)
    CF=((-14,8),(14,8)); CB=((14,-8),(-14,-8))
    for seg in (CF,CB):
        s.win(seg,0.5,3.4,0.2,5.2,'arch')
        for t in (0.14,0.30,0.70,0.86): s.win(seg,t,1.9,0.4,4.9,'arch')
    for sgn in (1,-1):  # four large limestone columns flanking each entry
        for u in (-3.6,-2.3,2.3,3.6): s.column(u,sgn*8.75,0,5.35,0.34)
        s.box(-4.6,4.6,sgn*8,sgn*9.35,5.35,5.68,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.2m from nomination stories/dimensions and photo/text proportion; Overture height 4.417809009552002 not used as sole source.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
