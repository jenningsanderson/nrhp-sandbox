#!/usr/bin/env python3
"""Old Colony House (66000014), Newport, Newport County, RI.
Evidence: 1739-41 Richard Munday brick Flemish bond, 'seven-bay front and a three-bay side, with two stories and a full attic, elevated on a basement of drafted granite', 80x40ft, gabled roof cut flat deck with two-story octagonal cupola, red brick rusticated sandstone quoins/belt course/segmental arches keystones, central white wood entrance two stories with balcony Chippendale balustrade broken segmental pediment gilded pineapple, granite stairs, truncated pediment octagonal clock flanked round windows, segmental dormers.
Match: Chosen 94cf5e3b v3 score143 named 'Old Colony House' point-in-footprint area336.7m2.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 102 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials, stage-5 judge fixes (candidate)."""
import json, sys
from pathlib import Path
REF="66000014"; NAME="Old Colony House"; GERS="94cf5e3b-6ed7-4d79-bb2b-47e70d76d3ba"
ANG=102; EAVE=10.6; TOTAL=18.45
WALL=[0.60,0.34,0.27]; ROOF=[0.36,0.40,0.44]; ACCENT=[0.30,0.40,0.50]; TRIM=[0.86,0.80,0.70]; TEXTURE="brick"
ANCHOR=(-71.31306425, 41.49034575)
FOOTPRINTS=[
 {'gersId': '94cf5e3b-6ed7-4d79-bb2b-47e70d76d3ba', 'version': 3, 'outline': [[-71.3130153, 41.4904682], [-71.3131769, 41.4904418], [-71.3131132, 41.4902233], [-71.3129516, 41.4902497], [-71.3130153, 41.4904682]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000050000007329537108d451c02f5d77a9c7be444036d71f170bd451c0b2cb01ccc6be44408a7cf20b0ad451c05c9e18a3bfbe4440c7ce256607d451c0d92f8e80c0be44407329537108d451c02f5d77a9c7be4440",-71.31306425,41.49034575)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th, gable_panel_step=1.4)

    # u north along 7-bay front, v west (facade is -v/east side)
    s.walls(-12,12,-6.2,6.2,1.4,10.6); s.walls(-12.2,12.2,-6.4,6.4,0,1.5)
    s.roof_gable(-12,12,-6.2,3.2,10.6,13.4,axis="u",over=0.3)
    s.box(-12,12,-3.2,3.2,13.15,13.5,mat="roof")
    # two-storey octagonal cupola on flat deck: windows, cornices, dome, finial
    s.box(-3.1,3.1,-3.1,3.1,13.35,13.6,mat="trim")
    s.cyl(0,0,2.35,13.6,15.05,mat="trim",seg=8); s.cyl(0,0,2.6,15.05,15.32,mat="trim",seg=8)
    s.cyl(0,0,1.95,15.32,16.55,mat="trim",seg=8); s.cyl(0,0,2.2,16.55,16.82,mat="trim",seg=8)
    s.cone(0,0,2.25,16.82,17.85,seg=8); s.cyl(0,0,0.09,17.8,18.45,mat="accent",seg=8); s.cyl(0,0,0.24,18.1,18.42,mat="accent",seg=10)
    # ==IDENT==
    for u in (-9,-6,-3,3,6,9):
        for h0,h1 in ((2.2,5.2),(6.4,9.4)):
            s.win(((12,-6.2),(-12,-6.2)),(12-u)/24,1.35,h0,h1,"arch")
            s.win(((-12,6.2),(12,6.2)),(u+12)/24,1.35,h0,h1,"arch")
    s.win(((12,-6.2),(-12,-6.2)),0.5,1.35,6.4,9.4,"arch")
    for v in (-3.8,0,3.8):
        for h0,h1 in ((2.2,5.2),(6.4,9.4)):
            s.win(((12,-6.2),(12,6.2)),(v+6.2)/12.4,1.35,h0,h1,"arch")
            s.win(((-12,6.2),(-12,-6.2)),(6.2-v)/12.4,1.35,h0,h1,"arch")
    s.win(((12,-6.2),(-12,-6.2)),0.5,2.0,1.5,5.0,"door")
    # two-storey white entrance: pilasters, balcony Chippendale rail, broken segmental pediment + pineapple
    for u in (-1.75,1.75):
        s.box(u-0.3,u+0.3,-6.62,-6.18,1.5,9.75,mat="trim"); s.box(u-0.42,u+0.42,-6.7,-6.14,9.45,9.85,mat="trim")
        s.box(u-0.42,u+0.42,-6.7,-6.14,5.0,5.4,mat="trim")
    s.box(-2.3,2.3,-8.05,-6.15,5.15,5.45,mat="trim")
    s.rail(((-2.25,-7.98),(2.25,-7.98)),5.45,6.4,n=11); s.rail(((-2.25,-7.98),(-2.25,-6.3)),5.45,6.4,n=5); s.rail(((2.25,-7.98),(2.25,-6.3)),5.45,6.4,n=5)
    for a,b in (((-2.25,-7.98),(-0.75,-7.98)),((-0.75,-7.98),(0.75,-7.98)),((0.75,-7.98),(2.25,-7.98))):
        s.B.poly(s.T(*a),s.T(*b),0.5,1.5,[(-.46,5.52),(-.36,5.52),(.46,6.32),(.36,6.32)],"trim",0.05)
        s.B.poly(s.T(*a),s.T(*b),0.5,1.5,[(-.46,6.32),(-.36,6.32),(.46,5.52),(.36,5.52)],"trim",0.05)
    for u in (-2.05,2.05): s.column(u,-7.82,1.5,5.15,r=0.17)
    for k in range(9):
        if k==4: continue
        u=-1.9+3.8*(k+0.5)/9; hh=9.85+0.5*(1-((k-4)/4.5)**2); s.box(u-0.24,u+0.24,-6.72,-6.2,hh,hh+0.3,mat="trim")
    s.cyl(0,-6.45,0.24,10.15,10.72,mat="trim",seg=10); s.cone(0,-6.45,0.3,10.72,11.12,mat="trim",seg=10)  # gilded pineapple (trim mat)
    s.steps(((12,-6.2),(-12,-6.2)),0.5,w=3.4,top=1.5,n=5)
    # truncated pediment panel on facade plane: octagonal clock flanked by round windows
    s.box(-3.7,3.7,-6.5,-6.12,10.6,12.75,mat="wall"); s.box(-3.9,3.9,-6.58,-6.08,12.75,13.02,mat="trim")
    s.box(-3.9,3.9,-6.58,-6.08,10.45,10.72,mat="trim")
    s.win(((-3.7,-6.52),(3.7,-6.52)),0.5,1.55,10.95,12.5,"disc",mat="trim")
    s.box(-0.07,0.07,-6.72,-6.6,11.72,12.32,mat="accent"); s.box(0,0.55,-6.72,-6.6,11.66,11.8,mat="accent")
    for u in (-2.65,2.65): s.win(((-3.7,-6.52),(3.7,-6.52)),(u+3.7)/7.4,1.05,11.15,12.2,"disc")
    for u in (-8,-4,4,8): s.dormer(u,-5.6,"S",10.75,w=1.25,h=1.55,depth=1.7)
    for seg in (((-1.05,-2.28),(1.05,-2.28)),((1.05,2.28),(-1.05,2.28)),((2.28,-1.05),(2.28,1.05)),((-2.28,1.05),(-2.28,-1.05))):
        s.win(seg,0.5,1.05,13.85,14.9,"arch")
    for seg in (((-0.85,-1.9),(0.85,-1.9)),((0.85,1.9),(-0.85,1.9)),((1.9,-0.85),(1.9,0.85)),((-1.9,0.85),(-1.9,-0.85))):
        s.win(seg,0.5,0.85,15.55,16.4,"arch")
    # ==MAT==
    s.band(-12,12,-6.2,6.2,5.55,6.15,mat="trim",off=0.15)
    s.band(-12,12,-6.2,6.2,10.3,10.7,mat="trim",off=0.15)
    for u in (-12,12):
        for v in (-6.2,6.2): s.box(u-0.45,u+0.45,v-0.45,v+0.45,1.4,10.6,mat="trim")

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.6m/total 17.5m from documented stories/form; see README.',photo_credit="NRHP nomination Text/Photos (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
                    texture_from_stage=5,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
