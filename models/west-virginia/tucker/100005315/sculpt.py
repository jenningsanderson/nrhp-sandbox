#!/usr/bin/env python3
"""National Bank of Davis (417 William Ave., Davis).
Evidence: NOT DIGITIZED at NPS (Text+Photos 1965-byte placeholders). Substitute evidence (Wikipedia summary of nomination, accessed 2026-12-31): 1892+1915 nine-bay Richardsonian Romanesque, random ashlar sandstone, bracketed eaves decorative frieze hipped roof, double-hung wood windows half-round arches 1st+3rd stories, stone sills/headers, hipped sections connected side-gabled hyphen, copper-painted standing-seam metal roof on prominent wooden brackets, William Ave storefront metal sign panel (lettering not modelled). Label substitute-source, not photo-reviewed.
MATCH: Top score 77.9 dist 10.3 m name 'The Nation Bank of Davis Building', 477.9 m2, 26.4x19.8 m frame, polygon-overlap. Accepted on name+size; evidence substitute.
Frame u at 14 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README."""
import math, sys
from pathlib import Path
REF="100005315"; NAME='National Bank of Davis'; GERS="635873f2-161c-4de3-aa70-4816215347d5"
ANG=14; EAVE=10.2; TOTAL=13.4
WALL=[0.72, 0.63, 0.5, 1]; ROOF=[0.5, 0.4, 0.32, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="ashlar"  # muted copper-painted metal, stage-5 desaturation
ANCHOR=(-79.46508956, 39.12859181)
FOOTPRINTS=[
 {'gersId': '635873f2-161c-4de3-aa70-4816215347d5', 'version': 2, 'outline': [[-79.4649871, 39.1285608], [-79.4649948, 39.1285845], [-79.4649562, 39.128592], [-79.4649989, 39.1287241], [-79.4651034, 39.1287037], [-79.465295, 39.1286664], [-79.4652389, 39.128493], [-79.465131, 39.128514], [-79.4651367, 39.1285317], [-79.4650536, 39.1285479], [-79.4649871, 39.1285608]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000f6e34059c2dd53c018c627ae74904340d8b38c79c2dd53c0e222f77475904340a344a6d7c1dd53c07c43e1b375904340430bbf8ac2dd53c080da03087a9043408a100d41c4dd53c0e62fe35c7990434082ffad64c7dd53c00a0cfe2378904340ee146179c6dd53c0e961687572904340c556d0b4c4dd53c0018a912573904340d7aab8ccc4dd53c0e9ff0bba73904340c6b82c70c3dd53c0183cf14174904340f6e34059c2dd53c018c627ae74904340",-79.46508956,39.12859181)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing: two hipped sections + side-gabled hyphen, front +v
    # Stage-6: depth re-rooted to the footprint frame. Footprint polygon in this
    # uv frame spans v=-7.48..12.29 (19.8 m); sections now v=-7.5..12.3 (19.8 m,
    # was 16.5 m at v=-8.5..8, offset from the polygon). Hyphen keeps its 1.5 m
    # front recess (v=10.8) and 1.5 m rear inset (v=-6.0). Rectangular sections
    # still approximate the polygon's stepped rear notch; evidence substitute-only,
    # no features invented - facade elements moved with their wall planes below.
    s.walls(-13.0,-2.0,-7.5,12.3,0,10.2)
    s.roof_hip(-13.0,-2.0,-7.5,12.3,10.2,13.4,inset=5.5)
    s.walls(3.0,11.0,-7.5,12.3,0,10.2)
    s.roof_hip(3.0,11.0,-7.5,12.3,10.2,13.0,inset=5.0)
    s.walls(-2.0,3.0,-6.0,10.8,0,9.2)  # hyphen, front recessed to v=10.8
    s.roof_gable(-2.0,3.0,-6.0,10.8,9.2,11.6,axis='v',over=0.35)
    # openings/features
    # Stage-5/6: nine-bay front split by wall plane - section bays on v=12.3,
    # centre (hyphen) bays + door on actual recessed hyphen wall v=10.8 (no floating)
    for seg,ts in [(((-13.0,12.3),(-2.0,12.3)),[0.175,0.415,0.655,0.895]),
                   (((3.0,12.3),(11.0,12.3)),[0.22,0.55,0.85]),
                   (((-2.0,10.8),(3.0,10.8)),[0.2,0.8])]:
        W(seg,ts,1.15,1.2,3.9,'arch'); W(seg,ts,1.05,4.8,7.2); W(seg,ts,1.05,7.9,9.9,'arch')
    W(((-2.0,10.8),(3.0,10.8)),[0.5],1.7,0,3.8,'door')
    # William Ave storefront distinguished: stone header/sill trim at ground bays of sections
    for u in (-11.08,-8.44,-5.8,-3.16,4.76,7.4,9.8):
        s.box(u-0.85,u+0.85,12.3,12.5,3.9,4.15,mat='trim'); s.box(u-0.85,u+0.85,12.3,12.5,0.95,1.2,mat='trim')
    # side/rear bays: INFERENCE (substitute evidence silent), labelled
    for seg in [((-13.0,-7.5),(-13.0,12.3)),((11.0,12.3),(11.0,-7.5)),((11.0,-7.5),(-13.0,-7.5))]:
        W(seg,[0.18,0.38,0.58,0.78],1.1,1.2,3.9,'arch'); W(seg,[0.18,0.38,0.58,0.78],1.05,4.8,7.2); W(seg,[0.18,0.38,0.58,0.78],1.05,7.9,9.9,'arch')
    # materials/refinement
    # bands/brackets/sign broken at hyphen recess, each on its own wall plane
    for (a,b) in [(-13.0,-2.0),(3.0,11.0)]:
        s.band(a,b,-7.5,12.3,9.65,10.2,mat='trim',off=0.11)  # decorative frieze
        s.band(a,b,-7.5,12.3,4.35,4.65,mat='trim',off=0.08)
        s.brackets(((a,12.35),(b,12.35)),9.65,n=8)
    s.band(-2.0,3.0,-6.0,10.8,8.7,9.2,mat='trim',off=0.11)
    s.band(-2.0,3.0,-6.0,10.8,4.35,4.65,mat='trim',off=0.08)
    s.brackets(((-2.0,10.85),(3.0,10.85)),8.7,n=5)
    s.box(-11.5,-2.4,12.3,12.52,4.15,4.6,mat='trim')  # metal sign panel, west section (no lettering)
    s.box(3.4,10.5,12.3,12.52,4.15,4.6,mat='trim')    # east section
    s.box(-1.8,2.8,10.8,11.02,4.15,4.6,mat='trim')    # hyphen plane
    # chimney removed stage-5: no substitute evidence for it
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.2/total 13.4 from 3 stories+hip; Overture height 7.12 not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
