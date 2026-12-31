#!/usr/bin/env python3
"""Salisbury Congregational Church (01000212), Salisbury, Addison County, VT.
Evidence: 1842 Greek Revival meeting house 42x57ft, white clapboard, slate gable roof, 4ft limestone foundation, pedimented gables, corner pilasters (Sec.7).
Evidence: 3-bay front, centre double door with trabeated surround, massive 30/30 windows 8x4ft with green louvered shutters; sides three paired 2/2 windows.
Evidence: Four-stage tapered bell tower over front doors: pedestal, chamfered base with circular panels, belfry with green louvers, octagonal tin-shingle steeple doubling height; rear vestibule and brick chimney.
Match: confident (named Salisbury Congregational Church, score 58.4, 6.6m). Chosen eaaf1d14-787b-4644-8f6f-86dbd1b45192 score 58.4 dist 6.6m.
Footprint problem: merged footprint includes rear vestibule bump, modelled as second block
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 52.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="01000212"; NAME='Salisbury Congregational Church'; GERS="eaaf1d14-787b-4644-8f6f-86dbd1b45192"
ANG=52.1; EAVE=5.4; TOTAL=18.2
WALL=[0.97, 0.97, 0.95]; ROOF=[0.38, 0.40, 0.43]; ACCENT=[0.28, 0.50, 0.38]; TEXTURE="clapboard"
ANCHOR=(-73.10232221363637, 43.897195818181814)
FOOTPRINTS=[
 {'gersId': 'eaaf1d14-787b-4644-8f6f-86dbd1b45192', 'version': 1, 'outline': [[-73.1023644, 43.8970649], [-73.10233, 43.8970967], [-73.1023292, 43.8970975], [-73.102322, 43.8971042], [-73.1023099, 43.8971154], [-73.102285, 43.8971385], [-73.1022786, 43.8971444], [-73.1022554, 43.8971659], [-73.1022498, 43.8971712], [-73.1022258, 43.8971934], [-73.1022225, 43.8971964], [-73.1022134, 43.8972049], [-73.1023221, 43.8972649], [-73.1023236, 43.8972657], [-73.1023512, 43.8972809], [-73.1023536, 43.8972823], [-73.1023584, 43.8972849], [-73.1023611, 43.8972823], [-73.1023637, 43.8972799], [-73.1023759, 43.8972685], [-73.1023847, 43.8972603], [-73.1025084, 43.8971449], [-73.1023644, 43.8970649]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000949169238d4652c0dbf1cb05d3f2454094d920938c4652c0bdec8d10d4f2454041dbc58f8c4652c064e94317d4f2454053ea92718c4652c0580d784fd4f24540a6a3d23e8c4652c075de6badd4f24540c47762d68b4652c0c2bd326fd5f245402a858abb8b4652c010e5b0a0d5f24540b9b53b5a8b4652c00fcb0b55d6f2454071c1be428b4652c0e0748181d6f24540adf314de8a4652c0f197bb3bd7f24540959a3dd08a4652c0620be654d7f24540a18d12aa8a4652c0cda7339cd7f245401d4afe718c4652c0a3ac8493d9f24540fae648788c4652c049a93a9ad9f24540352d0cec8c4652c0a869bc19daf245402f281df68c4652c0cce37a25daf24540231e3f0a8d4652c0ea584a3bdaf245407c3892158d4652c0cce37a25daf245400bf379208d4652c0d8ed5811daf245408299a5538d4652c0919db7b1d9f2454017878e788d4652c0e43fee6cd9f245402e64647f8f4652c0f8a2e2a4d5f24540949169238d4652c0dbf1cb05d3f24540",-73.10232221363637,43.897195818181814)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-13.6,6.2,-6.3,4.7,0,5.4)
    s.roof_gable(-13.6,6.2,-6.3,4.7,5.4,8.8,axis='u')
    s.walls(2.5,6.0,4.7,8.3,0,3.2)
    s.roof_gable(2.5,6.0,4.7,8.3,3.2,5.0,axis='v')
    # identity/openings
    W(((-13.6,-6.3),(6.2,-6.3)),[0.14,0.22,0.47,0.55,0.78,0.86],0.85,1.0,4.9,'rect')
    W(((6.2,4.7),(-13.6,4.7)),[0.14,0.22,0.47,0.55,0.78,0.86],0.85,1.0,4.9,'rect')
    W(((-13.6,4.7),(-13.6,-6.3)),[0.25,0.75],1.20,1.0,4.9,'rect')
    W(((6.2,-6.3),(6.2,4.7)),[0.20,0.80],1.25,0.9,3.35,'rect')
    W(((2.5,4.7),(6.0,4.7)),[0.5],1.22,1.0,2.6,'rect')
    W(((6.0,8.3),(2.5,8.3)),[0.5],1.22,1.0,2.6,'rect')
    W(((2.5,8.3),(2.5,4.7)),[0.5],1.22,1.0,2.6,'rect')
    W(((6.0,4.7),(6.0,8.3)),[0.5],1.22,1.0,2.6,'rect')
    s.win(((6.2,-6.3),(6.2,4.7)),0.5,1.35,0.2,2.9,'door')
    s.box(4.4,6.2,-2.6,1.0,8.0,10.6,mat='wall'); s.box(4.7,6.0,-2.3,0.7,10.6,12.4,mat='wall')
    s.box(4.9,5.9,-2.1,0.5,12.4,14.6,mat='wall')
    s.win(((6.0,-2.3),(6.0,0.7)),0.5,1.2,10.9,12.0,'disc')
    for seg in [((5.9,-2.1),(5.9,0.5)),((4.9,0.5),(4.9,-2.1)),((4.9,-2.1),(5.9,-2.1)),((5.9,0.5),(4.9,0.5))]: s.win(seg,0.5,0.95,12.75,14.25,'arch')
    s.band(4.8,6.0,-2.2,0.6,14.35,14.65,mat='trim',off=0.10); s.cone(5.4,-0.8,1.02,14.65,18.2,mat='trim',seg=8)
    s.chimney(-12.6,-0.8,7.4,9.8,w=0.62,mat='wall')
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.band(-13.6,6.2,-6.3,4.7,5.0,5.4,mat='trim',off=0.1); s.band(-13.6,6.2,-6.3,4.7,0,1.0,mat='trim',off=0.07)
    s.steps(((6.2,-6.3),(6.2,4.7)),0.5,w=2.6,top=0.9,n=3)
    for v in (-6.1,4.5):
        for u in (-13.4,6.0): s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,5.4,mat='trim')
    s.win(((6.0,8.3),(2.5,8.3)),0.5,1.0,0.9,2.7,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4m/ridge 8.8m/steeple 16.0m (tower doubles height, Sec.7); Overture height 9.3m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
