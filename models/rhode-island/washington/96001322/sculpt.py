#!/usr/bin/env python3
"""Westerly Armory (96001322), Westerly, Washington County, RI.
Evidence: Westerly Armory 1901-02 Romanesque brick: front office block 2 stories 3 bays high pink-granite ashlar basement battered, projecting 3-stage square center tower, central entrance massive round arch granite voussoirs, facade windows sets of three deeply recessed flat-head granite first floor, round-head arches short columns second/tower third, polygonal turrets arrow slits upper front corners corbelled, plain copper gravelstop cornice (battlement lost), drill shed behind single-level hip slate roof red brick piers bands of three high rectangular windows granite lintels/sills, 1-2 small hip dormers each roof face. Oriented NW-SE diagonal. Photo1 interior stair (exterior from text).
Match: Chosen 7b890822 v3 score115 point-in-footprint name-sim 1.00 Westerly Armory area811.6m2. Identity confident but held per batch publishable false.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials; stage-5 judge fix (candidate)."""
import json, sys
from pathlib import Path
REF="96001322"; NAME="Westerly Armory"; GERS="7b890822-613f-428c-ada3-08269da2fa4e"
ANG=5; EAVE=9.2; TOTAL=13.5
WALL=[0.58, 0.27, 0.20]; ROOF=[0.30, 0.34, 0.40]; ACCENT=[0.32, 0.21, 0.15]; TRIM=[0.78, 0.62, 0.56]; TEXTURE="brick"
ANCHOR=(-71.82715803, 41.38203866)
FOOTPRINTS=[
 {'gersId': '7b890822-613f-428c-ada3-08269da2fa4e', 'version': 3, 'outline': [[-71.8273839, 41.3820454], [-71.8273761, 41.3819959], [-71.8273627, 41.3819971], [-71.8273533, 41.3819374], [-71.8272147, 41.3819496], [-71.827206, 41.3818938], [-71.8269981, 41.3819121], [-71.8269967, 41.3819036], [-71.8269639, 41.3819065], [-71.8269676, 41.3819305], [-71.8269798, 41.3819294], [-71.8270181, 41.3821743], [-71.827006, 41.3821753], [-71.8270099, 41.3822005], [-71.8270428, 41.3821976], [-71.8270417, 41.3821903], [-71.8272495, 41.382172], [-71.8272404, 41.3821138], [-71.827379, 41.3821016], [-71.8273704, 41.3820466], [-71.8273839, 41.3820454]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000150000002aef99dbf3f451c02b4b19dde6b044407dbfe2baf3f451c061dadc3de5b04440899bae82f3f451c05bd5ed47e5b04440366f415bf3f451c0440f2153e3b044404fd1ec15f1f451c0325c78b9e3b0444085436ff1f0f451c0c8c562e5e1b04440aa567089edf451c02db9e57ee2b0444098199183edf451c0c21c9837e2b044403f5efef9ecf451c09ed0eb4fe2b0444081368309edf451c0276c3f19e3b04440f8dcae3cedf451c0c1300510e3b04440ce2c53ddedf451c094ef6316ebb0444021e692aaedf451c0646bc71eebb04440f77deebaedf451c0e7012cf2ebb044401b99ec44eef451c00a4ed8d9ebb04440687b4f40eef451c099ac9b9cebb044407808e3a7f1f451c034b91803ebb0444084fbb781f1f451c0d62ce11ae9b044406b990cc7f3f451c0e8df89b4e8b044406c6bfaa2f3f451c025462ae7e6b044402aef99dbf3f451c02b4b19dde6b04440",-71.82715803,41.38203866)
T,_th=uv_transform(ANG)
# stage-5: segment long walls (~0.9 m panels) and offset opening
# planes proud of walls so openings survive painter triangulation
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th)
    # u west(-) to east(+), v south rear(-) to north front(+ approx diagonal)
    # Stage-5: no invented hip/pyramid/cone caps; plain copper gravelstop cornice.
    s.walls(-11,11,7,16,0,9.2)                       # front office block, flat cap
    s.box(-11.25,11.25,6.75,16.25,9.2,9.45,mat="roof")
    s.band(-11,11,7,16,9.18,9.52,mat="accent",off=0.16)   # copper gravelstop
    s.walls(-13,13,-15,7,0,7.2); s.roof_hip(-13,13,-15,7,7.2,10.8,5.0)  # drill shed
    s.walls(-3.2,3.2,13.5,17.8,0,13.2)               # 3-stage centre tower, flat cap
    s.box(-3.45,3.45,13.25,18.05,13.2,13.45,mat="roof")
    s.band(-3.2,3.2,13.5,17.8,12.95,13.3,mat="accent",off=0.16)
    for u in (-11,11):                                # polygonal turrets, corbel drum, flat cap
        s.cyl(u,16,1.0,5.7,6.45,mat="wall",seg=8)
        s.cyl(u,16,1.35,6.4,10.6,mat="wall",seg=8)
        s.cyl(u,16,1.52,10.6,10.88,mat="accent",seg=8)
        s.win(((u-1,17.32),(u+1,17.32)),0.5,0.34,8.3,9.9,mat="roof")
        s.win(((u-1,17.32),(u+1,17.32)),0.5,0.34,6.9,8.0,mat="roof")
    # massive round-arch entrance, granite voussoir surround (trim), steps
    s.win(((-3.2,17.8),(3.2,17.8)),0.5,2.8,0.25,4.6,"arch",mat="accent")
    s.steps(((-3.2,17.8),(3.2,17.8)),0.5,w=3.2,top=0.35,n=3)
    # facade triples: flat-head granite first floor, round-arch second with short columns
    for u in (-7.5,7.5):
        for du in (-1.55,0,1.55):
            s.win(((-11,16),(11,16)),(u+du+11)/22,1.15,2.35,5.05,mat="accent")
            s.win(((-11,16),(11,16)),(u+du+11)/22,1.15,5.8,8.7,"arch",mat="accent")
        s.box(u-2.35,u+2.35,15.92,16.18,5.05,5.32,mat="trim")
        for du in (-0.78,0.78): s.column(u+du,16.14,5.7,8.75,r=0.1,mat="trim")
    # tower triples: flat second stage, arched third stage with columns; side lights
    for du in (-1.55,0,1.55):
        s.win(((-3.2,17.8),(3.2,17.8)),(du+3.2)/6.4,1.1,5.35,7.9,mat="accent")
        s.win(((-3.2,17.8),(3.2,17.8)),(du+3.2)/6.4,1.1,9.55,12.45,"arch",mat="accent")
    for du in (-0.78,0.78): s.column(du,17.94,9.45,12.5,r=0.1,mat="trim")
    s.box(-2.35,2.35,17.72,17.98,7.9,8.16,mat="trim")
    s.win(((3.2,13.5),(3.2,17.8)),0.5,0.95,9.55,12.2,"arch",mat="accent")
    s.win(((-3.2,17.8),(-3.2,13.5)),0.5,0.95,9.55,12.2,"arch",mat="accent")
    # office side elevations
    for v in (10.0,13.5):
        s.win(((11,7),(11,16)),(v-7)/9,1.1,2.35,5.05,mat="accent")
        s.win(((11,7),(11,16)),(v-7)/9,1.1,5.8,8.7,"arch",mat="accent")
        s.win(((-11,16),(-11,7)),(16-v)/9,1.1,2.35,5.05,mat="accent")
        s.win(((-11,16),(-11,7)),(16-v)/9,1.1,5.8,8.7,"arch",mat="accent")
    # drill shed: enlarged triple bands, brick piers, granite sills, all three faces
    for v in (-10,-4,2):
        for du in (-1.5,0,1.5):
            s.win(((13,-15),(13,7)),(v+du+15)/22,1.2,4.25,6.75,mat="accent")
            s.win(((-13,7),(-13,-15)),(7-(v+du))/22,1.2,4.25,6.75,mat="accent")
        s.box(12.92,13.22,v-2.35,v+2.35,4.02,4.26,mat="trim")
        s.box(-13.22,-12.92,v-2.35,v+2.35,4.02,4.26,mat="trim")
    for u in (-8,0,8):
        for du in (-1.5,0,1.5):
            s.win(((13,-15),(-13,-15)),(13-(u+du))/26,1.2,4.25,6.75,mat="accent")
        s.box(u-2.35,u+2.35,-15.22,-14.92,4.02,4.26,mat="trim")
    for v in (-12.6,-7,-1,4.6):
        s.box(12.82,13.28,v-0.45,v+0.45,0,7.2,mat="wall")
        s.box(-13.28,-12.82,v-0.45,v+0.45,0,7.2,mat="wall")
    for u in (-11.2,-4,4,11.2):
        s.box(u-0.45,u+0.45,-15.28,-14.82,0,7.2,mat="wall")
    # small hip-roofed dormers, two per drill-shed roof face (E/W/S)
    def hip_dormer_e(v):
        s.box(10.4,12.05,v-0.78,v+0.78,7.45,8.9,mat="wall")
        s.roof_hip(10.4,12.05,v-0.78,v+0.78,8.9,9.52,0.45)
        s.win(((12.05,v-0.78),(12.05,v+0.78)),0.5,0.9,7.7,8.72,mat="accent")
    def hip_dormer_w(v):
        s.box(-12.05,-10.4,v-0.78,v+0.78,7.45,8.9,mat="wall")
        s.roof_hip(-12.05,-10.4,v-0.78,v+0.78,8.9,9.52,0.45)
        s.win(((-12.05,v+0.78),(-12.05,v-0.78)),0.5,0.9,7.7,8.72,mat="accent")
    def hip_dormer_s(u):
        s.box(u-0.78,u+0.78,-14.05,-12.4,7.45,8.9,mat="wall")
        s.roof_hip(u-0.78,u+0.78,-14.05,-12.4,8.9,9.52,0.45)
        s.win(((u-0.78,-14.05),(u+0.78,-14.05)),0.5,0.9,7.7,8.72,mat="accent")
    for v in (-8,0): hip_dormer_e(v); hip_dormer_w(v)
    for u in (-7,7): hip_dormer_s(u)
    # pink-granite battered basement full height (trim = pink granite); brick drill-shed base
    s.band(-11,11,7,16,0,1.1,mat="trim",off=0.24)
    s.band(-11,11,7,16,1.1,2.25,mat="trim",off=0.15)
    s.band(-3.2,3.2,13.5,17.8,0,1.1,mat="trim",off=0.24)
    s.band(-3.2,3.2,13.5,17.8,1.1,2.25,mat="trim",off=0.15)
    s.band(-13,13,-15,7,0,0.8,mat="wall",off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Office eave 9.2m/tower top 13.5m from 2-story+basement+tower text; Overture h6.4 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: explicit base colours in glTF (wall texture near-white pattern
    # multiplied by WALL factor; trim/accent/roof factors set verbatim)
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
                    texture_from_stage=5,wall_color_from_stage=5)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
