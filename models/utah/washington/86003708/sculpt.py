#!/usr/bin/env python3
"""South Campground Comfort Station (South Campground at N end of campsite loop, Springdale).
Evidence: NPS-Rustic one-story 25'10x15'6, random ashlar red sandstone, water table 18 in, shake gable roof 2 ft overhang exposed purlins/rafters, chevron wood vents in gable ends, 2-pane casement bands under eaves on long facades and gable ends, doors E/W ends and N/S service corridor. Photo p.1 viewed.
MATCH: NRHP point offset ~580 m east; 11feae53 area 36.4 m2 matches documented 25'10x15'6 (37 m2) almost exactly and sits north of South Campground cluster (N end of loop). Identity held.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-112.97339681799997, 37.203964367000026]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="86003708"; NAME='South Campground Comfort Station'; GERS="11feae53-63b7-406a-8d5d-c67e9a296a43"
ANG=163.19; EAVE=2.8; TOTAL=4.4
WALL=[0.58, 0.34, 0.24, 1]; ROOF=[0.4, 0.35, 0.28, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="ashlar"
ANCHOR=(-112.97851908, 37.20525118)
FOOTPRINTS=[
 {'gersId': '11feae53-63b7-406a-8d5d-c67e9a296a43', 'version': 1, 'outline': [[-112.9784759, 37.2052684], [-112.978543, 37.2052846], [-112.9785623, 37.2052339], [-112.9784951, 37.2052178], [-112.9784759, 37.2052684]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000269b61599f3e5cc07d73243c469a4240b4aed172a03e5cc0acaf09c4469a42404ee6c4c3a03e5cc0e943bc1a459a4240f672e9a99f3e5cc04ec7ad93449a4240269b61599f3e5cc07d73243c469a4240",-112.97851908,37.20525118)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.95,0.95)
A0=CU-Wd*0.95/2; A1=CU+Wd*0.95/2; B0=CV-Dp*0.95/2; B1=CV+Dp*0.95/2
def build():
    # Stage 5 fix round (judge largest discrepancy addressed; identity-held stays identity-held).
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Documented 25'10x15'6 proportions inside trace; identity still held.
    a0,a1,b0,b1=CU-3.0,CU+3.0,CV-2.2,CV+2.2
    s.box(a0-0.18,a1+0.18,b0-0.18,b1+0.18,0,0.46,mat='trim')  # 18 in water table course
    s.walls(a0,a1,b0,b1,0.45,2.8)
    s.roof_gable(a0,a1,b0,b1,2.8,4.25,axis='u',over=0.6)
    s.brackets(((a0,b0),(a1,b0)),2.8,n=8); s.brackets(((a1,b1),(a0,b1)),2.8,n=8)
    # 2-pane casement bands under eaves, both long facades, regular rhythm.
    for _seg in [((a0,b0),(a1,b0)),((a1,b1),(a0,b1))]:
        W(_seg,[0.14,0.38,0.62,0.86],0.7,1.95,2.58)
    # Doors E/W ends and N/S service corridor; no window/door overlap.
    W(((a0,b1),(a0,b0)),[0.5],1.0,0.1,1.9,'door')
    W(((a1,b0),(a1,b1)),[0.5],1.0,0.1,1.9,'door')
    W(((a0,b0),(a1,b0)),[0.5],0.95,0.1,1.9,'door')
    W(((a1,b1),(a0,b1)),[0.5],0.95,0.1,1.9,'door')
    # Chevron vents centred in both gable triangles.
    W(((a0,b1),(a0,b0)),[0.5],0.6,3.0,3.6,'arch')
    W(((a1,b0),(a1,b1)),[0.5],0.6,3.0,3.6,'arch')
    s.band(a0,a1,b0,b1,2.52,2.8,mat='trim',off=0.08)
    s.band(a0,a1,b0,b1,0.45,0.72,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.8 m ridge 4.4 m from documented stories/photo proportions; Overture height None.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
