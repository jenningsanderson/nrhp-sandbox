#!/usr/bin/env python3
"""Rialto Theatre (03000909), 318 E. Congress St., Tucson.
Evidence: 1920 Rialto Theatre: segmental-arched ornamental plaster lobby opening (second bay from east) in Rialto Building Congress facade, recessed foyer/ticket booth, massive auditorium behind (over 8,000 sq ft plan) of reinforced-concrete frame with seven vertical columns/horizontal spandrels and hollow clay-tile panels on east facade, bowstring-like steel trusses, concrete-capped roof; marquees/vertical signs missing at nomination. Section 7 read; Photos PDF fetched, text-led.
MATCH: identity via shared merged complex: same named 'Rialto Building' GERS as 03000908, 186.3m from offset NRHP point, area 2252.1m2; theatre is the auditorium component of that complex, modelled as tall south-east block + lobby bay, distinct from 03000908 commercial U. identity_held: NRHP point offset ~186m north; GERS shared/merged with Rialto Building 03000908, no separate theatre footprint in candidates. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 50m at 0deg, v depth 42m; openings on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="03000909"; NAME='Rialto Theatre'; GERS="33dc8423-299c-4704-b343-8cdf77d09439"
ANG=0; EAVE=12.5; TOTAL=13.8; W=50; D=42
WALL=[0.76, 0.62, 0.48, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.13, 0.16, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-110.96665175,32.22180898)
FOOTPRINTS=[
 {'gersId': '33dc8423-299c-4704-b343-8cdf77d09439', 'version': 3, 'outline': [[-110.9665286, 32.2220354], [-110.966968, 32.2220139], [-110.9669618, 32.2217152], [-110.9667966, 32.2217136], [-110.9667972, 32.2218369], [-110.9666682, 32.2218359], [-110.9666692, 32.2217124], [-110.9665897, 32.2217116], [-110.966588, 32.2215294], [-110.9663579, 32.2215248], [-110.9663672, 32.2220433], [-110.9665286, 32.2220354]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c00000084e9c59adbbd5bc0f3c6eea76b1c4040d311c0cde2bd5bc0f3e093f36a1c4040cedebeb3e2bd5bc05783e629611c404093b8d8fedfbd5bc00a8a7a1c611c404052f75c01e0bd5bc0e445cb26651c404053454ce4ddbd5bc014ca671e651c40403b037ee8ddbd5bc0108f6912611c4040a1890b9bdcbd5bc06992b30b611c4040302dea93dcbd5bc01f0d4c135b1c4040cd2ececed8bd5bc060a0b5ec5a1c404055fbcff5d8bd5bc0e1e533ea6b1c404084e9c59adbbd5bc0f3c6eea76b1c4040",-110.96665175,32.22180898)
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
    # Stage 5 fix: NO invented auditorium windows -- east/south walls are
    # concrete frame (trim columns/spandrels) with hollow clay-tile panel
    # infill (proud wall panels); arched lobby, thick marquee and historic
    # vertical sign blade legible; bowstring-profile roof.
    pwalls(s,-2,24,-20,12,0,EAVE)
    for i in range(10):  # bowstring-like segmented roof, crown along v
        u0=-2+i*2.6; u1=u0+2.6
        h=lambda u: 12.55+1.25*(1-((u-11)/13)**2)
        for j in range(6):
            v0=-20+j*32/6; v1=v0+32/6
            s.B.roof_quad('roof',(s.T(u0,v0),h(u0)),(s.T(u1,v0),h(u1)),(s.T(u1,v1),h(u1)),(s.T(u0,v1),h(u0)))
    # east clay-tile panel grid: 7 concrete columns, spandrels, panel infill
    for i in range(7):
        v=-20+i*32/6; s.box(23.9,24.35,v-0.38,v+0.38,0,EAVE,mat='trim')
    for h in (0.0,5.9,11.9): s.box(23.9,24.35,-20,12,h,h+0.6,mat='trim')
    for i in range(6):
        v0=-20+i*32/6+0.45; v1=-20+(i+1)*32/6-0.45
        for h0,h1 in ((0.7,5.8),(6.6,11.8)): s.box(23.98,24.16,v0,v1,h0,h1,mat='wall')
    # south panel grid likewise, no windows
    for i in range(7):
        u=-2+i*26/6; s.box(u-0.38,u+0.38,-20.35,-19.9,0,EAVE,mat='trim')
    for h in (0.0,5.9,11.9): s.box(-2,24,-20.35,-19.9,h,h+0.6,mat='trim')
    for i in range(6):
        u0=-2+i*26/6+0.45; u1=-2+(i+1)*26/6-0.45
        for h0,h1 in ((0.7,5.8),(6.6,11.8)): s.box(u0,u1,-20.16,-19.98,h0,h1,mat='wall')
    # lobby bay on north front: segmental arch, recessed foyer, ticket booth
    pwalls(s,11,23,12,21,0,7.6); s.box(11.4,22.6,12.4,20.6,7.6,7.85,mat='trim')
    s.band(11,23,12,21,7.6,8.0,mat='wall',off=0.08)
    NF=((11,21),(23,21)); s.win(NF,0.5,4.8,0.2,6.3,'arch')
    s.box(15.4,18.6,19.0,20.5,0,2.8,mat='trim')            # ticket booth
    s.box(15.4,18.6,20.45,20.62,1.1,2.5,mat='accent')      # booth glass
    s.box(11.6,22.4,21,23.6,5.55,6.15,mat='trim')          # thick marquee canopy
    s.box(11.6,22.4,23.45,23.68,5.35,6.35,mat='accent')    # marquee fascia band
    for u in (12.2,21.8): s.column(u,23.2,0,5.55,0.12,mat='accent')
    s.box(10.55,10.95,21,23.4,6.2,11.6,mat='trim')         # historic vertical sign blade
    s.box(10.48,10.58,21.3,23.1,6.6,11.2,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.5m/total 13.6m from nomination stories/dimensions and photo/text proportion; Overture height 3.787130117416382 not used as sole source.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
