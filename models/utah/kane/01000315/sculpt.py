#!/usr/bin/env python3
"""Johnson, William Derby, Jr., House (54 S. Main St., Kanab).
Evidence: Johnson House 1884-85, 54 S Main, Kanab: 1.5-story frame cross-wing connected to 2-story frame Italianate box, balloon frame drop siding, rock-faced sandstone foundation, intersecting gables + pyramidal roof portion in wood shingles, east/north/southwest porches, west porch-balcony and east balcony rebuilt, corbelled brick chimneys, double-hung windows with flat hoods, cream/mustard/maroon colors, French doors south. Text Section 7 + floor/site plans + Photos pp.1-16 viewed.
MATCH: DUPLICATE POINT: Johnson and Rider-Pugh share identical NRHP point and candidate list; same GERS cannot serve both. Johnson assigned nearest/larger L-shaped candidate 1efe5e75 (25.4 m, score 14.6, 216 m2) whose notch/cross-wing+box massing matches floor plan; Rider assigned next candidate by size (see 01000316). Identity held pending address-level verification.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='01000315'; NAME='Johnson, William Derby, Jr., House'; GERS='1efe5e75-b9cf-430c-90f0-5310e6a2106f'
ANG=0; EAVE=4.2; TOTAL=8.4
WALL=[0.92, 0.85, 0.68, 1]; ROOF=[0.52, 0.4, 0.24, 1]; ACCENT=[0.3, 0.17, 0.15, 1]; TEXTURE='clapboard'
ANCHOR=(-112.52887495, 37.047113216666666)
FOOTPRINTS=[
 {'gersId': '1efe5e75-b9cf-430c-90f0-5310e6a2106f', 'version': 2, 'outline': [[-112.5287748, 37.0470555], [-112.5287747, 37.0471878], [-112.5289652, 37.0471882], [-112.5289652, 37.0470961], [-112.5288848, 37.0470961], [-112.528885, 37.0470556], [-112.5287748, 37.0470555]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('01030000000100000007000000bb3c4272d7215cc068cc24ea05864240f1dcd671d7215cc096e2f43f0a86424037aeda90da215cc0e9e04f430a86424037aeda90da215cc073a2b83e078642407fd6a13fd9215cc073a2b83e0786424014967840d9215cc0fd8bfbea05864240bb3c4272d7215cc068cc24ea05864240',-112.52887495,37.047113216666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-8.3,2.3,-2.2,8.6,0,0.6,mat='trim'); s.box(-1.2,9.2,-6.7,2.3,0,0.6,mat='trim')
    s.walls(-8.0,2.0,-1.9,8.3,0.6,4.2)
    s.roof_gable(-8.0,2.0,-1.9,8.3,4.2,6.4,axis='u',over=0.45)
    s.roof_gable(-8.0,2.0,1.0,8.3,4.2,6.1,axis='v',over=0.4)
    s.walls(-0.9,8.9,-6.4,2.0,0.6,6.4)
    s.pyramid(4.0,-2.2,5.4,4.7,6.4,8.4)
 
    W((8.9,-6.4),(8.9,2.0),[0.15,0.38,0.62,0.85],1.0,1.1,3.3)
    W((8.9,-6.4),(8.9,2.0),[0.25,0.55,0.85],1.0,3.9,5.9)
    W((-8.0,8.3),(2.0,8.3),[0.2,0.45,0.72],1.0,1.1,3.3)
    W((-0.9,-6.4),(8.9,-6.4),[0.3,0.7],1.25,0.6,3.2,'door')
    W((-8.0,-1.9),(-8.0,8.3),[0.35,0.7],1.0,1.1,3.3)
    s.roof_hip(8.9,10.6,-4.5,1.5,3.4,4.05,0.7,over=0.25)
    for v in (-4.1,-1.5,1.1): s.column(10.35,v,0.6,3.4,0.13)
    s.rail(((10.35,-4.4),(10.35,1.4)),3.45,4.2,n=10)
    s.roof_hip(-8.0,0.0,8.3,9.9,3.2,3.8,0.6,over=0.25)
    for u in (-7.4,-4.0,-0.6): s.column(u,9.65,0.6,3.2,0.13)
    for v in (-5.0,4.5): s.dormer(-7.2,v,'W',4.0,w=1.15,h=1.4,depth=1.4)
 
    s.band(-0.9,8.9,-6.4,2.0,6.05,6.42,mat='accent',off=0.1)
    s.band(-8.0,2.0,-1.9,8.3,3.9,4.22,mat='trim',off=0.08)
    s.chimney(-3.0,3.2,5.6,7.0,0.7,mat='roof'); s.chimney(4.0,-2.2,7.4,8.7,0.7,mat='roof')
    s.brackets(((9.05,-6.4),(9.05,2.0)),6.0,n=8)
    s.steps(((8.9,-6.4),(8.9,2.0)),0.5,w=1.7,top=0.6,n=3)

    # stage-5: attach every porch/balcony to walls with decks + entablatures (no floating panels)
    s.box(8.9,10.6,-4.5,1.5,0.35,0.62,mat='trim'); s.box(8.9,10.6,-4.5,1.5,3.28,3.48,mat='trim')
    s.box(10.28,10.55,-4.5,1.5,3.05,3.32,mat='trim'); s.rail(((10.42,-4.4),(10.42,1.4)),0.62,1.5,n=12)
    s.box(-8.0,0.0,8.3,9.9,0.35,0.62,mat='trim'); s.box(-8.0,0.0,9.55,9.82,2.95,3.22,mat='trim')
    s.rail(((-7.8,9.68),(-0.2,9.68)),0.62,1.5,n=16)
    # southwest porch and west porch-balcony
    s.box(-8.0,-2.5,-3.7,-1.9,0.35,0.62,mat='trim'); s.roof_hip(-8.0,-2.5,-3.7,-1.9,3.2,3.85,0.65,over=0.22)
    for u in (-7.6,-5.2,-2.9): s.column(u,-3.45,0.62,3.2,0.15)
    s.rail(((-7.8,-3.48),(-2.7,-3.48)),0.62,1.5,n=12)
    s.box(-9.7,-8.0,-0.5,6.0,0.35,0.62,mat='trim'); s.roof_hip(-9.7,-8.0,-0.5,6.0,3.2,3.85,0.6,over=0.22)
    for v in (-0.1,2.7,5.6): s.column(-9.45,v,0.62,3.2,0.15)
    s.box(-9.7,-8.0,-0.5,6.0,3.45,3.64,mat='trim'); s.rail(((-9.5,-0.3),(-9.5,5.8)),3.64,4.44,n=13)
    # flat hoods over the regular double-hung rhythm; cream/mustard/maroon kept, glass darkened
    for v in (-5.14,-3.21,-1.19,0.74): s.box(8.88,9.22,v-0.65,v+0.65,3.32,3.52,mat='trim')
    for u in (-6.0,-3.5,-0.8): s.box(u-0.65,u+0.65,8.28,8.62,3.32,3.52,mat='trim')
    W((-8.0,-1.9),(-8.0,8.3),[0.52],1.0,1.1,3.3); W((-0.9,-6.4),(8.9,-6.4),[0.5],1.1,1.1,3.3)
    W((-8.0,8.3),(2.0,8.3),[0.5],1.05,0.6,3.2,'door')
    s.band(-0.9,8.9,-6.4,2.0,3.55,3.82,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Cross-wing eave 4.2/ridge 6.4, Italianate box eave 6.4/pyramidal top 8.4 m from photos (1.5 + 2 story); Overture height 3.4 m rejected as ML low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
