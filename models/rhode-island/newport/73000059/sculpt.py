#!/usr/bin/env python3
"""Rosecliff (73000059), Newport, Newport County, RI.
Evidence: McKim Mead & White 1902-03 pleasure pavilion, white stone basement, H-shaped plan (cross-bar extended), two apparent storeys, servants penthouse concealed behind balustrade, white moulded terra-cotta facing like polished carved marble, black wrought-iron entrance marquise/lanterns/grilles; Grand Trianon-derived ground floor, subordinate attic-like second floor; west entrance front eleven bays indented five bays wide/three deep around garden court, five floor-length round-headed salon windows, three central shallow portico with four pairs fluted Ionic columns and putti plinths, other openings Ionic pilasters/swags; north/south H feet, south main entrance double plate-glass/iron doors under bracketed marquise; ocean front balustraded terrace indented one bay; end elevations eight bays, south two-storey stair projection with tall balconied window/cartouche; second-floor short casements centred above, Composite pilasters, eaves cornice and roof balustrade hiding penthouse/chimneys.
Match: Chosen f2a4c454 v2 score33.9/23.4m area1013m2 name 'Rosecliff Mansion' name-sim 0.69; just under 34 bar but identity verified by name and H-shaped plan/footprint size. Confident by name/plan, flagged in held reason.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 8 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, sys
from pathlib import Path
REF="73000059"; NAME="Rosecliff"; GERS="f2a4c454-2195-47ff-acd0-95e52949307b"
ANG=8; EAVE=10.6; TOTAL=11.9
WALL=[0.94, 0.93, 0.90]; ROOF=[0.74, 0.72, 0.68]; ACCENT=[0.12, 0.14, 0.17]; TRIM=[0.99, 0.98, 0.95]; TEXTURE="ashlar"
ANCHOR=(-71.30459158, 41.46494512)
FOOTPRINTS=[
 {'gersId': 'f2a4c454-2195-47ff-acd0-95e52949307b', 'version': 2, 'outline': [[-71.3043664, 41.4651823], [-71.3047361, 41.4652248], [-71.3047559, 41.4651281], [-71.3045982, 41.46511], [-71.3046418, 41.4648971], [-71.3047887, 41.4649139], [-71.3048078, 41.4648208], [-71.3047138, 41.46481], [-71.3047215, 41.4647726], [-71.3045882, 41.4647573], [-71.3045805, 41.4647947], [-71.3044405, 41.4647786], [-71.3044219, 41.4648691], [-71.3044819, 41.4648759], [-71.3044368, 41.4650963], [-71.3043852, 41.4650904], [-71.3043664, 41.4651823]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000011000000158035bd7ad351c0cb96f6178bbb444047dad7cb80d351c0e2a47a7c8cbb4440d6f0e31e81d351c0aef94c5189bb4440e9da72897ed351c0738577b988bb4440a7ff51407fd351c0ac4088bf81bb44402fac76a881d351c058fa754c82bb4440352493f881d351c012407b3f7fbb4440f4684f6e80d351c0486de2e47ebb4440d6389b8e80d351c0d88926ab7dbb4440d76f815f7ed351c0e409ce2a7dbb4440f59f353f7ed351c054ed89647ebb4440fcc401f47bd351c0ba707bdd7dbb4440ea2bfea57bd351c0e2b5a6d480bb444055aea6a17cd351c06b99b10d81bb4440bbec7ce47bd351c0ccfe8a4688bb4440bbd80f0c7bd351c07fd70c1588bb4440158035bd7ad351c0cb96f6178bbb4440",-71.30459158,41.46494512)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.2])
def build():
    s=UVSculptor(PTS,T,_th)
    s.gable_panel_step=1.2

    s.walls(-4,12,-17,17,0,10.6)
    s.walls(-12,14,15,27,0,10.6); s.walls(-12,14,-27,-15,0,10.6)
    s.box(-4.25,12.25,-17.25,17.25,10.6,10.8,mat="roof")  # thin roof slab
    s.box(-12.25,14.25,14.75,27.25,10.6,10.8,mat="roof")
    s.box(-12.25,14.25,-27.25,-14.75,10.6,10.8,mat="roof")
    s.walls(0,8,-10,10,10.8,11.5,mat="roof")  # penthouse lowered/inset, concealed behind balustrade
    s.box(-0.2,8.2,-10.2,10.2,11.5,11.62,mat="roof")
    # --- identity/openings ---
    for v in (-13.5,-9,-4.5,0,4.5,9,13.5):
        s.win(((-4,-17),(-4,17)),(v+17)/34,1.55,1.15,6.4,"arch")
        s.win(((-4,-17),(-4,17)),(v+17)/34,1.15,7.55,9.85)
    for v in (-4.5,0,4.5):  # four pairs fluted Ionic columns, proud, plinth+capital
        for dv in (-1.35,1.35):
            s.box(-6.05,-5.15,v+dv-0.45,v+dv+0.45,0.55,1.15,mat="trim")
            s.column(-5.6,v+dv,1.15,6.55,r=0.34)
            s.box(-6.0,-5.2,v+dv-0.42,v+dv+0.42,6.55,6.95,mat="trim")
    s.box(-6.15,-3.95,-6.8,6.8,6.95,7.4,mat="trim")  # deep entablature
    for v in (-6.2,-2.2,2.2,6.2):
        s.box(-5.45,-4.85,v-0.32,v+0.32,7.25,8.15,mat="trim")
    for v in (18,21,24):
        s.win(((-12,15),(-12,27)),(v-15)/12,1.4,1.15,6.4,"arch")
        s.win(((-12,15),(-12,27)),(v-15)/12,1.05,7.55,9.85)
    for u in (-9,-6):  # inner court faces of H feet
        s.win(((-12,15),(14,15)),(u+12)/26,1.4,1.15,6.4,"arch")
        s.win(((14,-15),(-12,-15)),(14-u)/26,1.4,1.15,6.4,"arch")
    for v in (17.5,21,24.5):
        s.win(((-12,15),(-12,27)),(v-15)/12,1.45,1.15,6.4,"arch")
        s.win(((-12,15),(-12,27)),(v-15)/12,1.1,7.55,9.85)
        s.win(((-12,-27),(-12,-15)),(v-15)/12,1.45,1.15,6.4,"arch")
        s.win(((-12,-27),(-12,-15)),(v-15)/12,1.1,7.55,9.85)
    s.win(((-12,-27),(-12,-15)),0.5,1.8,0.7,5.9,"door",mat="accent")
    s.box(-14.1,-11.9,-23.6,-18.4,6.05,6.35,mat="accent")
    for v in (-23.2,-18.8): s.column(-13.85,v,0.7,6.05,r=0.09,mat="accent")
    for v in (-13.5,-9,-4.5,0,4.5,9,13.5):
        s.win(((12,17),(12,-17)),(17-v)/34,1.55,1.15,6.4,"arch")
        s.win(((12,17),(12,-17)),(17-v)/34,1.15,7.55,9.85)
    for u in (-9.5,-6.5,-3.5,-0.5,2.5,5.5,8.5,11.5):  # end elevations, eight bays
        s.win(((-12,27),(14,27)),(u+12)/26,1.3,1.15,6.4,"arch")
        s.win(((-12,27),(14,27)),(u+12)/26,1.0,7.55,9.85)
        s.win(((14,-27),(-12,-27)),(14-u)/26,1.3,1.15,6.4,"arch")
        s.win(((14,-27),(-12,-27)),(14-u)/26,1.0,7.55,9.85)
    s.walls(2,10,-29.2,-27,0,10.6)
    s.win(((2,-29.2),(10,-29.2)),0.5,1.7,1.2,9.3,"arch")
    s.box(3.4,8.6,-30.1,-29.1,5.0,5.3,mat="trim")  # south balcony slab
    for u in [3.7+i*0.65 for i in range(8)]:
        s.box(u-0.09,u+0.09,-30.05,-29.85,5.3,6.15,mat="trim")
    s.box(3.4,8.6,-30.12,-29.78,6.15,6.38,mat="trim")
    s.win(((2,-29.2),(10,-29.2)),0.5,0.95,9.55,10.45,"disc",mat="trim")  # cartouche trace
    # --- materials/refinement ---
    s.band(-4,12,-17,17,0,1.0,mat="trim",off=0.14)
    s.band(-12,14,15,27,0,1.0,mat="trim",off=0.14)
    s.band(-12,14,-27,-15,0,1.0,mat="trim",off=0.14)
    s.band(-4,12,-17,17,10.15,10.65,mat="trim",off=0.18)
    s.band(-12,14,15,27,10.15,10.65,mat="trim",off=0.18)
    s.band(-12,14,-27,-15,10.15,10.65,mat="trim",off=0.18)
    def balustrade(u0,u1,v0,v1,z0,z1):  # stone balustrade: rails + balusters, not thin railing
        s.box(u0,u1,v0,v1,z0,z0+0.22,mat="trim"); s.box(u0,u1,v0,v1,z1-0.24,z1,mat="trim")
        L=max(abs(u1-u0),abs(v1-v0)); n=max(2,int(L/0.85))
        for i in range(n+1):
            t=i/n; cu=u0+(u1-u0)*t; cv=v0+(v1-v0)*t
            s.box(cu-0.10,cu+0.10,cv-0.10,cv+0.10,z0+0.22,z1-0.24,mat="trim")
    balustrade(-4.35,-3.85,-15,15,10.8,11.9)
    balustrade(11.85,12.35,-15,15,10.8,11.9)
    balustrade(-12.2,14.2,26.85,27.35,10.8,11.9)
    balustrade(-12.2,14.2,-27.35,-26.85,10.8,11.9)
    balustrade(-12.35,-11.85,15,27.2,10.8,11.9)
    balustrade(-12.35,-11.85,-27.2,-15,10.8,11.9)
    balustrade(13.85,14.35,15,27.2,10.8,11.9)
    balustrade(13.85,14.35,-27.2,-15,10.8,11.9)
    s.box(12.0,16.2,-15,15,0,1.05,mat="trim")
    balustrade(15.95,16.45,-15,15,1.05,2.0)
    s.steps(((16.2,-15),(16.2,15)),0.5,w=5.0,top=1.05,n=4)
    for v in (-15.75,-11.25,-6.75,-2.25,2.25,6.75,11.25,15.75):  # proud Ionic/Composite pilasters
        s.box(-4.5,-3.92,v-0.30,v+0.30,1.0,10.15,mat="trim")
        s.box(11.92,12.5,v-0.30,v+0.30,1.0,10.15,mat="trim")
        s.box(-4.55,-3.9,v-0.42,v+0.42,6.55,6.95,mat="trim")
        s.box(-4.55,-3.9,v-0.42,v+0.42,9.75,10.15,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.6m/total 12.2m from documented storeys/form in nomination Section 7 and photos.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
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
