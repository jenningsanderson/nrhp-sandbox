#!/usr/bin/env python3
"""St. Albans Town Hall (96000257), St. Albans, Franklin County, VT.
Evidence: 1898 Richardsonian Romanesque town hall/school, two-story c.30x40ft brick, rock-faced ashlar limestone foundation (Section 7).
Evidence: Three-by-six-bay main block intersected by two-by-one-bay hip wing; engaged tower with gable roof and tall round-arch tripartite window.
Evidence: Slate hip roofs, exposed rafters, round-arch entries, paired sash, corbelled chimneys; photos confirm brick hall/tower.
Match: confident: footprint 3.1m, L plan main + wing. Chosen a6d01b8c-0b90-49af-bebd-6b396905f85f score 36.9 dist 3.1m.
Footprint problem: merged main/wing/entry footprint; tower simplified
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 63.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="96000257"; NAME='St. Albans Town Hall'; GERS="a6d01b8c-0b90-49af-bebd-6b396905f85f"
ANG=63.6; EAVE=7.0; TOTAL=11.85
WALL=[0.52, 0.27, 0.2]; ROOF=[0.38, 0.4, 0.44]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="brick"
ANCHOR=(-73.138412475, 44.80854301875)
FOOTPRINTS=[
 {'gersId': 'a6d01b8c-0b90-49af-bebd-6b396905f85f', 'version': 1, 'outline': [[-73.1383554, 44.8084291], [-73.1383174, 44.808484], [-73.1384084, 44.8085161], [-73.1383634, 44.8085801], [-73.1383715, 44.808583], [-73.1383769, 44.8085849], [-73.1383864, 44.8085883], [-73.1383922, 44.8085903], [-73.1384013, 44.8085936], [-73.1384074, 44.8085958], [-73.1384161, 44.8085989], [-73.1384226, 44.8086012], [-73.1384584, 44.808614], [-73.1385744, 44.808447], [-73.1384904, 44.808417], [-73.1384574, 44.808465], [-73.1383554, 44.8084291]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000668e9bd0da4852c03ed1d09a7a674640f05d3931da4852c06dab59677c67464078dfe7aedb4852c00de59f747d674640a87d29f2da4852c024d97e8d7f674640b4cc2214db4852c0008dd2a57f6746406601c92adb4852c00cc5c2b57f674640848da152db4852c0d03648d27f6746406041f56adb4852c0712e0fe37f674640544e2091db4852c0a1e0bdfe7f6746409021b6aadb4852c06b573211806746405aaf33cfdb4852c0718a332b80674640bf0177eadb4852c0d0c07e3e80674640d1f69e80dc4852c03b8bdea98067464005042967de4852c050c6f8307b674640d6b3d606dd4852c0e54350357a674640e8386d7cdc4852c0f67af7c77b674640668e9bd0da4852c03ed1d09a7a674640",-73.138412475,44.80854301875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    # stage-5: engaged tower + tripartite window, round-arch entries, paired sash
    s.walls(-15.2,5.4,-0.7,6.7,0,7.0,mat="wall"); s.roof_hip(-15.2,5.4,-0.7,6.7,7.0,10.55,2.5)
    s.walls(-9.3,-2.5,-9.6,-0.7,0,6.2,mat="wall"); s.roof_hip(-9.3,-2.5,-9.6,-0.7,6.2,9.15,2.2)
    s.box(-15.4,5.6,-0.9,6.9,0,0.85,mat="trim"); s.box(-9.5,-2.3,-9.8,-0.5,0,0.85,mat="trim")  # ashlar limestone foundation
    front=((-15.2,-0.7),(5.4,-0.7)); rear=((5.4,6.7),(-15.2,6.7))
    pairs=[0.06,0.13,0.23,0.3,0.7,0.77,0.87,0.94]
    for seg in [front,rear]:
        W(seg,pairs,0.82,1.15,3.55,kind="arch"); W(seg,pairs,0.82,4.55,6.75,kind="arch")
    for seg in [((-15.2,6.7),(-15.2,-0.7)),((5.4,-0.7),(5.4,6.7))]:
        W(seg,[0.22,0.5,0.78],1.1,1.15,3.55,kind="arch"); W(seg,[0.22,0.5,0.78],1.1,4.55,6.75,kind="arch")
    W(((-9.3,-9.6),(-2.5,-9.6)),[0.25,0.75],1.1,1.15,3.4,kind="arch")
    W(((-9.3,-9.6),(-2.5,-9.6)),[0.25,0.75],1.1,4.4,5.95,kind="arch")
    W((( -2.5,-9.6),(-2.5,-0.7)),[0.3,0.7],1.05,1.15,3.4,kind="arch")
    W(((-9.3,-0.7),(-9.3,-9.6)),[0.3,0.7],1.05,1.15,3.4,kind="arch")
    s.win(((-9.3,-9.6),(-2.5,-9.6)),0.5,1.85,0.25,3.95,"arch")  # round-arch wing entry
    # engaged tower with gable roof and tall round-arch tripartite window
    s.walls(-7.45,-2.95,-3.35,0.25,0,9.55,mat="wall")
    s.roof_gable(-7.45,-2.95,-3.35,0.25,9.55,11.55,axis="v",over=0.3)
    tfront=((-7.45,-3.35),(-2.95,-3.35))
    s.win(tfront,0.5,1.95,0.25,4.15,"arch")  # round-arch tower entry
    s.win(tfront,0.5,1.5,4.75,9.05,"arch")  # tripartite centre
    W(tfront,[0.16,0.84],0.68,4.75,8.15,kind="arch")
    s.steps(tfront,0.5,w=3.0,top=0.6,n=3)
    s.brackets(((-15.2,-0.77),(5.4,-0.77)),6.65,n=20)  # exposed rafters
    s.band(-15.2,5.4,-0.7,6.7,6.6,7.0,mat="trim",off=0.1)
    for u,v in [(-12.2,3.0),(0.2,3.0)]: s.chimney(u,v,9.85,11.85,w=0.95,mat="wall")  # corbelled chimneys
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.6m; Overture height 7.2m eave scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
