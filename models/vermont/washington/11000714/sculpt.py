#!/usr/bin/env python3
"""Beck and Beck Granite Shed (11000714), Barre, Washington County, VT.
Evidence: 1933 straight granite shed, tall single story 30x175ft, 13 bays, gable roof, long side walls, intact clerestory window band on side walls, shed additions along long sides (Section 7).
Evidence: Gabled office attached at north elevation facing Granite Street; earlier retail store connected west; vinyl siding obscures details.
Evidence: Modelled main 13-bay shed with clerestory band, south shed addition and north office block inside merged footprint. Photos PDF placeholder; text only.
Match: reassigned-assumptive: nearest footprint cbe7e036 at 7.5m (named ReSOURCE, current occupant), 1475m2 merged shed complex; no closer candidate. Chosen cbe7e036-6206-4e0d-ac50-0fe82d77371a score 32.5 dist 7.5m.
Footprint problem: merged footprint includes additions/store; main shed partition inferred from documented 30x175ft, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -50.8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="11000714"; NAME='Beck and Beck Granite Shed'; GERS="cbe7e036-6206-4e0d-ac50-0fe82d77371a"
ANG=-50.8; EAVE=6.4; TOTAL=10.2
WALL=[0.8, 0.78, 0.73]; ROOF=[0.42, 0.43, 0.44]; ACCENT=[0.13, 0.16, 0.19]; TEXTURE="clapboard"
ANCHOR=(-72.50601906086956, 44.19920155217391)
FOOTPRINTS=[
 {'gersId': 'cbe7e036-6206-4e0d-ac50-0fe82d77371a', 'version': 1, 'outline': [[-72.5061925, 44.1994044], [-72.506294, 44.1993455], [-72.5062224, 44.1992821], [-72.5062537, 44.1992639], [-72.5061414, 44.1991645], [-72.5061759, 44.1991445], [-72.5063439, 44.1992933], [-72.5064161, 44.1992514], [-72.5060644, 44.1989399], [-72.50592, 44.1990236], [-72.5057805, 44.1989001], [-72.5056471, 44.1989775], [-72.5057844, 44.1990991], [-72.5058065, 44.1991187], [-72.5057899, 44.1991284], [-72.5058027, 44.1991396], [-72.5057321, 44.1991806], [-72.505785, 44.1992274], [-72.505897, 44.1991624], [-72.5061092, 44.1993504], [-72.5060242, 44.1993998], [-72.5060785, 44.1994479], [-72.506177, 44.1993907], [-72.5061925, 44.1994044]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000018000000c03e3a75652052c0d9565815861946404e0af31e672052c0698d4127841946402b20a3f2652052c0cf166b1382194640a83eeb75662052c0ffe2be7a81194640b509e69e642052c01903eb387e1946407f219a2f652052c0d25625917d194640ddc13ef0672052c0ede75e7182194640beea121f692052c05357e31181194640dfeaef5b632052c04c2fd6dc761946401c9947fe602052c0eb90f69a79194640179d2cb55e2052c0e855f88e751946404e74a7855c2052c0e6913f1878194640ed3488c55e2052c0de944d147c194640ace639225f2052c0d242b8b87c1946406ac999dc5e2052c037da160a7d194640a0ae49125f2052c055ab0a687d19464065822bea5d2052c0b37ff9bf7e194640ac730cc85e2052c0cabb8f48801946404089cf9d602052c0e34b4d277e1946401a8dd717642052c0e6385c5084194640037f53b3622052c01beac1ee851946405cad1397632052c0c1e03f8287194640313f3734652052c033d06ba285194640c03e3a75652052c0d956581586194640",-72.50601906086956,44.19920155217391)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-24,38,-7,7.4,0,6.4)
    s.roof_gable(-24,38,-7,7.4,6.4,10.2,axis='u')
    s.walls(-24,20,-21,-7,0,4.2)
    s.roof_shed_v(-24,20,-21,-7,3.55,4.65)
    s.walls(9.5,17.8,7.4,16.3,0,4.6)
    s.roof_gable(9.5,17.8,7.4,16.3,4.6,7.0,axis='v')
    # stage-2 identity/openings
    W(((-24,-7),(38,-7)),[0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962],1.4,1.2,3.6)
    W(((38,7.4),(-24,7.4)),[0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962],1.4,1.2,3.6)
    W(((-24,7.4),(-24,-7)),[0.167, 0.5, 0.833],1.4,1.2,3.6)
    W(((38,-7),(38,7.4)),[0.167, 0.5, 0.833],1.4,1.2,3.6)
    W(((-24,-7),(38,-7)),[0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962],1.4,4.4,5.8)
    W(((38,7.4),(-24,7.4)),[0.038, 0.115, 0.192, 0.269, 0.346, 0.423, 0.5, 0.577, 0.654, 0.731, 0.808, 0.885, 0.962],1.4,4.4,5.8)
    W(((-24,7.4),(-24,-7)),[0.167, 0.5, 0.833],1.4,4.4,5.8)
    W(((38,-7),(38,7.4)),[0.167, 0.5, 0.833],1.4,4.4,5.8)
    W(((-24,-21),(20,-21)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.4,1.0,3.0)
    W(((20,-7),(-24,-7)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.4,1.0,3.0)
    W(((9.5,7.4),(17.8,7.4)),[0.25, 0.75],1.4,1.0,3.0)
    W(((17.8,16.3),(9.5,16.3)),[0.25, 0.75],1.4,1.0,3.0)
    W(((9.5,16.3),(9.5,7.4)),[0.167, 0.5, 0.833],1.4,1.0,3.0)
    W(((17.8,7.4),(17.8,16.3)),[0.167, 0.5, 0.833],1.4,1.0,3.0)
    s.win(((38,7.4),(-24,7.4)),0.72,1.25,0.25,2.85,'door')
    for t in (0.15,0.5,0.85): s.win(((-24,-7),(38,-7)),t,4.4,0.15,4.3,'door')
    for i in range(13): s.win(((-24,7.4),(38,7.4)),(i+0.5)/13,2.2,4.5,5.9)
    # stage-3 materials/refinement
    s.band(-24,38,-7,7.4,6.0,6.4,mat='trim',off=0.09); s.chimney(6,0,9.4,11.2,w=0.9,mat='roof')
    # stage-5 judge fix: continuous clerestory band both long walls, 13-bay
    # pilaster rhythm, gabled office front, shed addition as lean-to
    for vv in (7.48,-7.08):
        s.seg((-24,vv),(38,vv),4.42,5.98,'accent',off=0.1)
        for i in range(13): s.win(((-24,vv),(38,vv)),(i+0.5)/13,2.7,4.5,5.9)
        for i in range(14):
            u=-24+62*i/13; BX(u-0.14,u+0.14,vv-0.1,vv+0.1,0,6.4,mat='trim')
    s.win(((9.5,16.3),(17.8,16.3)),0.5,1.6,0.2,3.1,'door')
    for t in (0.22,0.78): s.win(((9.5,16.3),(17.8,16.3)),t,1.35,1.0,3.1)
    s.win(((9.5,16.3),(17.8,16.3)),0.5,1.1,5.0,6.35,'arch')
    BX(9.3,18.0,16.25,16.6,3.35,3.8,mat='trim')
    s.band(-24,20,-21,-7,0,0.55,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 10.2m tall single story; Overture height 7.0m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
