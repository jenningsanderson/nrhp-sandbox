#!/usr/bin/env python3
"""Luce Hall (72001439), Newport, Newport County, RI.
Evidence: Completed 1892, timber/brick outer walls rock-faced granite ashlar, slate roofs, 210ft long 57ft deep, high basement plus two-and-one-half storeys and garrets, main front south; long oblong, centre section 13 bays widest capped by slightly truncated gable with slight gabled central projection, principal entrance under pedimented wooden porch with Tuscan columns up stone steps; terminal pavilions four bays hip-roofed with central gabled subsidiary entrances/porches; Flemish stepped-stone gables (three south, one north); low shed dormers all around; octagonal glazed cupola with high ogee roof at middle of centre range.
Match: Chosen 9b4e2ad3 v1 score115.0 point-in-footprint name-sim 1.00 'Luce Hall' area956m2, 64m length matches documented 210ft. Confident.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, sys
from pathlib import Path
REF="72001439"; NAME="Luce Hall"; GERS="9b4e2ad3-3fd0-44c3-87a9-53eee56c7eb8"
ANG=0; EAVE=11.0; TOTAL=17.5
WALL=[0.52, 0.48, 0.44]; ROOF=[0.3, 0.33, 0.38]; ACCENT=[0.15, 0.18, 0.22]; TRIM=[0.78, 0.74, 0.68]; TEXTURE="ashlar"
ANCHOR=(-71.32961345, 41.50743137)
FOOTPRINTS=[
 {'gersId': '9b4e2ad3-3fd0-44c3-87a9-53eee56c7eb8', 'version': 1, 'outline': [[-71.3295759, 41.5075032], [-71.3299298, 41.5075022], [-71.3299296, 41.507462], [-71.3299294, 41.5074284], [-71.3299291, 41.5073672], [-71.3298179, 41.5073675], [-71.3295478, 41.5073683], [-71.329284, 41.5073691], [-71.3291508, 41.5073695], [-71.3291515, 41.5075044], [-71.3295021, 41.5075033], [-71.3295759, 41.5075032]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000c0000002f0384c517d551c0c44e67ddf5c04440743ee1911dd551c0f3d203d5f5c04440df7e0a911dd551c03bfbca83f4c044404abf33901dd551c0e387ef69f3c04440eb9ff18e1dd551c013888d68f1c04440aa8889bc1bd551c0d2c6116bf1c0444000dea74f17d551c079c3c771f1c0444026c632fd12d551c01fc07d78f1c04440f15c84ce10d551c073bed87bf1c044407afb73d110d551c0be4978e7f5c04440a7ddf98f16d551c0590e3edef5c044402f0384c517d551c0c44e67ddf5c04440",-71.32961345,41.50743137)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.2])
def build():
    s=UVSculptor(PTS,T,_th)
    s.gable_panel_step=1.2

    s.walls(-26,38,-7.5,7.5,0,11.0)
    s.roof_gable(-14,26,-7.5,7.5,11.0,14.2,axis="u")
    s.roof_hip(-26,-13,-7.5,7.5,11.0,13.8,3.5)
    s.roof_hip(25,38,-7.5,7.5,11.0,13.8,3.5)
    s.walls(3,9,-8.6,-7.5,0,11.0)
    # --- identity/openings ---
    bays=[-24.5+i*3.05 for i in range(21)]
    for u in bays:
        if abs(u-6)>1.6:
            s.win(((-26,-7.5),(38,-7.5)),(u+26)/64,1.15,3.1,6.0)
        s.win(((-26,-7.5),(38,-7.5)),(u+26)/64,1.15,7.0,9.9)
        s.win(((-26,-7.5),(38,-7.5)),(u+26)/64,0.95,0.7,2.3)
        s.win(((38,7.5),(-26,7.5)),(38-u)/64,1.1,3.1,6.0)
        s.win(((38,7.5),(-26,7.5)),(38-u)/64,1.1,7.0,9.9)
    s.win(((-26,-8.6),(38,-8.6)),(6+26)/64,1.7,2.6,6.0,"door",mat="trim")
    for du in (-2.2,-0.75,0.75,2.2): s.column(6+du,-9.7,2.6,6.6,r=0.19)
    s.box(3.2,8.8,-10.1,-8.5,6.6,6.95,mat="trim")
    s.pyramid(6,-9.3,3.0,0.85,6.95,7.9,mat="trim")
    s.steps(((-26,-8.6),(38,-8.6)),0.5,w=3.4,top=2.6,n=6)
    for u in (-19.5,31.5):
        s.win(((-26,-7.5),(38,-7.5)),(u+26)/64,1.35,2.6,5.9,"door",mat="trim")
        for du in (-1.5,1.5): s.column(u+du,-8.7,2.6,6.1,r=0.16)
        s.box(u-2.0,u+2.0,-9.0,-7.5,6.1,6.4,mat="trim")
        s.pyramid(u,-8.25,2.1,0.8,6.4,7.2,mat="trim")
    for v in (-4.5,0,4.5):
        s.win(((38,-7.5),(38,7.5)),(v+7.5)/15,1.1,3.1,6.0)
        s.win(((38,-7.5),(38,7.5)),(v+7.5)/15,1.1,7.0,9.9)
        s.win(((-26,7.5),(-26,-7.5)),(7.5-v)/15,1.1,3.1,6.0)
        s.win(((-26,7.5),(-26,-7.5)),(7.5-v)/15,1.1,7.0,9.9)
    # --- materials/refinement ---
    s.band(-26,38,-7.5,7.5,0,2.55,mat="trim",off=0.14)
    s.band(-26,38,-7.5,7.5,10.7,11.05,mat="trim",off=0.16)
    for u in (-19.5,6,31.5):
        for i,w in enumerate((5.2,4.0,2.8,1.6)):
            s.box(u-w/2,u+w/2,-8.15,-7.45,11.0+i*0.85,11.85+i*0.85,mat="wall")
        s.win(((u-1.2,-8.15),(u+1.2,-8.15)),0.5,0.85,11.5,13.4,mat="accent")
    for u in bays[::2]:
        s.box(u-0.85,u+0.85,-6.9,-5.3,11.35,12.55,mat="wall")
        s.roof_shed_v(u-0.95,u+0.95,-7.0,-5.2,12.85,12.55)
        s.win(((u-0.85,-6.9),(u+0.85,-6.9)),0.5,0.95,11.55,12.4)
    s.cyl(6,0,2.35,13.9,16.3,mat="accent",seg=8)
    s.cyl(6,0,2.65,13.65,14.0,mat="trim",seg=8)
    s.cone(6,0,2.75,16.3,18.6,mat="roof",seg=8)
    s.cyl(6,0,0.16,18.5,19.3,mat="trim",seg=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0m/total 17.5m from documented storeys/form in nomination Section 7 and photos.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,
                    texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
