#!/usr/bin/env python3
"""Stewart--Woolley House (106 W 100 N, Kanab).
Evidence: Stewart-Woolley House 1872/enlarged 1889-1900, 106 W 100 N, Kanab: 1.5-story brick cross-wing, sandstone foundation, asphalt shingle roof, Gothic/Victorian details, gable dormers, hip knobs, balcony balustrades, bracketed gables over east entrance and two small balconies, box bay, square Tuscan porch columns, 2 corbelled brick chimneys, south porch original/north porch new, painted white, black shutters, double-hung windows. Text Section 7 + Photos pp.1-10 viewed.
MATCH: Point-in-footprint top candidate 6c39e3d0 (score 90, 173 m2), L-shaped cross-wing outline matching south+west oldest wings and north wing; margin large.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='01000314'; NAME='Stewart--Woolley House'; GERS='6c39e3d0-d228-4cc9-89bb-4b26022ae982'
ANG=0; EAVE=4.2; TOTAL=6.8
WALL=[0.93, 0.91, 0.87, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.18, 0.18, 0.18, 1]; TEXTURE='brick'
ANCHOR=(-112.5310545, 37.05015066666667)
FOOTPRINTS=[
 {'gersId': '6c39e3d0-d228-4cc9-89bb-4b26022ae982', 'version': 2, 'outline': [[-112.531067, 37.050223], [-112.531066, 37.050163], [-112.531114, 37.050162], [-112.531114, 37.050066], [-112.530982, 37.050067], [-112.530984, 37.050223], [-112.531067, 37.050223]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('01030000000100000007000000073f7100fd215cc0e6400fb56d8642401f813ffcfc215cc0103cbebd6b864240a81c93c5fd215cc040c05ab56b864240a81c93c5fd215cc01e520c9068864240f030ed9bfb215cc0eecd6f9868864240c1ac50a4fb215cc0e6400fb56d864240073f7100fd215cc0e6400fb56d864240',-112.5310545,37.05015066666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-5.6,6.7,-9.7,8.3,0,0.55,mat='trim')
    s.walls(-5.3,6.4,-9.4,1.3,0.55,4.2)
    s.walls(-1.0,6.3,1.3,8.0,0.55,4.2)
    s.roof_gable(-5.3,6.4,-9.4,1.3,4.2,6.6,axis='u',over=0.45)
    s.roof_gable(-1.0,6.3,1.3,8.0,4.2,6.4,axis='v',over=0.45)
    s.box(6.4,7.3,-6.5,-3.5,0.55,3.3,mat='wall')
    s.roof_hip(6.4,7.3,-6.5,-3.5,3.3,3.95,0.45,over=0.2)
 
    W((6.4,-9.4),(6.4,8.0),[0.18,0.42,0.68,0.88],1.0,1.0,3.2)
    W((6.4,-9.4),(6.4,8.0),[0.55],1.15,0.55,3.1,'door')
    W((-5.3,-9.4),(6.4,-9.4),[0.25,0.55,0.85],1.0,1.0,3.2)
    W((-1.0,8.0),(6.3,8.0),[0.3,0.7],1.0,1.0,3.2)
    W((-5.3,-9.4),(-5.3,1.3),[0.35,0.7],1.0,1.0,3.2)
    for v in (-7.0,-3.8,3.5): s.dormer(5.6,v,'E',4.0,w=1.2,h=1.45,depth=1.5)
    for v in (-6.0,-1.0): s.dormer(-4.5,v,'W',4.0,w=1.2,h=1.45,depth=1.5)
    s.roof_hip(-5.3,1.5,-11.0,-9.4,3.1,3.7,0.6,over=0.25)
    for u in (-4.8,-2.0,0.9): s.column(u,-10.75,0.55,3.1,0.15)
    s.rail(((6.55,-1.5),(6.55,1.3)),3.35,4.1,n=7)
    s.box(6.4,7.15,-1.5,1.3,3.2,3.38,mat='trim')
 
    s.band(-5.3,6.4,-9.4,1.3,3.95,4.22,mat='trim',off=0.08)
    s.chimney(0.5,-4.0,5.8,7.1,0.7,mat='wall'); s.chimney(2.6,4.6,5.6,6.9,0.7,mat='wall')
    s.brackets(((6.55,-9.4),(6.55,8.0)),4.05,n=10)
    s.steps(((6.4,-9.4),(6.4,8.0)),0.55,w=1.7,top=0.55,n=3)

    # stage-5: seated hip knobs on ridge ends (were floating at eave corners)
    for u,v,h in ((-5.0,-4.05,6.5),(6.1,-4.05,6.5),(2.65,7.7,6.3)):
        s.box(u-0.16,u+0.16,v-0.16,v+0.16,h,h+0.22,mat='trim'); s.cone(u,v,0.24,h+0.18,h+0.78,seg=8)
    # black shutters flanking the regular east double-hung rhythm
    for v in (-6.27,-2.09,2.43,5.91):
        for dv in (-0.82,0.82): s.box(6.42,6.6,v+dv-0.2,v+dv+0.2,1.0,3.2,mat='accent')
    for u in (-3.64,0.14,4.15):
        for du in (-0.82,0.82): s.box(u+du-0.2,u+du+0.2,-9.58,-9.4,1.0,3.2,mat='accent')
    # box bay read: windows on three faces + stone/trim bands
    W((7.3,-6.5),(7.3,-3.5),[0.5],1.1,1.1,3.0)
    W((6.4,-6.5),(7.3,-6.5),[0.5],0.55,1.1,3.0); W((6.4,-3.5),(7.3,-3.5),[0.5],0.55,1.1,3.0)
    s.band(6.4,7.3,-6.5,-3.5,3.05,3.32,mat='trim',off=0.07); s.band(6.4,7.3,-6.5,-3.5,0.55,0.85,mat='trim',off=0.07)
    # bracketed east-entrance gable on square Tuscan columns
    s.roof_gable(6.4,7.7,-0.95,1.35,3.35,4.2,axis='u',over=0.18)
    for v in (-0.7,1.1): s.box(7.32,7.6,v-0.14,v+0.14,0.55,3.35,mat='trim')
    s.brackets(((7.55,-0.9),(7.55,1.3)),3.3,n=5); s.box(6.4,7.65,-0.95,1.35,0.35,0.57,mat='trim')
    # north (new) porch with balcony balustrade over it; south (original) porch deck/rail/entablature
    s.box(-1.0,6.3,8.0,9.7,0.35,0.57,mat='trim'); s.roof_hip(-1.0,6.3,8.0,9.7,3.1,3.7,0.65,over=0.22)
    for u in (-0.7,1.6,3.9,6.0): s.box(u-0.15,u+0.15,9.32,9.62,0.57,3.1,mat='trim')
    s.rail(((-0.8,9.5),(6.1,9.5)),3.62,4.42,n=16); s.box(-1.0,6.3,8.0,9.7,3.45,3.64,mat='trim')
    s.box(-5.3,1.5,-11.0,-9.4,0.35,0.57,mat='trim'); s.box(-5.3,1.5,-11.05,-10.8,2.85,3.12,mat='trim')
    s.rail(((-5.1,-10.8),(1.3,-10.8)),0.57,1.45,n=15)
    W((-1.0,8.0),(6.3,8.0),[0.5],1.1,0.55,3.0,'door'); W((-5.3,1.3),(-1.0,1.3),[0.5],1.0,1.0,3.2)
    s.win(((-5.3,-9.4),(-5.3,1.3)),0.5,0.8,4.7,5.6,'arch'); s.win(((-1.0,8.0),(6.3,8.0)),0.5,0.8,4.6,5.5,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2/ridge 6.6 m, hip knobs 6.8, from photo proportion (1.5 story); Overture height 4.5 m near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
