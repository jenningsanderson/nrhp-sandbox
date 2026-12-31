#!/usr/bin/env python3
"""Todd, Charles S., House (00001673), 11511 E. Speedway Blvd., Tucson.
Evidence: 1941 Joesler Sonoran Revival, one story, long/low, mortar-washed burned adobe (greyish-beige), flat built-up roof, corbeled brick parapet, canales, metal casements, recessed entry with wrought-iron double gate under wood lintel, circular low-walled brick patio/fountain at front, courtyard patios rear. Photos PDF p.3 viewed (entry/patio); Section 7 read.
MATCH: score 39.2, dist 0.8m, area 363.5m2, margin over 150.8m2 neighbour; footprint bbox 43x20m includes patios/garage additions, modelled house shrunk to 34x11m centred in footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 34m at 8deg, v depth 11m; openings on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00001673"; NAME='Todd, Charles S., House'; GERS="1edd83cf-1d65-4d45-809d-8ee9a634d201"
ANG=8; EAVE=3.4; TOTAL=3.95; W=34; D=11
WALL=[0.76, 0.70, 0.60, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.16, 0.14, 0.12, 1]; TEXTURE="stucco"
ANCHOR=(-110.74656019,32.23686421)
FOOTPRINTS=[
 {'gersId': '1edd83cf-1d65-4d45-809d-8ee9a634d201', 'version': 2, 'outline': [[-110.7463602, 32.2369322], [-110.7464497, 32.2369187], [-110.7464552, 32.2369445], [-110.7465427, 32.2369313], [-110.7465363, 32.2369011], [-110.7466713, 32.2368807], [-110.7466908, 32.2368402], [-110.7468037, 32.2368233], [-110.746791, 32.2367629], [-110.7466276, 32.2367874], [-110.7466308, 32.2368027], [-110.7465669, 32.2368123], [-110.7465706, 32.2368299], [-110.7463458, 32.2368638], [-110.7463602, 32.2369322]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000004e82925dc4af5bc0462f59cb531e4040fa66f6d4c5af5bc0c9271a5a531e404077fb07ecc5af5bc0c93b8732541e40405364085bc7af5bc00b73ccc3531e4040b8713040c7af5bc0767176c6521e404028976b76c9af5bc0dcc6551b521e4040578e35c8c9af5bc066b098c7501e40400902bfa1cbaf5bc02437d439501e40409e7c7a6ccbaf5bc0fc33283f4e1e40409f1221bfc8af5bc06c8dad0c4f1e4040ed0b8dccc8af5bc0600d068d4f1e4040acf188c0c7af5bc030e58ddd4f1e4040edc90dd0c7af5bc0839b3171501e404072a02c21c4af5bc09b4d918d511e40404e82925dc4af5bc0462f59cb531e4040",-110.74656019,32.23686421)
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
    # Stage 5 fix: pale built-up asphalt roof inset behind corbeled parapet
    # (not a thick brown slab), mortar-washed greyish-beige wall, dark glass,
    # recessed wrought-iron gated entry and ring-walled circular patio legible.
    pwalls(s,-W2,W2,-D2,D2,0,EAVE)
    for i in range(8):  # thin pale asphalt panels, inset from parapet
        s.box(-W2+0.45+i*(W-0.9)/8,-W2+0.45+(i+1)*(W-0.9)/8,-D2+0.45,D2-0.45,EAVE-0.06,EAVE+0.08,mat='roof')
    s.band(-W2,W2,-D2,D2,EAVE,EAVE+0.42,mat='wall',off=0.08)       # parapet
    s.band(-W2,W2,-D2,D2,EAVE+0.42,EAVE+0.55,mat='trim',off=0.16)  # corbeled cap
    for t in (0.06,0.14,0.22,0.30,0.70,0.78,0.86,0.94):
        s.win(F,t,1.5,0.95,2.55); s.win(Bk,t,1.5,0.95,2.55)
    s.win(Lf,0.5,1.5,0.95,2.55); s.win(Rt,0.5,1.5,0.95,2.55)
    # recessed entry: side cheeks, wood lintel, iron double gate with bars
    s.seg((-1.9,-D2-1.25),(-1.9,-D2),0,3.0); s.seg((1.9,-D2),(1.9,-D2-1.25),0,3.0)
    s.win(Bk,0.5,2.4,0.1,2.85,'door')  # south main elevation
    s.box(-2.15,2.15,-D2-1.45,-D2,2.9,3.22,mat='accent')  # lintel
    for i in range(9):
        u=-1.6+i*0.4; s.box(u-0.035,u+0.035,-D2-1.26,-D2-1.18,0.12,2.72,mat='accent')
    for h in (0.55,1.55,2.62): s.box(-1.75,1.75,-D2-1.28,-D2-1.16,h,h+0.09,mat='accent')
    # circular patio: floor disc, segmented low ring wall (gap at gate), fountain
    s.cyl(0,-D2-4.6,3.5,0,0.16,mat='trim',seg=24)
    for i in range(20):
        a=2*math.pi*i/20
        if abs(math.sin(a)-1)<0.35 and math.cos(a)**2<0.2: continue
        u,v=3.35*math.cos(a),-D2-4.6+3.35*math.sin(a)
        s.box(u-0.42,u+0.42,v-0.16,v+0.16,0,0.58,mat='wall')
    s.cyl(0,-D2-4.6,0.85,0.16,0.62,mat='wall',seg=14)
    s.column(0,-D2-4.6,0.62,1.25,0.13,mat='trim'); s.cyl(0,-D2-4.6,0.5,1.18,1.32,mat='trim',seg=12)
    for u in range(-15,16,5):  # canales through parapet
        s.box(u-0.15,u+0.15,-D2-0.85,-D2+0.2,EAVE-0.28,EAVE-0.02,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 3.9m from nomination stories/dimensions and photo/text proportion; Overture height 2.7176947593688965 not used as sole source.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
