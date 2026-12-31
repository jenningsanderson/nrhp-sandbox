#!/usr/bin/env python3
"""Wrathall, James and Penninah, House (5 N. Center St., Grantsville).
Evidence: Two-story brick Queen Anne central-block-with-projecting-bays ~40x40ft, sandstone foundation/lintels, octagonal bay north + projecting square turret south on east facade, Eastlake entrance/second porch center, central truncated pyramidal roof eyebrow dormer, slender turret roof 10-12ft above main fish-scale shingles, dentilated cornice, tall narrow 1/1 windows, NW frame addition. NPS Text Sec.7 + Photos viewed.
MATCH: Score 36.5 margin, 3.5m, 151.1m2; strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="05001629"; NAME='Wrathall, James and Penninah, House'; GERS="0397b2aa-705f-471d-9514-804cf1855d6f"
ANG=0; EAVE=6.6; TOTAL=12.1
WALL=[0.6, 0.27, 0.19, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.72, 0.64, 0.52, 1]; TEXTURE="brick"
ANCHOR=(-112.46999084999999, 40.60016)
FOOTPRINTS=[
 {'gersId': '0397b2aa-705f-471d-9514-804cf1855d6f', 'version': 5, 'outline': [[-112.4699199, 40.600103], [-112.4699199, 40.600217], [-112.4700618, 40.600217], [-112.4700618, 40.600103], [-112.4699199, 40.600103]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000558fea2a131e5cc0a19dd32cd04c4440558fea2a131e5cc06ac020e9d34c44405486167e151e5cc06ac020e9d34c44405486167e151e5cc0a19dd32cd04c4440558fea2a131e5cc0a19dd32cd04c4440",-112.46999084999999,40.60016)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-6.0,6.0,-6.3,6.3  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a,b,c,d,0,0.7,mat='trim'); s.walls(a+1,b-2,c+1,d-1,0.7,6.6)
    s.pyramid((a+b)/2-0.5,0,5.2,5.6,6.6,9.4)
    s.cyl(b-1.8,d-2.2,1.9,0.7,6.6,seg=8); s.cone(b-1.8,d-2.2,2.2,6.6,9.2,seg=8)
    s.walls(b-3.1,b+0.15,c-0.1,c+3.3,0.7,8.3); s.cone(b-1.48,c+1.6,2.45,8.3,12.1,seg=4)
    # identity: openings/features

    W(((b-2,c+1),(b-2,d-1)),[.5],1.2,0.7,3.6,'door')
    for seg in [((b-2,c+1),(b-2,d-1)),((a+1,d-1),(a+1,c+1))]:
        W(seg,[.22,.78],0.95,1.4,4.0); W(seg,[.22,.78],0.95,4.4,6.3)
    for seg in [((a+1,d-1),(b-2,d-1)),((b-2,c+1),(a+1,c+1))]:
        W(seg,[.3,.7],0.95,1.4,4.0); W(seg,[.3,.7],0.95,4.4,6.3)
    W(((b,c),(b,c+3.2)),[.5],0.9,1.6,4.2); W(((b,c),(b,c+3.2)),[.5],0.9,4.6,7.0)
    # materials/refinement

    s.band(a+1,b-2,c+1,d-1,6.25,6.6,off=0.17); s.band(a+1,b-2,c+1,d-1,0.7,1.05,mat='trim',off=0.12)
    s.box(b-2.4,b+0.6,c+4.2,d-3.8,3.7,3.95,mat='trim'); s.roof_hip(b-2.4,b+0.6,c+4.2,d-3.8,6.3,7.2,1.0,over=0.3)
    for v in (c+4.7,0,d-4.3):
        s.column(b+0.2,v,0.7,3.7,0.12); s.column(b+0.2,v,3.95,6.3,0.11)
    s.rail(((b+0.2,c+4.7),(b+0.2,d-4.3)),3.95,4.85,n=9)
    s.dormer(b-2.6,0,'E',7.0,w=1.3,h=1.2,depth=1.2)
    s.chimney(a+2.5,0,6.4,9.8,0.8,mat='accent')
    s.steps(((b-2,c+1),(b-2,d-1)),0.5,w=1.8,top=0.7,n=3)
    # Stage 5: turret raised (above), octagonal bay/porches enlarged, dentils, tall 1/1
    s.cyl(b-1.75,d-2.15,2.15,0.7,6.7,seg=8); s.cone(b-1.75,d-2.15,2.5,6.7,9.6,seg=8)
    W(((b+0.15,c-0.1),(b+0.15,c+3.3)),[.3,.7],0.85,1.6,4.2,'arch'); W(((b+0.15,c-0.1),(b+0.15,c+3.3)),[.3,.7],0.85,4.8,7.6,'arch')
    for seg in [((b-2,c+1),(b-2,d-1)),((a+1,d-1),(a+1,c+1))]:
        W(seg,[.5],0.92,1.4,4.0); W(seg,[.5],0.92,4.4,6.3)
    s.brackets(((b-1.85,c+1.2),(b-1.85,d-1.2)),6.25,n=12)
    s.rail(((b+0.35,c+4.5),(b+0.35,d-4.1)),0.7,1.6,n=10)
    s.dormer(-1.5,d-1,'N',7.0,w=1.25,h=1.15,depth=1.15)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m, main ridge 9.4, turret 11.4 from Sec.7 (10-12ft above main approx scaled); Overture ML 3.4 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
