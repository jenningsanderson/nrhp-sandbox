#!/usr/bin/env python3
"""Johnson, Alex and Mary Alice, House (5 W. Main St., Grantsville).
Evidence: 1900 1.5-story brick Queen Anne crosswing with square tower at wing intersection, round-arch tower windows brick voussoirs, paired windows four gable ends + two dormers, dentil cornice house+tower, octagonal shingle lozenge gable trim, east porch, rear porch replaced concrete/metal columns. Photos viewed: tower pyramidal roof, wrap porch, gables.
MATCH: Score 40.4 named 'Alex and Mary Alice Johnson House', 18.6m, 189.6m2; strong match. Johnson Hall dup candidate rejected (separate record north).
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="95001433"; NAME='Johnson, Alex and Mary Alice, House'; GERS="b46717c9-c564-40f4-a498-7485f7ff87aa"
ANG=0; EAVE=5.6; TOTAL=12.3
WALL=[0.6, 0.28, 0.2, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-112.46413907499999, 40.5995644)
FOOTPRINTS=[
 {'gersId': 'b46717c9-c564-40f4-a498-7485f7ff87aa', 'version': 2, 'outline': [[-112.4640819, 40.5996504], [-112.4641999, 40.5996496], [-112.4641968, 40.5994792], [-112.4640777, 40.5994784], [-112.4640819, 40.5996504]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000098ca9184b31d5cc044842458c14c44409d537f73b51d5cc09d876e51c14c44401aba7e66b51d5cc0ed5003bcbb4c44406313f472b31d5cc047544db5bb4c444098ca9184b31d5cc044842458c14c4440",-112.46413907499999,40.5995644)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-5.1,5.2,-9.5,9.5  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a+1,b-1,c+3,d-3,0,5.6); s.roof_gable(a+1,b-1,c+3,d-3,5.6,8.4,axis='u',over=0.5)
    s.walls(a+3,b-3,c,d,0,5.6); s.roof_gable(a+3,b-3,c,d,5.6,8.4,axis='v',over=0.5)
    s.walls(-2.35,2.35,-2.35,2.35,0,9.3); s.pyramid(0,0,3.05,3.05,9.3,12.3)
    # identity: openings/features

    W(((b-1,c+3),(b-1,d-3)),[.5],1.2,0.3,3.4,'door')
    for seg in [((b-1,c+3),(b-1,d-3)),((a+1,d-3),(a+1,c+3)),((a+3,d),(b-3,d)),((b-3,c),(a+3,c))]:
        W(seg,[.24,.76],1.0,1.3,3.9); W(seg,[.38,.62],0.85,4.5,6.2)
    W(((2.2,-2.2),(2.2,2.2)),[.5],0.95,4.8,6.8,'arch'); W(((-2.2,2.2),(2.2,2.2)),[.5],0.95,1.5,3.9,'arch')
    # materials/refinement

    s.band(a+1,b-1,c+3,d-3,5.25,5.65,off=0.17); s.band(-2.2,2.2,-2.2,2.2,7.0,7.45,off=0.16)
    s.roof_hip(b-1.4,b+1.6,c+4,d-4,3.5,4.5,1.2,over=0.3)
    for v in (c+4.6,0,d-4.6): s.column(b+1.1,v,0.3,3.5,0.12)
    s.rail(((b+1.1,c+4.6),(b+1.1,d-4.6)),0.5,1.35,n=11)
    s.dormer(0,d-3,'N',6.0,w=1.4,h=1.6,depth=1.3); s.dormer(0,c+3,'S',6.0,w=1.4,h=1.6,depth=1.3)
    s.chimney(a+3,0,5.8,9.2,0.8,mat='accent')
    s.steps(((b-1,c+3),(b-1,d-3)),0.5,w=1.9,top=0.5,n=3)
    # Stage 5: square tower raised (above) + round-arch windows, wrap porch, paired gables, dormers
    for seg in [((2.35,-2.35),(2.35,2.35)),((-2.35,2.35),(2.35,2.35)),((-2.35,-2.35),(-2.35,2.35)),((2.35,-2.35),(-2.35,-2.35))]:
        W(seg,[.5],0.98,4.7,6.9,'arch'); W(seg,[.5],0.92,1.5,3.9,'arch')
    s.band(-2.35,2.35,-2.35,2.35,8.8,9.35,off=0.2); s.brackets(((2.55,-2.2),(2.55,2.2)),8.8,n=8)
    s.roof_hip(b-1.5,b+1.85,c+3.6,d-3.6,3.55,4.65,1.25,over=0.3)
    for v in (c+4.3,0,d-4.3): s.column(b+1.45,v,0.3,3.55,0.13)
    s.rail(((b+1.45,c+4.3),(b+1.45,d-4.3)),0.3,1.2,n=12)
    for seg in [((b-1,c+3),(b-1,d-3)),((a+1,d-3),(a+1,c+3)),((a+3,d),(b-3,d)),((b-3,c),(a+3,c))]:
        W(seg,[.5],0.98,1.3,3.9); W(seg,[.5],0.88,4.5,6.25)
    s.band(a+1,b-1,c+3,d-3,5.2,5.62,mat='accent',off=0.18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m, ridge 8.4, tower 10.2 from photos; Overture ML 5.2 approx eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
