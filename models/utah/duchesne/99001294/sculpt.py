#!/usr/bin/env python3
"""Indian Canyon Ranger Station (UT 33, Duchesne Ranger District, Duchesne).
Evidence: Indian Canyon Ranger Station dwelling (1914), wood-frame sawed log-siding, approx 16x40 ft, fieldstone/mortar foundation, wood-shingle gable roof (green-painted) with shingles in gable ends, covered porch at NW corner inserted under main roof on 4x4 posts, north facade two widely spaced 4/4 double-hung windows, west single 4/4, rear two 4/4 + six-lite casement + shed-roofed rear porch, east two 4/4, painted brick chimney slightly east of centre, brown/cinnamon paint. Photo 1 viewed. Contributing barn/corral not modelled.
MATCH: Nearest candidate 138171c4 dist 9.4 m, score 30.6, 108 m2 12.8x8.4 m rectangle: 12.8 m length matches 40 ft dwelling, width over-traced vs 16 ft (porch/ML trace), only rival 80 m away. Accepted under nearest<=25 m convergence, identity held for width.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99001294"; NAME='Indian Canyon Ranger Station'; GERS="138171c4-6e48-439f-b0c8-9049601552d6"
ANG=0; EAVE=3.1; TOTAL=5.7
WALL=[0.42, 0.27, 0.18, 1]; ROOF=[0.24, 0.37, 0.29, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="clapboard"
ANCHOR=(-110.67683339999999, 39.927126025)
FOOTPRINTS=[
 {'gersId': '138171c4-6e48-439f-b0c8-9049601552d6', 'version': 5, 'outline': [[-110.6767584, 39.9270881], [-110.6767584, 39.927164], [-110.6769084, 39.927164], [-110.6769084, 39.927088], [-110.6767584, 39.9270881]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c5d2760250ab5bc06101a7d2aaf64340c5d2760250ab5bc0a703594fadf64340d0189c7752ab5bc0a703594fadf64340d0189c7752ab5bc0cc41d0d1aaf64340c5d2760250ab5bc06101a7d2aaf64340",-110.67683339999999,39.927126025)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # modelled at documented 16x40 ft (4.9x12.8 m); 12.8x8.4 m trace over-wide, flagged in README
    s.box(-6.6,6.6,-2.65,2.65,0,0.45,mat='trim')  # fieldstone foundation
    s.walls(-3.2,6.4,-2.45,2.45,0.45,3.1)  # dwelling body east of inset porch
    s.walls(-6.4,-3.2,-2.45,0.6,0.45,3.1)  # west rooms; NW corner open as inset porch
    s.roof_gable(-6.4,6.4,-2.45,2.45,3.1,4.9,axis='u',over=0.4,gable='roof')  # modest gable, green shingle gable ends, documented overhang only
    s.column(-6.15,2.2,0.45,3.05,0.11); s.column(-3.45,2.2,0.45,3.05,0.11)  # 4x4 porch posts under main roof
    s.box(-6.4,-3.2,0.6,2.45,0.4,0.55,mat='trim')  # porch deck
    s.walls(3.2,6.4,-3.6,-2.45,0.45,2.45)  # rear shed porch, SE
    s.roof_shed_v(3.2,6.4,-3.75,-2.35,2.4,3.0,over=0.12)
    # openings/features

    W(((-3.2,2.45),(6.4,2.45)),[0.22,0.8],0.95,1.2,2.7)  # north: two widely spaced 4/4
    W(((-6.4,0.6),(-3.2,0.6)),[0.5],1.1,0.55,2.6,'door')  # porch door on inset back wall
    W(((-6.4,-2.45),(-6.4,0.6)),[0.5],0.95,1.2,2.7)  # west: single 4/4
    W(((-6.4,-2.45),(3.2,-2.45)),[0.22,0.52,0.84],0.95,1.2,2.7)  # rear: two 4/4 + casement
    W(((6.4,-2.45),(6.4,2.45)),[0.3,0.72],0.95,1.2,2.7)  # east: two 4/4
    W(((3.2,-3.6),(6.4,-3.6)),[0.5],1.05,0.45,2.35,'door')
    # materials/refinement

    s.chimney(1.2,0.0,4.3,5.7,0.65,mat='trim')  # painted brick chimney slightly east of centre, on ridge
    s.steps(((-6.4,2.45),(-3.2,2.45)),0.5,w=2.0,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.1 m / total 5.7 m (chimney; ridge 4.9 m) from nomination description + photo proportion; Overture height None not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
