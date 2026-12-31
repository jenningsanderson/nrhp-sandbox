#!/usr/bin/env python3
"""Lawton's Mill (80000022), Exeter, Washington County, RI.
Evidence: Mill ~5 ft north of Ten Rod Road: two-storey rectangular wood frame, uncoursed fieldstone basement full storey on west, three bays wide x six bays deep, clapboard walls, gable roof with clerestory monitor; centre facade double-leaf doors at first and second storey flanked by two-storey paneled pilasters; sliding door rear east side; 8/8 basement, 12/12 and 12/6 first-floor, 5/5 clerestory windows.
Evidence: Rear: one-storey wheelhouse to one/two-storey L-shaped 1915 addition, gable/hip roofs, shingle walls, almost as large as mill. Complex also house 80 ft NE, barn, greenhouse, shed (not modelled). Photos viewed: house from NW/S (gambrel, dormers) and mill from SE (monitor roof, stacked loading doors, fieldstone basement, shingled adjunct behind).
Match: Matches-file candidates are all polygon-overlap-only fragments inside the circumscribed NPS polygon (scores 30, dist 41-158 m). Chosen by reassignment from overture-ri-candidates.json: 8daf6ac6 v1, area ~218 m2, 16x25 m N-S footprint at (-71.57130,41.58161), size/shape converging with mill+1915 rear addition and house ~80 ft NE toward b98f0214/8af24a77 fragments; rejected those fragments (19-53 m2, too small for 3x6-bay mill) and 408a2664 north (301 m2, too far north for roadside mill). Footprint sits at/west of NPS polygon west edge (-71.57109) so identity provisional/partial-complex, held. Mapillary 300 m: 0 panoramas.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-7 second fix iteration (candidate)."""
import sys
from pathlib import Path
REF="80000022"; NAME="Lawton's Mill"; GERS="8daf6ac6-ca6d-4354-bcb8-be1211a5b309"
ANG=-8; EAVE=6.0; TOTAL=9.55
WALL=[0.68, 0.62, 0.53]; ROOF=[0.30, 0.28, 0.26]; ACCENT=[0.45, 0.38, 0.30]  # weathered clapboard / dark roof+glass / fieldstone+shingled addition
TEXTURE="clapboard"
ANCHOR=(-71.57130345714286, 41.58161264285714)
FOOTPRINTS=[
 {'gersId': '8daf6ac6-ca6d-4354-bcb8-be1211a5b309', 'version': 1, 'outline': [[-71.5712245, 41.5816318], [-71.5712546, 41.5816279], [-71.571276, 41.58172], [-71.5713646, 41.5817085], [-71.5713612, 41.5816939], [-71.5713891, 41.5816903], [-71.5713691, 41.5816042], [-71.5713524, 41.5816064], [-71.5713463, 41.5815801], [-71.5713277, 41.5815825], [-71.5713083, 41.5814987], [-71.5712271, 41.5815092], [-71.5712388, 41.5815598], [-71.5712087, 41.5815637], [-71.5712245, 41.5816318]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000228b34f18ee451c024a82be972ca4440222c746f8fe451c0787874c872ca4440573f36c98fe451c0edb60bcd75ca4440e5c5d33c91e451c011a7936c75ca4440030d912e91e451c02f641af274ca44409e7296a391e451c04173e7d374ca44407a9cb34f91e451c0ae1ba50172ca44406e1fa80991e451c07892191472ca4440334c12f090e451c090c07a3771ca444021b30ea290e451c085b69c4b71ca4440bc1bb05090e451c05095a58c6eca4440b1451cfc8ee451c05c29bae46eca4440340d2f2d8fe451c08bd5308d70ca4440346cefae8ee451c03705e8ad70ca4440228b34f18ee451c024a82be972ca4440",-71.57130345714286,41.58161264285714)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.B.c=T(0,-5.25)  # stage-5: openings proud; outward from mill centre, not footprint centroid
    # stage-1 massing: mill block + FULL-LENGTH clerestory monitor on the ridge
    s.band(-4.5,4.5,-12.0,1.5,0,6.0,mat='wall',off=0.015); s.roof_gable(-4.5,4.5,-12.0,1.5,6.0,8.9,axis='v',over=0.28)
    # stage-7: monitor lowered/narrowed to documented clerestory strip (was stacked-block tall)
    s.band(-1.65,1.65,-11.3,1.0,7.55,8.95,mat='wall',off=0.02); s.roof_gable(-1.65,1.65,-11.3,1.0,8.95,9.55,axis='v',over=0.2)
    # one-storey wheelhouse link, then differentiated L-shaped 1915 shingled addition
    s.band(-1.8,1.8,1.5,3.4,0,2.6,mat='accent',off=0.015); s.roof_shed_v(-1.8,1.8,1.5,3.4,3.3,2.7)
    s.band(-5.0,3.5,3.4,11.5,0,5.0,mat='accent',off=0.015); s.roof_gable(-5.0,3.5,3.4,11.5,5.0,7.3,axis='v',mat='roof',gable='accent')
    s.band(-5.0,0.5,11.5,14.2,0,4.2,mat='accent',off=0.015); s.roof_hip(-5.0,0.5,11.5,14.2,4.2,5.9,1.6)
    # stage-2 identity/openings
    s.win(((-1.1,-12.0),(1.1,-12.0)),0.5,2.0,0.35,2.9,'door'); s.win(((-1.1,-12.0),(1.1,-12.0)),0.5,2.0,3.5,5.9,'door')  # stacked centre double-leaf doors
    s.box(-1.02,1.02,-12.14,-12.0,0.38,2.88,mat='accent'); s.box(-1.02,1.02,-12.14,-12.0,3.53,5.88,mat='accent')
    for u in (-3.15,3.15):
        s.win(((u-0.6,-12.0),(u+0.6,-12.0)),0.5,1.05,1.25,3.15,mat='roof'); s.win(((u-0.6,-12.0),(u+0.6,-12.0)),0.5,1.05,3.95,5.8,mat='roof')
    for v in (-10.8,-8.6,-6.4,-4.2,-2.0,0.2):  # six bays deep, both sides
        s.win(((4.5,v-0.6),(4.5,v+0.6)),0.5,1.05,1.25,3.15,mat='roof'); s.win(((4.5,v-0.6),(4.5,v+0.6)),0.5,1.05,3.95,5.8,mat='roof')
        s.win(((-4.5,v-0.6),(-4.5,v+0.6)),0.5,1.05,3.95,5.8,mat='roof')
        s.win(((-4.62,v-0.5),(-4.62,v+0.5)),0.5,0.9,0.75,2.05,mat='roof')  # 8/8 basement, full storey west
    for v in (-10.2,-8.1,-6.0,-3.9,-1.8,0.3):  # clerestory 5/5 windows, both monitor sides
        s.win(((1.65,v-0.55),(1.65,v+0.55)),0.5,0.95,7.98,8.8,mat='roof'); s.win(((-1.65,v-0.55),(-1.65,v+0.55)),0.5,0.95,7.98,8.8,mat='roof')
    s.win(((1.8,2.0),(1.8,3.0)),0.5,0.85,0.9,2.3,mat='roof')  # wheelhouse opening
    for v in (4.8,7.0,9.2,11.0):
        s.win(((3.5,v-0.6),(3.5,v+0.6)),0.5,1.05,1.1,3.3,mat='roof'); s.win(((3.5,v-0.6),(3.5,v+0.6)),0.5,0.95,3.7,4.85,mat='roof')
        s.win(((-5.0,v-0.6),(-5.0,v+0.6)),0.5,1.05,1.1,3.3,mat='roof')
    s.win(((3.5,5.4),(3.5,6.6)),0.5,1.1,0.15,2.7,'door')
    for u in (-3.8,-1.2): s.win(((u-0.55,14.2),(u+0.55,14.2)),0.5,0.95,1.1,3.1,mat='roof')
    # stage-3 materials/refinement
    s.band(-4.5,4.5,-12.0,1.5,0,1.35,mat='accent',off=0.03)  # uncoursed fieldstone basement
    s.seg((-4.62,1.5),(-4.62,-12.0),0,2.6,'accent',off=0.01)  # full storey exposed on west (slope)
    for _h in (0.62,1.28,1.94): s.box(-4.7,-4.6,-11.9,1.4,_h,_h+0.07,mat='roof'); s.box(-4.4,4.4,-12.12,-12.02,_h,_h+0.07,mat='roof')  # stage-7: fieldstone coursing joints, west+front basement
    s.band(-4.5,4.5,-12.0,1.5,5.82,6.05,mat='trim',off=0.04)
    for u in (-1.48,1.18): s.box(u,u+0.32,-12.24,-12.0,0.2,6.05,mat='trim')  # two-storey paneled pilasters
    s.box(-1.55,1.55,-12.26,-12.0,3.02,3.34,mat='trim'); s.box(-1.55,1.55,-12.26,-12.0,5.9,6.12,mat='trim')
    s.box(4.52,4.74,-0.7,1.25,0.3,3.25,mat='accent'); s.box(4.52,4.78,-0.85,1.4,3.3,3.48,mat='trim')  # sliding door, rear east side
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/total 9.55m (monitor ridge) from documented storeys/form and nomination photos; Overture height 5.093996047973633.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-7 (texture/colour from stage-5): explicit documented wall base colour (near-white texture x
    # baseColorFactor) so walls do not render as default beige
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=7,texture_from_stage=5,wall_color_from_stage=5,wall_color=WALL+[1]))
if __name__=="__main__":
    main()
