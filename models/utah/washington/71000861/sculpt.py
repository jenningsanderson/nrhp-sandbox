#!/usr/bin/env python3
"""Wells Fargo and Company Express Building (Main St., Silver Reef).
Evidence: c.1877 one-story red sandstone express building, tooled range ashlar front, coursed rubble sides, single-slope roof with parapet front and sides, four segmental-arched front doorways (paired glazed six-light doors, transoms, arched glass above), steel shutters, basement stable below; photo p.1 viewed: five arched bays, WELLS FARGO sign band, stepped parapet.
MATCH: Candidate a996af49 named 'Wells Fargo and Company Express Building', point-in, score 115.0, 228 m2; accepted.
Frame: u at -6 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="71000861"; NAME='Wells Fargo and Company Express Building'; GERS="a996af49-c515-48c9-90fb-353c22c99706"
ANG=-6; EAVE=5.4; TOTAL=5.9
WALL=[0.72, 0.52, 0.42, 1]; ROOF=[0.55, 0.48, 0.42, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-113.36741635, 37.253045625)
FOOTPRINTS=[
 {'gersId': 'a996af49-c515-48c9-90fb-353c22c99706', 'version': 2, 'outline': [[-113.3673177, 37.2531091], [-113.3675297, 37.2530909], [-113.367515, 37.2529822], [-113.367303, 37.2530003], [-113.3673177, 37.2531091]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007c2f192282575cc0f66805e165a04240c2734a9b85575cc02535594865a042408672a25d85575cc02dbc81b861a04240412e71e481575cc06830575062a042407c2f192282575cc0f66805e165a04240",-113.36741635,37.253045625)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_wa1_panelized',False):
        install_panelization(Builder,[True,2.2]); Builder._wa1_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0+0.4,U1-0.4,V0+0.4,V1-0.4,0,0.8,mat='trim')
    s.walls(U0+0.4,U1-0.4,V0+0.4,V1-0.4,0.8,5.4)
    # documented single-slope roof behind front/side parapet, kept near-flat
    s.roof_shed_v(U0+0.4,U1-0.4,V0+0.4,V1-0.4,5.75,5.15,over=0.05)
    s.band(U0+0.4,U1-0.4,V0+0.4,V1-0.4,5.4,6.05,mat='wall',off=0.02)
    s.band(U0+0.4,U1-0.4,V0+0.4,V1-0.4,5.93,6.05,mat='trim',off=0.09)
    # front (v-) five segmental arches: glazed doors + windows, sign band
    W((U0+0.9,V0+0.4),(U1-0.9,V0+0.4),[0.08,0.29,0.71,0.92],1.7,0.8,4.3,'arch')
    W((U0+0.9,V0+0.4),(U1-0.9,V0+0.4),[0.5],1.9,0.8,4.3,'arch')
    s.box(CU-3.2,CU+3.2,V0+0.18,V0+0.42,4.55,5.15,mat='trim')
    W((U0+0.9,V1-0.4),(U1-0.9,V1-0.4),[0.2,0.8],1.6,0.8,4.1,'arch')
    W((U0+0.9,V1-0.4),(U1-0.9,V1-0.4),[0.5],1.2,0.8,3.2,'door')
    # coursed-rubble sides: small square windows, no invented arches
    W((U0+0.4,V0+0.9),(U0+0.4,V1-0.9),[0.25,0.5,0.75],0.95,2.0,3.6)
    W((U1-0.4,V0+0.9),(U1-0.4,V1-0.9),[0.25,0.5,0.75],0.95,2.0,3.6)
    # steel shutters flanking front arches (dark accent panels)
    for uu in (U0+2.2,U0+5.6,CU-1.6,CU+1.6,U1-5.6,U1-2.2):
        s.box(uu-0.32,uu+0.32,V0+0.28,V0+0.44,0.9,4.1,mat='accent')
    # stepped parapet blocks at front corners/center
    for uu in (U0+1.0,CU,U1-1.0):
        s.box(uu-0.8,uu+0.8,V0+0.3,V0+0.9,6.0,6.32,mat='wall')
        s.box(uu-0.88,uu+0.88,V0+0.24,V0+0.96,6.28,6.4,mat='trim')
    s.band(U0+0.4,U1-0.4,V0+0.4,V1-0.4,5.05,5.4,mat='trim',off=0.08)
    s.band(U0+0.4,U1-0.4,V0+0.4,V1-0.4,0.8,1.15,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 5.4 m one tall story + basement from photo vs 19 m frontage.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
