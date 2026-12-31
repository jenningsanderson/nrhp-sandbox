#!/usr/bin/env python3
"""King, Edward, House (70000024), Newport, Newport County, RI.
Evidence: Nomination: 'basically square in plan', brick 'originally painted beige' with sandstone cornices/brackets/string-courses/window dressings, wood porches/balconies/hoods; parts 'two or two-and-a-half storeys, in others three storeys', hip and gable roofs, 'rectangular tower rising in the south-west portion', service wing east, round-headed dormers. Photos/plan: Italian Villa, tall tower block with triple arched attic windows, balcony with hood, arcaded/porch elements, bracketed cornices.
Match: confident score 90.0 point-in-footprint area 546.1 m2 square-plan mansion; footprint includes service wing/veranda extents
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 judge fix (3.30): blank az90/service + gable-wing + west elevations
fenestrated with arched bays per photo/plan, pitched hip/gable roofs
steepened, bracketed cornices, arched entrance. No GERS/footprint change."""
import json, sys
from pathlib import Path
REF="70000024"; NAME="King, Edward, House"; GERS="94137c66-ac18-427f-aeb9-a7c609ef278c"
ANG=0; EAVE=10.5; TOTAL=14.8
WALL=[0.76, 0.62, 0.46]; ROOF=[0.36, 0.33, 0.31]; ACCENT=[0.1, 0.13, 0.17]; TRIM=[0.88, 0.8, 0.66]; TEXTURE="brick"
ANCHOR=(-71.31082839, 41.48207388)
FOOTPRINTS=[
 {'gersId': '94137c66-ac18-427f-aeb9-a7c609ef278c', 'version': 3, 'outline': [[-71.3108575, 41.4821637], [-71.3109993, 41.482161], [-71.3109968, 41.4820854], [-71.3109857, 41.4820856], [-71.3109845, 41.4820501], [-71.3109956, 41.4820499], [-71.3109932, 41.4819775], [-71.3108963, 41.4819793], [-71.3108957, 41.4819611], [-71.3108096, 41.4819627], [-71.3108102, 41.4819809], [-71.3107471, 41.4819821], [-71.3107475, 41.4819945], [-71.3107272, 41.4819949], [-71.310729, 41.482048], [-71.3106803, 41.4820489], [-71.3106812, 41.4820766], [-71.3106727, 41.4820768], [-71.3106761, 41.4821796], [-71.3107716, 41.4821778], [-71.3107712, 41.482164], [-71.3107964, 41.4821635], [-71.3107977, 41.4822052], [-71.3108589, 41.4822041], [-71.3108575, 41.4821637]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000019000000d80ddb16e5d351c0c068458ab7bd44400da59b69e7d351c00d349f73b7bd4440484a1f5fe7d351c0867071f9b4bd444084c19030e7d351c0afef1efbb4bd44400744882be7d351c04b4453d1b3bd4440cbcc165ae7d351c021c5a5cfb3bd4440d1d10550e7d351c034f44f70b1bd4440a23c98b9e5d351c0ab6c697fb1bd4440e4fd13b7e5d351c0db38bde6b0bd44401ad2f24de4d351c0283229f4b0bd4440d9107750e4d351c0f965d58cb1bd4440ebf4cd47e3d351c0f360e696b1bd444015747b49e3d351c00a2debfeb1bd4440927e56f4e2d351c05d2b4602b2bd4440cd3ae3fbe2d351c0158db5bfb3bd4440bc00a02fe2d351c0514942c7b3bd4440da5e6633e2d351c05c959fafb4bd4440a490bf0fe2d351c086144db1b4bd44408649021ee2d351c03166a60fb8bd4440a3a190aee3d351c0baed8c00b8bd44407a22e3ace3d351c07ea7c98cb7bd4440bb6d9516e4d351c096e99788b7bd4440024b091ce4d351c007fb65e6b8bd4440ea4aba1ce5d351c0a1bf2bddb8bd4440d80ddb16e5d351c0c068458ab7bd4440",-71.31082839,41.48207388)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th)
    def W(face,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(face,t,w,h0,h1,kind,mat=mat)
    # stage 1: footprint lock + massing
    s.walls(-11,7,-11,10,0,10.5)              # main square-plan block
    s.roof_hip(-11,7,-11,10,10.5,13.6,3.1)
    s.walls(-3,6,-11.5,-2,0,13.6)             # taller south-west tower portion
    s.roof_hip(-3,6,-11.5,-2,13.6,15.1,1.5)
    s.walls(7,13,-3,11,0,8.8)                 # east service wing
    s.roof_gable(7,13,-3,11,8.8,11.6,axis="v",over=0.35)
    s.walls(-13.2,-11,-8,6,0,8.6)             # west lower part
    s.roof_gable(-13.2,-11,-8,6,8.6,10.6,axis="v",over=0.3)
    s.chimney(1.5,-6.5,14.2,16.2,w=0.95,mat="wall"); s.chimney(-7,5,12.2,14.4,w=0.9,mat="wall")
    # stage 2: identity / openings / signature features
    # south front: arched openings, tower triple attic windows, balcony
    for u in (-8.5,-5.5):
        W(((-11,-11),(7,-11)),[(u+11)/18],1.35,1.0,4.2,"arch")
        W(((-11,-11),(7,-11)),[(u+11)/18],1.25,5.6,9.2,"arch")
    for u in (-0.8,1.5,3.8):
        W(((-3,-11.5),(6,-11.5)),[(u+3)/9],1.3,1.0,4.4,"arch")
        W(((-3,-11.5),(6,-11.5)),[(u+3)/9],1.2,5.8,9.4,"arch")
        W(((-3,-11.5),(6,-11.5)),[(u+3)/9],0.85,11.2,13.1,"arch")
    s.box(-0.6,3.6,-12.7,-11.4,4.9,5.25,mat="trim")      # balcony slab
    s.rail(((-0.6,-12.65),(3.6,-12.65)),5.25,6.05,n=9)
    s.box(-0.8,3.8,-12.8,-11.4,9.65,10.0,mat="roof")     # balcony hood
    for u in (-8,-3,2):
        W(((-11,10),(7,10)),[(u+11)/18],1.3,1.0,4.2,"arch")
        W(((-11,10),(7,10)),[(u+11)/18],1.2,5.6,9.2,"arch")
    for v in (0,4,8):
        W(((13,-3),(13,11)),[(v+3)/14],1.25,1.0,4.0,"arch")
        W(((13,-3),(13,11)),[(v+3)/14],1.15,5.2,8.2,"arch")
    # east veranda/porch + south-west arcaded porch remnant read
    s.box(7,13.4,-6.5,-3,4.3,4.65,mat="roof")
    for u in (7.6,10,12.8): s.column(u,-6.2,0,4.3,r=0.16,mat="trim")
    s.dormer(-6,-9.6,"S",10.9,w=1.15,h=1.5,depth=1.35)
    s.dormer(10,9.6,"N",9.4,w=1.1,h=1.45,depth=1.3)
    # stage 5: fenestrate every blank elevation (az90/service, gable wing, west)
    for u in (8.8,11.2):          # service wing north + south faces
        W(((7,11),(13,11)),[(u-7)/6],1.15,1.0,4.0,"arch"); W(((7,11),(13,11)),[(u-7)/6],1.05,5.2,8.0,"arch")
        W(((13,-3),(7,-3)),[(13-u)/6],1.15,1.0,4.0,"arch"); W(((13,-3),(7,-3)),[(13-u)/6],1.05,5.2,8.0,"arch")
    for v in (-5,0,5):            # west lower part west face + main west face
        W(((-13.2,6),(-13.2,-8)),[(6-v)/14],1.15,1.0,4.0,"arch"); W(((-13.2,6),(-13.2,-8)),[(6-v)/14],1.05,5.0,7.9,"arch")
    for v in (3,7):               # main west face above west part
        W(((-11,10),(-11,-11)),[(10-v)/21],1.2,5.6,9.2,"arch")
    W(((-13.2,6),(-11,6)),[0.5],1.0,1.2,3.8,"arch")    # west part north/south
    W(((-11,-8),(-13.2,-8)),[0.5],1.0,1.2,3.8,"arch")
    for v in (-6,-3.5):           # tower west face
        W(((-3,-2),(-3,-11.5)),[(-2-v)/9.5],1.1,1.0,4.2,"arch"); W(((-3,-2),(-3,-11.5)),[(-2-v)/9.5],1.0,5.8,9.2,"arch")
    for u in (-1,2,5):            # tower north face
        W(((6,-2),(-3,-2)),[(6-u)/9],1.1,5.8,9.2,"arch"); W(((6,-2),(-3,-2)),[(6-u)/9],0.85,11.2,13.0,"arch")
    for v in (-8,-5,5,8):         # main east face strips beside service wing
        W(((7,-11),(7,10)),[(v+11)/21],1.15,1.0,4.0,"arch"); W(((7,-11),(7,10)),[(v+11)/21],1.05,5.6,9.0,"arch")
    # arched entrance, south front centre-west, with hood
    s.win(((-11,-11),(7,-11)),( -2+11)/18,1.7,0.15,4.3,"arch",mat="trim")
    s.box(-3.2,-0.8,-12.0,-10.9,4.45,4.8,mat="roof")
    s.dormer(-6,8.6,"N",10.9,w=1.15,h=1.5,depth=1.35)   # round-headed dormers
    s.dormer(10,-1.6,"S",9.4,w=1.1,h=1.45,depth=1.3)
    # stage 3: materials / refinement (explicit base colours in main)
    s.band(-11,7,-11,10,10.05,10.55,mat="trim",off=0.22)
    s.band(-3,6,-11.5,-2,13.15,13.65,mat="trim",off=0.22)
    s.band(-11,7,-11,10,5.05,5.38,mat="trim",off=0.10)
    s.band(-11,7,-11,10,0,0.7,mat="trim",off=0.09)
    s.band(7,13,-3,11,0,0.7,mat="trim",off=0.09)
    s.brackets(((-11,-11),(7,-11)),10.05,n=13)
    s.brackets(((-3,-11.5),(6,-11.5)),13.15,n=7)
    s.brackets(((7,10),(-11,10)),10.05,n=13)       # bracketed cornices all round
    s.brackets(((13,11),(7,11)),8.45,n=6); s.brackets(((13,-3),(13,11)),8.45,n=9)
    s.band(7,13,-3,11,8.45,8.85,mat="trim",off=0.18)
    s.band(-13.2,-11,-8,6,8.25,8.62,mat="trim",off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2 to 3 storeys, taller SW tower part; Overture h7.3 low',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
