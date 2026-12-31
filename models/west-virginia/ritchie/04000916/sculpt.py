#!/usr/bin/env python3
"""Ritchie County Courthouse (115 E. Main St., Harrisville).
Evidence: 2-story + raised basement ashlar sandstone Neo-Classical courthouse, flat roof, 2-story pedimented portico 4 fluted Corinthian columns, shield pediment, 2-story clock tower centre south with octagonal domed roof/cupola, urn finials, louvers, 11-bay main elevation 5 sash each side of entrance, balcony above, east 2 sash/story, west 8+6, rear 10 symmetric. Photo: long stone front, portico, domed clock tower.
MATCH: Name-sim 1.00 dist 14 m score 51.0, 898 m2 footprint incl. portico projection; accepted on name convergence.
Frame u at 178 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04000916"; NAME='Ritchie County Courthouse'; GERS="d35fed13-bff8-48f2-84db-fb8f45d1b1df"
ANG=178; EAVE=9.6; TOTAL=19.0
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.38, 0.39, 0.4, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="stone"
ANCHOR=(-81.051477375, 39.2102498)
FOOTPRINTS=[
 {'gersId': 'd35fed13-bff8-48f2-84db-fb8f45d1b1df', 'version': 2, 'outline': [[-81.0516717, 39.2104316], [-81.0516812, 39.2101987], [-81.0515394, 39.2101952], [-81.0515404, 39.2101722], [-81.0514181, 39.2101692], [-81.0514165, 39.2102066], [-81.0512803, 39.2102032], [-81.0512714, 39.2104217], [-81.0516717, 39.2104316]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003d68d1964e4354c0c105346cef9a43405bf4a9be4e4354c0b3147fcae79a4340265de96b4c4354c05ae322ade79a43400e1b1b704c4354c0a2c332ece69a43400a7b246f4a4354c0315008d3e69a4340637e6e684a4354c0a133c40ce89a434076db2a2d484354c0ddc13ef0e79a4340178ed607484354c032ef2719ef9a43403d68d1964e4354c0c105346cef9a4340",-81.051477375,39.2102498)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-17.2,17.5,-19.6,8.8,0,1.4,mat='trim')
    s.walls(-17.2,17.5,-19.6,4.6,1.4,9.6)  # main block, south front v=4.6
    s.box(-17.5,17.8,-19.9,4.9,9.6,9.85,mat='trim')  # stage 5: thinned/lightened flat-roof slab + cornice
    s.box(-5.4,5.1,4.6,8.8,1.4,2.0,mat='trim')  # portico
    for u in (-4.4,-1.5,1.5,4.4): s.column(u,8.3,2.0,8.9,r=0.3)
    s.roof_gable(-5.7,5.4,4.4,9.1,8.9,11.2,axis='v',over=0.25)
    s.walls(-1.9,1.9,-1.9,1.9,9.85,15.9)  # clock tower, narrowed+raised stage 5
    s.cyl(0,0,1.85,15.9,16.9,seg=8); s.cone(0,0,2.05,16.9,18.5,seg=8); s.cyl(0,0,0.55,18.5,19.0,seg=8)
    W(((-17.2,4.6),(17.5,4.6)),[0.07,0.16,0.25,0.34,0.42,0.58,0.67,0.76,0.85,0.94],1.05,2.0,5.2)
    W(((-17.2,4.6),(17.5,4.6)),[0.07,0.16,0.25,0.34,0.42,0.58,0.67,0.76,0.85,0.94],1.05,6.0,9.0)
    W(((-17.2,4.6),(17.5,4.6)),[0.5],1.9,1.4,5.0,'door'); W(((-17.2,4.6),(17.5,4.6)),[0.5],1.7,5.8,9.0,'door')
    W(((-17.2,-19.6),(17.5,-19.6)),[0.06,0.16,0.26,0.36,0.46,0.56,0.66,0.76,0.86,0.95],1.05,2.0,5.2)  # rear 10 symmetric
    W(((-17.2,-19.6),(17.5,-19.6)),[0.06,0.16,0.26,0.36,0.46,0.56,0.66,0.76,0.86,0.95],1.05,6.0,9.0)
    W(((17.5,-19.6),(17.5,4.6)),[0.3,0.7],1.05,2.0,5.2); W(((17.5,-19.6),(17.5,4.6)),[0.3,0.7],1.05,6.0,9.0)
    W(((-17.2,-19.6),(-17.2,4.6)),[0.07,0.19,0.31,0.43,0.55,0.67,0.79,0.92],1.0,2.0,5.2)  # west 8 first floor
    W(((-17.2,-19.6),(-17.2,4.6)),[0.1,0.26,0.42,0.58,0.74,0.9],1.0,6.0,9.0)  # west 6 second
    W(((-1.9,1.9),(1.9,1.9)),[0.5],1.5,13.4,15.2,'disc')  # clock front
    W(((-1.9,1.9),(1.9,1.9)),[0.5],1.0,10.6,12.4,'arch')  # louver front
    s.band(-17.2,17.5,-19.6,4.6,9.25,9.6,mat='trim',off=0.1)
    s.band(-17.2,17.5,-19.6,4.6,1.4,1.75,mat='trim',off=0.07)
    s.steps(((-5.4,8.8),(5.1,8.8)),0.5,w=4.0,top=2.0,n=6)
    # Stage-5 judge fixes: clocks/louvers/pilasters all tower faces, urn
    # finials, shield pediment, basement windows, balcony, lamps, coursing
    for seg in [((-1.9,-1.9),(1.9,-1.9)),((-1.9,-1.9),(-1.9,1.9)),((1.9,-1.9),(1.9,1.9))]:
        W(seg,[0.5],1.5,13.4,15.2,'disc'); W(seg,[0.5],1.0,10.6,12.4,'arch')
    for du,dv in [(-1.9,-1.9),(1.9,-1.9),(1.9,1.9),(-1.9,1.9)]:
        s.box(du-0.22,du+0.22,dv-0.22,dv+0.22,9.85,15.9,mat='trim')  # tower pilasters
        s.cyl(du*1.45,dv*1.45,0.28,9.85,10.75,mat='trim',seg=8); s.cone(du*1.45,dv*1.45,0.38,10.75,11.35,mat='trim',seg=8)  # urn finials
    W(((-5.4,9.05),(5.1,9.05)),[0.5],1.5,9.0,10.5,'disc')  # shield pediment
    W(((-17.2,4.6),(17.5,4.6)),[0.07,0.16,0.25,0.34,0.42,0.58,0.67,0.76,0.85,0.94],0.9,0.35,1.2)  # basement front
    W(((-17.2,-19.6),(17.5,-19.6)),[0.06,0.16,0.26,0.36,0.46,0.56,0.66,0.76,0.86,0.95],0.9,0.35,1.2)  # basement rear fixed
    W(((-17.2,-19.6),(-17.2,4.6)),[0.15,0.4,0.65,0.9],0.9,0.35,1.2)
    s.brackets(((-1.6,4.75),(1.6,4.75)),5.75,n=4); s.rail(((-1.7,5.15),(1.7,5.15)),5.75,6.55,n=8)  # balcony
    s.box(-1.8,1.8,4.6,5.3,5.55,5.8,mat='trim')
    for u in (-5.9,5.6): s.column(u,8.6,2.0,3.6,r=0.09,mat='accent'); s.cone(u,8.6,0.3,3.6,4.05,mat='accent',seg=8)  # step lamps
    for h in (3.4,5.2,7.0,8.8): s.band(-17.2,17.5,-19.6,4.6,h,h+0.09,mat='trim',off=0.05)  # ashlar coursing
    for u in (-4.4,-1.5,1.5,4.4): s.box(u-0.38,u+0.38,7.95,8.65,8.45,8.9,mat='trim')  # Corinthian capitals
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6 m / total 19.0 m from nomination description + photo proportion; Overture height 5.323289394378662 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
