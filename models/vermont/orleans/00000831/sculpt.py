#!/usr/bin/env python3
"""House at 68 Highland Avenue (00000831), Newport, Orleans County, VT.
Evidence: c.1919 four-story 3x3-bay rectangular wood-frame flat-roofed apartment building, poured concrete foundation, pressed-metal siding imitating rusticated stone.
Evidence: Recessed four-story porch on east facade, 6/1 sash, wide cottage windows with leaded transoms in centre bay, bracketed roof cornice, parapet on south/west/north, brick chimney east roof.
Evidence: Photos: south facade 3 bays x 3 visible stories, east facade stacked screened porches.
Match: Chosen 1d17c4a1 score57.7 name-sim 1.00 dist7.3m, 12.5x10.6m rectangle = 3x3-bay block; neighbours rejected by name/distance.
Footprint problem: none
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 66 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round applied 2026-12-30 (see README); this clean script
builds only the stage-5 candidate."""
import sys
from pathlib import Path
REF="00000831"; NAME='House at 68 Highland Avenue'; GERS="1d17c4a1-5020-4c84-b920-2322073ea138"
ANG=66; EAVE=12.2; TOTAL=12.9
WALL=[0.72, 0.68, 0.6]; ROOF=[0.3, 0.29, 0.28]; ACCENT=[0.15, 0.18, 0.22]; TEXTURE="ashlar"
ANCHOR=(-72.221303175, 44.932621675)
FOOTPRINTS=[
 {'gersId': '1d17c4a1-5020-4c84-b920-2322073ea138', 'version': 2, 'outline': [[-72.2213965, 44.9325893], [-72.221274, 44.932551], [-72.2212099, 44.9326541], [-72.2213323, 44.9326923], [-72.2213965, 44.9325893]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000babc395c2b0e52c0bd0c10165f774640205d6c5a290e52c0116dc7d45d7746404b83914d280e52c07bfda435617746401a83f34e2a0e52c092dd167662774640babc395c2b0e52c0bd0c10165f774640",-72.221303175,44.932621675)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing / footprint lock
    s.walls(-6.3,6.3,-5.3,5.3,0,12.2,sides="NSW")  # east wall built below
    s.seg((6.3,-5.3),(6.3,-3.6),0,12.2)  # east flush bay, south of porch
    s.seg((6.3,3.6),(6.3,5.3),0,12.2)  # east flush bay, north of porch
    s.seg((4.0,-3.6),(4.0,3.6),0,12.2)  # inset porch back wall
    s.seg((4.0,-3.6),(6.3,-3.6),0,12.2); s.seg((6.3,3.6),(4.0,3.6),0,12.2)
    s.box(-6.45,6.45,-5.45,5.45,12.2,12.42,mat="roof")  # shallow flat roof
    s.band(-6.3,6.3,-5.3,5.3,11.7,12.2,mat="trim",off=0.14)
    # identity / openings
    for h0 in (1.0,4.15,7.3,9.85):  # top sash clears the cornice
        W(((-6.3,-5.3),(6.3,-5.3)),(0.18,0.82),1.05,h0,h0+1.75)
        W(((-6.3,-5.3),(6.3,-5.3)),(0.5,),1.9,h0,h0+1.85)  # cottage window
        W(((-6.3,5.3),(6.3,5.3)),(0.25,0.5,0.75),1.05,h0,h0+1.75)
        W(((-6.3,-5.3),(-6.3,5.3)),(0.22,0.5,0.78),1.05,h0,h0+1.75)
        W(((6.3,3.6),(6.3,5.3)),(0.5,),0.7,h0+0.3,h0+1.5)  # flush east bay
        W(((6.3,-5.3),(6.3,-3.6)),(0.5,),0.7,h0+0.3,h0+1.5)
    for lvl in range(4):  # recessed screened east porch, flush at u=6.3
        z=0.35+lvl*3.05
        s.box(4.0,6.3,-3.6,3.6,z,z+0.22,mat="trim")  # porch floor
        s.box(6.08,6.32,-3.6,3.6,z+0.22,z+1.12,mat="wall")  # lower apron
        for v0,v1 in ((-3.6,-1.2),(-1.2,1.2),(1.2,3.6)):  # screen bays
            s.box(6.14,6.3,v0+0.09,v1-0.09,z+1.12,z+2.78,mat="accent")
        for v in (-3.6,-1.2,1.2,3.6): s.column(6.22,v,z+0.22,z+3.05,r=0.1)
        # porch-back wall: paired sash + paneled door each level
        W(((4.0,-3.6),(4.0,3.6)),(0.24,0.52),1.0,z+0.85,z+2.6)
        s.win(((4.0,-3.6),(4.0,3.6)),0.82,1.05,z+0.22,z+2.45,"door")
    s.win(((4.0,-3.6),(4.0,3.6)),0.5,1.2,0.3,2.6,"door")
    # materials / refinement
    s.brackets(((-6.3,-5.3),(6.3,-5.3)),11.7,n=10); s.brackets(((-6.3,5.3),(6.3,5.3)),11.7,n=10)
    s.chimney(4.5,2.5,12.4,13.7,w=0.8,mat="accent")
    s.band(-6.3,6.3,-5.3,5.3,0,0.7,mat="trim",off=0.08)
    s.steps(((6.3,-3.6),(6.3,3.6)),0.5,w=2.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.2m from documented four stories; Overture height 4.86m rejected as ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
