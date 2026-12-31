#!/usr/bin/env python3
"""Trinity Church (68000004), Newport, Newport County, RI.
Evidence: Nomination: 'two story rectangular frame and clapboard building with gable ends and a low pitched roof'; 'Two rows of round-headed windows run along the north and south sides'; steeple 'tall square wooden tower', lantern with round-headed windows, spire, 'Tall slender cones' at corners. Photos: white clapboard, black shutters, clock on tower, pedimented side door, multi-stage spire with pinnacles.
Match: confident score 144.9 point-in-footprint name-exact 'Trinity Church', area 491.0 m2; footprint elongated (39 m) so nave+tower inset at documented scale, flag too-big
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 judge fix (2.90): nave rebuilt at documented 96x46 ft (29.3x14.0 m,
7 bays, HABS) inset in the 38.5 m too-big footprint with tower at the WEST
end, two separate round-headed window rows with wall + split shutters
between, white spire/lantern, open arched belfry lights, pedimented south
door. No GERS/footprint/anchor change."""
import json, sys
from pathlib import Path
REF="68000004"; NAME="Trinity Church"; GERS="471265d4-0027-46f3-8b46-a9d097eb5453"
ANG=-6; EAVE=8.2; TOTAL=29.5
WALL=[0.93, 0.91, 0.85]; ROOF=[0.3, 0.31, 0.34]; ACCENT=[0.09, 0.11, 0.14]; TRIM=[0.97, 0.96, 0.92]; TEXTURE="clapboard"
ANCHOR=(-71.31325131, 41.48729770)
FOOTPRINTS=[
 {'gersId': '471265d4-0027-46f3-8b46-a9d097eb5453', 'version': 3, 'outline': [[-71.312935, 41.4873385], [-71.3133212, 41.4873689], [-71.3133264, 41.4873316], [-71.3133983, 41.4873373], [-71.3134064, 41.4872794], [-71.3133329, 41.4872737], [-71.3133374, 41.4872412], [-71.3129529, 41.487211], [-71.312935, 41.4873385]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000900000085b1852007d451c075caa31b61be44402fc95c740dd451c0334ba71a62be44404c3e2c8a0dd451c05727c2e160be4440cf47beb70ed451c07bcf921161be4440db96b7d90ed451c0db81df2b5fbe4440b2906fa50dd451c0b8d90efc5ebe444046674fb80dd451c0c4a16deb5dbe44400eac996b07d451c030a017ee5cbe444085b1852007d451c075caa31b61be4440",-71.31325131,41.48729770)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th)
    def W(face,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(face,t,w,h0,h1,kind,mat=mat)
    # stage 1/5: footprint u -12.7..25.8 (38.5 m, too-big); documented nave
    # 29.3x14.0 m inset, tower west u -11.5..-6, nave u -6..23.3
    s.walls(-6,23.3,-7,7,0,8.2)
    s.roof_gable(-6,23.3,-7,7,8.2,11.4,axis="u",over=0.35)
    s.walls(-11.5,-6,-3.4,3.4,0,16.5)         # west tower
    s.box(-11.8,-5.7,-3.7,3.7,16.5,17.1,mat="trim")
    s.walls(-10.4,-7.1,-2.3,2.3,17.1,20.6)    # arcaded belfry/lantern stage
    s.pyramid(-8.75,0,2.0,2.0,20.6,22.2,mat="trim")   # white lantern cap
    s.cone(-8.75,0,0.95,22.0,29.5,mat="trim",seg=8)   # WHITE spire (photos)
    for du,dv in [(-2.6,-3.1),(2.6,-3.1),(-2.6,3.1),(2.6,3.1)]:
        s.cone(-8.75+du,dv,0.42,17.0,19.8,mat="trim",seg=8)  # corner pinnacles
    # stage 2: identity / openings / signature features
    # stage 5: TWO separate round-headed rows, wall band between, shutters
    # split per row (no merged tall slabs); 7 bays
    bays=[-3.05,0.85,4.75,8.65,12.55,16.45,20.35]
    for face,vv in [(((-6,-7),(23.3,-7)),-7.18),(((23.3,7),(-6,7)),7.18)]:
        ts=[(u+6)/29.3 for u in bays]
        W(face,ts,1.25,0.95,3.35,"arch")      # lower row
        W(face,ts,1.25,4.75,7.15,"arch")      # upper (gallery) row
        for u in bays:
            for h0,h1 in [(0.95,3.35),(4.75,7.15)]:  # black shutters per row
                s.box(u-1.02,u-0.70,vv-0.09,vv+0.09,h0,h1,mat="accent")
                s.box(u+0.70,u+1.02,vv-0.09,vv+0.09,h0,h1,mat="accent")
    s.band(-6,23.3,-7,7,3.95,4.30,mat="trim",off=0.10)  # wall between rows
    W(((23.3,-7),(23.3,7)),[0.5],2.0,2.0,7.3,"arch")    # east great window
    W(((23.3,-7),(23.3,7)),[0.18,0.82],1.1,1.0,3.4,"arch")
    # tower west face: door, arched window, clock; sides clock + window
    s.win(((-11.5,3.4),(-11.5,-3.4)),0.5,1.7,0.15,3.6,"door",mat="trim")
    s.win(((-11.5,3.4),(-11.5,-3.4)),0.5,1.15,5.2,8.6,"arch")
    s.win(((-11.5,3.4),(-11.5,-3.4)),0.5,1.8,11.4,13.4,"disc")
    for face in [((-11.5,-3.4),(-6,-3.4)),((-6,3.4),(-11.5,3.4))]:
        s.win(face,0.5,1.15,5.2,8.6,"arch")
        s.win(face,0.5,1.8,11.4,13.4,"disc")
    # open arched belfry lights on all four lantern faces
    for face in [((-10.4,-2.3),(-10.4,2.3)),((-7.1,2.3),(-7.1,-2.3)),
                 ((-10.4,-2.3),(-7.1,-2.3)),((-7.1,2.3),(-10.4,2.3))]:
        W(face,[0.30,0.70],0.85,17.6,20.2,"arch")
    # pedimented south door near tower + round window beside it (photo)
    s.win(((-6,-7),(23.3,-7)),1.2/29.3,1.4,0.15,3.1,"door",mat="trim")
    s.pyramid(-4.8,-7.55,1.30,0.60,3.25,4.05,mat="trim")
    s.win(((-6,-7),(23.3,-7)),3.4/29.3,0.85,1.55,2.45,"disc")
    # stage 3: materials / refinement (explicit base colours in main)
    s.band(-6,23.3,-7,7,7.85,8.22,mat="trim",off=0.18)
    s.band(-11.5,-6,-3.4,3.4,10.6,11.0,mat="trim",off=0.16)
    s.band(-11.5,-6,-3.4,3.4,15.9,16.5,mat="trim",off=0.18)
    s.band(-6,23.3,-7,7,0,0.6,mat="trim",off=0.08)
    s.band(-11.5,-6,-3.4,3.4,0,0.6,mat="trim",off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2-story nave + tall tower/spire from photos; Overture h5.2 is not church height',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
