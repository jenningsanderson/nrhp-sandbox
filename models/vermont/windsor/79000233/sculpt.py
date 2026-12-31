#!/usr/bin/env python3
"""Simons' Inn (79000233), Andover, Windsor County, VT.
Evidence: 2.5-story gable-front brick inn, locally made brick 9-course American bond, slate gable roof, 5x3-bay c.40x36ft, cut granite foundation (Section 7).
Evidence: Distinguishing 3-story wood-frame porch across front gable facade, four chamfered posts, molded rail turned balusters, flush-board porch gable with painted name.
Evidence: Soapstone sills/keystone, 12/12 rear gable windows, 1.5-story wood ell rear. Photos viewed.
Match: confident-ish (nearest 3.1m, score 36.9). Chosen 955d3a22-f44e-49c1-afa1-79286a9f8aea score 36.9 dist 3.1m.
Footprint problem: footprint merges inn+ell+porch; porch modelled projecting, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -12.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="79000233"; NAME="Simons' Inn"; GERS="955d3a22-f44e-49c1-afa1-79286a9f8aea"
ANG=-12.9; EAVE=7.4; TOTAL=10.8
WALL=[0.55, 0.3, 0.22]; ROOF=[0.42, 0.44, 0.48]; ACCENT=[0.62, 0.58, 0.52]; TEXTURE="brick"
ANCHOR=(-72.716610958, 43.25795279)
FOOTPRINTS=[
 {'gersId': '955d3a22-f44e-49c1-afa1-79286a9f8aea', 'version': 1, 'outline': [[-72.7166392, 43.2579883], [-72.7166887, 43.2579923], [-72.7166926, 43.2579926], [-72.7166887, 43.2579983], [-72.7166865, 43.2580016], [-72.7166866, 43.2580283], [-72.7166866, 43.2580286], [-72.7166814, 43.2580286], [-72.7166804, 43.2580286], [-72.7166805, 43.2580421], [-72.7166815, 43.2580425], [-72.7166887, 43.2580451], [-72.7166928, 43.2580466], [-72.716748, 43.2580532], [-72.7168407, 43.2580643], [-72.7168589, 43.2579878], [-72.7167726, 43.2579744], [-72.7167848, 43.2579474], [-72.7167417, 43.2579385], [-72.7167477, 43.257907], [-72.7166615, 43.2578981], [-72.71666, 43.2578981], [-72.7166702, 43.2578658], [-72.7165417, 43.2578435], [-72.716533, 43.257842], [-72.716519, 43.2578396], [-72.7165034, 43.2578369], [-72.7164912, 43.2578348], [-72.7164886, 43.257843], [-72.716488, 43.2578451], [-72.7164813, 43.2578663], [-72.7164795, 43.2578721], [-72.716474, 43.2578897], [-72.7164694, 43.2579045], [-72.7164635, 43.2579233], [-72.7164562, 43.2579468], [-72.7164595, 43.2579473], [-72.7164618, 43.2579477], [-72.7164742, 43.2579498], [-72.7164937, 43.2579531], [-72.7165038, 43.2579548], [-72.7165513, 43.2579627], [-72.716563, 43.2579646], [-72.7167237, 43.2579915], [-72.7167234, 43.2579925], [-72.7165632, 43.2579658], [-72.7165633, 43.2579793], [-72.7165658, 43.2579799], [-72.7165704, 43.257981], [-72.7165817, 43.2579838], [-72.7166392, 43.2579883]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000020000003300000006c2a96add2d52c015a0b7c205a145406bfa473ade2d52c0568f45e405a145404192a34ade2d52c015cec9e605a145406bfa473ade2d52c038769a1606a1454005bf0d31de2d52c06828493206a14540d01e7931de2d52c0a3f8421207a14540d01e7931de2d52c06237c71407a14540b2a9a91bde2d52c06237c71407a14540caeb7717de2d52c06237c71407a14540944be317de2d52c0de3e068607a145407d09151cde2d52c0323d618907a145406bfa473ade2d52c04fb2309f07a14540d6517a4bde2d52c008ecc5ab07a145404cde0033df2d52c0675023e307a1454046bcd0b7e02d52c0f061404008a145402ed62604e12d52c02de285be05a14540cfea2e9adf2d52c0459a1d4e05a1454046915acddf2d52c04b8b9f6b04a145407c4b9418df2d52c08df0f62004a14540edbebe31df2d52c06a34b91803a14540593332c8dd2d52c0ab9910ce02a145407d96e7c1dd2d52c0ab9910ce02a1454023c1afecdd2d52c0e1e01cbf01a1454018eeb7d1db2d52c03bfe0b0401a145404e603aaddb2d52c082c476f700a145409cfd8172db2d52c08ece54e300a14540429e1331db2d52c0dc99aecc00a14540cbf7e7fdda2d52c0a6e210bb00a145403d3d00f3da2d52c05340daff00a145407efe7bf0da2d52c088f7771101a1454084ec61d4da2d52c0ca9e4ec301a145404930d5ccda2d52c08206f6f301a14540cc9bc3b5da2d52c0d5bc998702a145406c6578a2da2d52c0e17ec00303a14540c651b989da2d52c02e3075a103a145400d011b6bda2d52c0ce0d976604a14540255af278da2d52c0b6cbc86a04a1454055f59782da2d52c00aca236e04a14540605b9ab6da2d52c03f81c17f04a1454090526408db2d52c06f33709b04a145406c1dc132db2d52c051ecb2a904a1454001dafbf9db2d52c03f0bf8eb04a1454083a10e2bdc2d52c04b43e8fb04a1454029f114cdde2d52c0b0928fdd05a14540cad1d2cbde2d52c0800ef3e505a145401861e52bdc2d52c0453ef90505a14540e3c0502cdc2d52c0c245387705a14540a71bcd36dc2d52c03fc3407c05a145400652184adc2d52c0a4fe7a8505a14540609a7d79dc2d52c0ebf2f79c05a1454006c2a96add2d52c015a0b7c205a14540050000002f6f6990dd2d52c0dabb500a04a14540e28c0695dd2d52c0818af4ec03a14540e28c0695dd2d52c0f8020efc03a14540fae5dda2dd2d52c0ecf82f1004a145402f6f6990dd2d52c0dabb500a04a14540",-72.716610958,43.25795279)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-13.3,12.4,-10.6,2.1,0,7.4)
    s.roof_gable(-13.3,12.4,-10.6,2.1,7.4,10.8,axis='u')
    s.walls(-20.9,-7.1,-0.7,8.6,0,4.4,mat='trim')
    s.roof_gable(-20.9,-7.1,-0.7,8.6,4.4,7.0,axis='u')
    # openings / identity features
    W(((-13.3,-10.6),(12.4,-10.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((12.4,2.1),(-13.3,2.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((-13.3,2.1),(-13.3,-10.6)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((12.4,-10.6),(12.4,2.1)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-13.3,-10.6),(12.4,-10.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.6)
    W(((12.4,2.1),(-13.3,2.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.6)
    W(((-13.3,2.1),(-13.3,-10.6)),[0.167, 0.5, 0.833],1.05,4.4,6.6)
    W(((12.4,-10.6),(12.4,2.1)),[0.167, 0.5, 0.833],1.05,4.4,6.6)
    W(((-13.3,-10.6),(12.4,-10.6)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,7.8,9.2)
    W(((12.4,2.1),(-13.3,2.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,7.8,9.2)
    W(((-13.3,2.1),(-13.3,-10.6)),[0.167, 0.5, 0.833],1.05,7.8,9.2)
    W(((12.4,-10.6),(12.4,2.1)),[0.167, 0.5, 0.833],1.05,7.8,9.2)
    W(((-20.9,-0.7),(-7.1,-0.7)),[0.125, 0.375, 0.625, 0.875],1.05,0.9,2.7)
    W(((-7.1,8.6),(-20.9,8.6)),[0.125, 0.375, 0.625, 0.875],1.05,0.9,2.7)
    W(((-20.9,8.6),(-20.9,-0.7)),[0.167, 0.5, 0.833],1.05,0.9,2.7)
    W(((-7.1,-0.7),(-7.1,8.6)),[0.167, 0.5, 0.833],1.05,0.9,2.7)
    W(((-20.9,-0.7),(-7.1,-0.7)),[0.125, 0.375, 0.625, 0.875],1.05,3.4,4.2)
    W(((-7.1,8.6),(-20.9,8.6)),[0.125, 0.375, 0.625, 0.875],1.05,3.4,4.2)
    W(((-20.9,8.6),(-20.9,-0.7)),[0.167, 0.5, 0.833],1.05,3.4,4.2)
    W(((-7.1,-0.7),(-7.1,8.6)),[0.167, 0.5, 0.833],1.05,3.4,4.2)
    s.win(((12.4,-10.6),(12.4,2.1)),0.5,1.25,0.25,2.85,'door')
    for h0,h1 in ((3.2,3.5),(6.4,6.7),(9.4,9.7)): s.box(12.4,14.6,-10.6,2.1,h0,h1,mat='roof')
    for v in (-10,-6.5,-3,0.5,2): s.column(14.4,v,0,9.4,r=0.12)
    s.roof_gable(12.4,14.7,-10.6,2.1,9.7,11.7,axis='u',gable='trim',over=0.15)
    # materials / refinement
    s.band(-13.3,12.4,-10.6,2.1,6.9,7.4,mat='trim',off=0.1); s.chimney(-6,-4,10.2,11.8,w=0.8,mat='accent')

    # stage-5 fix: inn partition, porch rails/arches/name gable, wood ell
    for v in (-10.6,2.1): s.box(0.05,0.38,v-0.18,v+0.18,0,7.4,mat='trim')
    for h0,h1 in ((3.5,4.45),(6.7,7.65),(9.7,10.55)):
        s.rail(((14.55,-10.4),(14.55,1.9)),h0,h1,n=22)
    for v in (-8.6,-5.5,-2.4,0.7):
        s.win(((12.42,-10.6),(12.42,2.1)),(v+10.6)/12.7,1.7,7.7,9.35,'arch')
    for v in (-10.0,-6.5,-3.0,0.5,2.0):
        s.box(14.22,14.58,v-0.18,v+0.18,0,9.7,mat='trim')
    s.box(14.62,14.78,-6.4,-2.0,10.05,10.55,mat='accent')
    s.brackets(((14.6,-10.4),(14.6,1.9)),9.7,n=12)
    s.band(0.2,12.4,-10.6,2.1,0,0.65,mat='accent',off=0.1)
    for v in (-8.6,-5.5,-2.4,0.7):
        s.box(12.42,12.58,v-0.65,v+0.65,0.82,1.0,mat='trim')
    for u in (-18.0,-13.5,-9.0): s.box(u-0.14,u+0.14,-0.92,-0.68,0,4.4,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/ridge 10.8m; Overture height 10.9m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
