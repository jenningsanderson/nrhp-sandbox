#!/usr/bin/env python3
"""Kimball Public Library (85000568), Randolph, Orange County, VT.
Evidence: 1902 Kimball Public Library, 60x35ft 7x5 bay 1.5-story brick classical, sandstone trim, eaves-front west to Main St, entrance recessed behind wide semicircular arch in projecting central pavilion, Palladian windows gable ends north/south, large copper dome iron cresting center slate roof, rusticated granite raised basement, red pressed brick, sandstone quoins/frieze name (plain band), bank of 4 windows above arch with Ionic colonnettes, date 1902, modillioned pediment bulls-eye, five first-floor windows each side elevation, basement windows (Sec.7). Photos 1-3 viewed.
Match: named 'Kimball Public Library', score 56.9, 8.1m, area 208m2 vs documented 195m2; nearer unnamed ca048fbe (0.7m, 139m2) explicitly rejected by name/size - it is adjacent massing between library and Chandler; Chandler footprint rejected.
Footprint problem: none.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -69.0 deg; front at -v.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import math, sys
from pathlib import Path
REF='85000568'; NAME='Kimball Public Library'; GERS='f4c58288-fd57-4b7f-a7e7-242777479ee8'
ANG=-69.0; EAVE=6.4; TOTAL=13.8
WALL=[0.48, 0.22, 0.17]; ROOF=[0.32, 0.34, 0.38]; ACCENT=[0.18, 0.30, 0.26]  # red pressed brick; accent=copper patina/dark glass, trim=sandstone
TEXTURE='brick'
ANCHOR=(-72.6655217, 43.925247925)
FOOTPRINTS=[
 {'gersId': 'f4c58288-fd57-4b7f-a7e7-242777479ee8', 'version': 2, 'outline': [[-72.6654855, 43.9253399], [-72.665613, 43.9253164], [-72.6655958, 43.925268], [-72.6656069, 43.925266], [-72.6655861, 43.9252074], [-72.665575, 43.9252095], [-72.6655546, 43.9251521], [-72.6654271, 43.9251756], [-72.665447, 43.9252317], [-72.6654414, 43.9252327], [-72.6654612, 43.9252884], [-72.6654668, 43.9252874], [-72.6654855, 43.9253399]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb('0103000000010000000d000000959d7e50972a52c08a17b08971f64540b7b24467992a52c0ea398ec470f64540b856201f992a52c086048c2e6ff645407cdfae4d992a52c0e50cc51d6ff64540050b71f6982a52c0338232326df645404182e2c7982a52c06939d0436df64540f32c5272982a52c0b1a94e626bf64540d1178c5b962a52c0528770276cf645402a8e03af962a52c07a5c0afe6df64540e3998697962a52c04bd86d066ef6454071b092ea962a52c020afacd96ff64540b9a40f02972a52c0503349d16ff64540959d7e50972a52c08a17b08971f64540',-72.6655217,43.925247925)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9.15,9.15,-5.35,5.35,0,6.4)
    s.roof_gable(-9.15,9.15,-5.35,5.35,6.4,10.0,axis="u")
    s.walls(-3.4,3.4,-7.0,-5.35,0,8.2)
    s.roof_gable(-3.4,3.4,-7.0,-4.8,8.2,10.8,axis="v")
    s.win(((-3.4,-7.0),(3.4,-7.0)),0.5,3.35,1.6,5.95,"arch",mat="trim")  # sandstone archivolt
    s.win(((-3.4,-7.0),(3.4,-7.0)),0.5,2.85,1.6,5.7,"arch")  # recessed semicircular entrance arch
    s.win(((-3.4,-7.0),(3.4,-7.0)),0.5,1.65,1.6,4.15,"door")
    for u in (-1.28,1.28): s.win(((-3.4,-7.0),(3.4,-7.0)),(u+3.4)/6.8,0.5,2.2,4.0)  # fixed sidelights
    for u in (-1.72,1.72): s.box(u-0.24,u+0.24,-7.22,-6.95,3.85,4.3,mat="trim")  # impost blocks
    for u in (-1.7,0,1.7): s.column(u,-7.16,6.3,7.92,r=0.1,mat="trim")  # Ionic colonnettes, four-window bank
    for u in (-3.18,3.18): s.box(u-0.16,u+0.16,-7.2,-6.95,6.3,7.92,mat="trim")
    for i in range(4): s.win(((-3.4,-7.0),(3.4,-7.0)),(i+0.5)/4,0.95,6.35,7.85)
    s.win(((-3.4,-7.0),(3.4,-7.0)),0.5,0.85,9.15,10.0,"disc")
    for u in (-7.6,-5.6,5.6,7.6):
        s.win(((-9.15,-5.35),(9.15,-5.35)),(u+9.15)/18.3,1.05,2.5,5.5); s.win(((-9.15,-5.35),(9.15,-5.35)),(u+9.15)/18.3,0.95,0.45,1.55)
    for x in (-9.15,9.15):
        for v in (-3.6,-1.2,0,1.2,3.6): s.win(((x,-5.35),(x,5.35)),(v+5.35)/10.7,1.0,2.5,5.5)
        s.win(((x,-5.35),(x,5.35)),0.5,1.15,6.85,9.25,"arch")  # Palladian centre
        for v in (-1.45,1.45): s.win(((x,-5.35),(x,5.35)),(v+5.35)/10.7,0.7,7.0,8.65)  # Palladian side lights
        for v in (-3.4,-1.7,0,1.7,3.4): s.win(((x,-5.35),(x,5.35)),(v+5.35)/10.7,0.85,0.45,1.55)
    for u in (-7,-4.2,4.2,7):
        s.win(((-9.15,5.35),(9.15,5.35)),(u+9.15)/18.3,1.0,2.5,5.5); s.win(((-9.15,5.35),(9.15,5.35)),(u+9.15)/18.3,0.9,0.45,1.55)
    s.steps(((-3.4,-7.0),(3.4,-7.0)),0.5,w=3.6,top=1.6,n=8)
    s.band(-9.15,9.15,-5.35,5.35,0,1.85,mat="trim",off=0.01)  # rusticated granite basement
    s.band(-9.15,9.15,-5.35,5.35,5.95,6.4,mat="trim",off=0.13)
    s.band(-3.4,3.4,-7.0,-5.35,5.95,6.3,mat="trim",off=0.12)
    s.box(-3.2,3.2,-7.18,-6.98,5.95,6.35,mat="trim")
    for u in (-8.9,8.9):
        for v in (-5.1,5.1): s.box(u-0.32,u+0.32,v-0.32,v+0.32,1.85,6.4,mat="trim")  # sandstone quoins
    s.cyl(0,0,2.15,9.3,10.7,mat="trim",seg=16)  # dome drum
    s.cyl(0,0,2.38,10.7,11.05,mat="accent",seg=16)  # copper dome springing
    for i in range(12):  # iron cresting
        a=i*math.pi/6; s.box(2.3*math.cos(a)-0.05,2.3*math.cos(a)+0.05,2.3*math.sin(a)-0.05,2.3*math.sin(a)+0.05,11.05,11.32,mat="accent")
    s.cone(0,0,2.38,11.05,12.35,mat="accent",seg=16)  # bell-curved copper dome, lower stage
    s.cyl(0,0,1.18,12.2,12.75,mat="accent",seg=12)
    s.cone(0,0,1.38,12.75,13.65,mat="accent",seg=12)
    s.box(-0.07,0.07,-0.07,0.07,13.65,14.1,mat="accent")
    s.chimney(0,4.6,8.4,10.9,w=0.8,mat="wall")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Raised basement+first story eave 6.4m, slate gable ridge 10.0m, pavilion pediment 10.8m, copper dome to 13.8m; Overture height 6.1m near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
