#!/usr/bin/env python3
"""Vernon House (68000005), Newport, Newport County, RI.
Evidence: Nomination: 'two story frame building with a low hipped roof surmounted by a balustraded walk'; 'three dormers on the front facade are topped by segmental pediments; two dormers on each' side; rusticated woodblock walls, beltcourse, plain Doric pilasters, rear round-headed stair window. Photos: west front 5 bays offset door, segmental dormers, chimneys, pale rusticated siding.
Match: confident score 144.5 point-in-footprint name-exact 'Vernon House', area 173.6 m2
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 judge fix (3.20): undocumented blank pyramid side block REMOVED
(documented house is the square 42x40 ft main block, 5 bays x 4 deep, HABS;
footprint notch is not a block), front door offset to the documented second
bay, 4-bay sides, 3 rear dormers added, horizontal rustication courses.
No GERS/footprint/anchor change."""
import json, sys
from pathlib import Path
REF="68000005"; NAME="Vernon House"; GERS="b2534a5e-e3fd-4c7d-bf42-299c064f9b56"
ANG=2; EAVE=7.6; TOTAL=10.0
WALL=[0.8, 0.72, 0.58]; ROOF=[0.38, 0.36, 0.34]; ACCENT=[0.1, 0.13, 0.17]; TRIM=[0.92, 0.89, 0.82]; TEXTURE="ashlar"
ANCHOR=(-71.31329523, 41.48852342)
FOOTPRINTS=[
 {'gersId': 'b2534a5e-e3fd-4c7d-bf42-299c064f9b56', 'version': 2, 'outline': [[-71.3132461, 41.4885714], [-71.3134016, 41.4885664], [-71.3133945, 41.488444], [-71.313239, 41.488449], [-71.3132444, 41.4885431], [-71.3132458, 41.4885666], [-71.3132461, 41.4885714]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000070000005fc65e390cd451c06661f48189be4440e7a095c50ed451c055f6025889be4440c30fcea70ed451c0b6f63e5585be44403b35971b0cd451c0c861307f85be4440ee693d320cd451c0de978e9488be444000a71c380cd451c07e75b05989be44405fc65e390cd451c06661f48189be4440",-71.31329523,41.48852342)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th)
    def W(face,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(face,t,w,h0,h1,kind,mat=mat)
    # stage 1/5: footprint u -8.7..4.4, v -8.5..5.2; documented square main
    # block 12.2 deep (u) x 12.8 wide (v), west front u=-8.4, NO side block
    s.walls(-8.4,3.8,-8.2,4.6,0,7.6)
    s.roof_hip(-8.4,3.8,-8.2,4.6,7.6,10.0,3.6)
    s.chimney(-2.3,-5.6,8.8,11.4,w=0.95,mat="wall"); s.chimney(-2.3,2.0,8.8,11.4,w=0.95,mat="wall")
    # stage 2: identity / openings / signature features
    # stage 5: west front 5 bays (centres v=-6.92..3.32), door OFFSET to
    # second bay from left (v=-4.36, photo/judge), windows in other bays
    front=[-6.92,-4.36,-1.8,0.76,3.32]
    for v in front:
        W(((-8.4,4.6),(-8.4,-8.2)),[(4.6-v)/12.8],1.15,4.5,7.0)
        if v!=-4.36: W(((-8.4,4.6),(-8.4,-8.2)),[(4.6-v)/12.8],1.15,1.0,3.6)
    s.win(((-8.4,4.6),(-8.4,-8.2)),(4.6+4.36)/12.8,1.35,0.15,3.4,"door",mat="trim")
    s.box(-9.05,-8.35,-5.56,-3.16,3.5,3.9,mat="trim")   # Doric frontispiece
    for du in (-0.95,0.95): s.column(-8.85,-4.36+du,0.15,3.5,r=0.14,mat="trim")
    s.steps(((-8.4,4.6),(-8.4,-8.2)),(4.6+4.36)/12.8,w=2.2,top=0.35,n=3)
    # 4-bay north/south sides
    for face in [((-8.4,4.6),(3.8,4.6)),((3.8,-8.2),(-8.4,-8.2))]:
        W(face,[0.16,0.39,0.62,0.85],1.1,1.0,3.6)
        W(face,[0.16,0.39,0.62,0.85],1.1,4.5,7.0)
    # rear (east): door + round-headed stair window above, flanking windows
    s.win(((3.8,-8.2),(3.8,4.6)),( -1.8+8.2)/12.8,1.25,0.15,3.2,"door",mat="trim")
    s.box(3.75,4.35,-2.9,-0.7,3.3,3.65,mat="trim")
    s.win(((3.8,-8.2),(3.8,4.6)),6.4/12.8,1.5,3.9,6.6,"arch")  # stair window
    for v in (-6.92,-4.36,0.76,3.32):
        W(((3.8,-8.2),(3.8,4.6)),[(v+8.2)/12.8],1.1,1.0,3.6)
        W(((3.8,-8.2),(3.8,4.6)),[(v+8.2)/12.8],1.1,4.5,7.0)
    # dormers: 3 front segmental, 2 each end triangular, 3 REAR (triangular
    # ends + segmental centre, nomination) -- rear were missing
    for v in (-5.6,-1.8,2.0):
        s.dormer(-7.5,v,"W",8.05,w=1.2,h=1.6,depth=1.45)
        s.box(-8.25,-7.85,v-0.72,v+0.72,9.62,9.85,mat="trim")  # segmental cap
        s.dormer(2.9,v,"E",8.05,w=1.2,h=1.6,depth=1.45)
    s.box(3.55,3.95,-2.52,-1.08,9.62,9.85,mat="trim")          # rear centre segmental
    for u in (-5.4,-0.2):
        s.dormer(u,3.7,"N",8.05,w=1.15,h=1.55,depth=1.4)
        s.dormer(u,-7.3,"S",8.05,w=1.15,h=1.55,depth=1.4)
    # stage 3: materials / refinement (explicit base colours in main)
    s.band(-8.4,3.8,-8.2,4.6,7.22,7.62,mat="trim",off=0.18)
    s.brackets(((-8.55,4.6),(-8.55,-8.2)),7.22,n=13)   # modillion cornice
    s.band(-8.4,3.8,-8.2,4.6,3.95,4.28,mat="trim",off=0.10)  # beltcourse
    s.band(-8.4,3.8,-8.2,4.6,0,0.55,mat="trim",off=0.08)
    # horizontal rustication courses (woodblock ashlar imitation)
    for h in (1.35,2.2,3.05,4.85,5.7,6.55):
        s.band(-8.4,3.8,-8.2,4.6,h,h+0.09,mat="trim",off=0.035)
    for v in (-8.0,4.4):  # corner pilasters only (photo); door pilasters above
        s.box(-8.68,-8.36,v-0.22,v+0.22,0.55,7.25,mat="trim")  # Doric pilasters
    s.rail(((-4.6,-5.2),(-4.6,1.6)),9.75,10.4,n=9); s.rail(((-0.2,-5.2),(-0.2,1.6)),9.75,10.4,n=9)
    s.rail(((-4.6,-5.2),(-0.2,-5.2)),9.75,10.4,n=7); s.rail(((-4.6,1.6),(-0.2,1.6)),9.75,10.4,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2-story Georgian mansion, low hip roof + dormers; no Overture height',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
