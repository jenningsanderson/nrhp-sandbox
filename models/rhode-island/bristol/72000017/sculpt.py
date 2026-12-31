#!/usr/bin/env python3
"""Reynolds, Joseph, House (72000017), Bristol, Bristol County, RI.
Evidence: Begun 1698 Joseph Reynolds; timber/clapboard, five bays wide, stone foundation, centre-hall four-room plan, two interior chimneys.
Evidence: Salt-box silhouette: gable roof above three full storeys at front (west), sloping down to less than two storeys at rear; projecting eaves cornice above plaster cove across front.
Evidence: Wooden two-storey ell extends from rear, later brick extension to ell; pedimented fanlighted front door, enlarged 6/6 sash windows.
Evidence: Photo p.3 entrance (west) front 1971: five bays, tall second-floor windows, smaller third-floor windows, central pedimented door, two chimneys behind ridge, dark clapboard.
Match: Chosen 30a3118f score 69.4 dist 0.6m polygon-overlap 1.00 area 227.8m2, main block plus rear ell outline. Rejected 4bd258f9 (16.8, 23.2m, 556.7m2 north) and 5f04f9e8/49657197/08598628 as neighbours. Identity confident.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="72000017"; NAME="Reynolds, Joseph, House"; GERS="30a3118f-5074-4b59-8938-53a309d636a6"
ANG=0; EAVE=8.8; TOTAL=11.3
WALL=[0.23, 0.20, 0.18]; ROOF=[0.16, 0.15, 0.14]; ACCENT=[0.32, 0.20, 0.16]; TEXTURE="clapboard"; TRIM=[0.52, 0.50, 0.47, 1]
ANCHOR=(-71.2784765, 41.683442166666666)
FOOTPRINTS=[
 {'gersId': '30a3118f-5074-4b59-8938-53a309d636a6', 'version': 2, 'outline': [[-71.2786185, 41.6834995], [-71.2786115, 41.6833775], [-71.2783475, 41.6833865], [-71.2783505, 41.6834445], [-71.2784635, 41.6834405], [-71.2784675, 41.6835045], [-71.2786185, 41.6834995]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e063b0e2d4d151c08baa5fe97cd74440873254c5d4d151c03fa9f6e978d74440185b0872d0d151c09203763579d74440d1949d7ed0d151c0c710001c7bd744404d689258d2d151c0862172fa7ad74440ee5f5969d2d151c09c1551137dd74440e063b0e2d4d151c08baa5fe97cd74440",-71.2784765,41.683442166666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5 judge fix: dark clapboard wall (baseColorFactor now written),
    # side/ell openings reduced so none collide with the salt-box slope,
    # brick limited to the far ell extension, fanlight + plaster cove.
    s.walls(-11.5,0.9,-6.8,6.6,0,5.4); s.seg((-11.5,6.6),(-11.5,-6.8),5.4,8.8)
    s.roof_shed_u(-11.5,-8.4,-6.8,6.6,8.8,10.1)  # steeper front slope
    s.roof_shed_u(-8.4,0.9,-6.8,6.6,10.1,5.0)  # long salt-box rear slope
    s.walls(0.9,10.6,-6.2,0.2,0,5.6); s.roof_gable(0.9,10.6,-6.2,0.2,5.6,7.8,axis="u")
    front=((-11.5,-6.8),(-11.5,6.6))
    for v in (-5.2,-2.6,0,2.6,5.2):
        t=(v+6.8)/13.4
        if v!=0: s.win(front,t,1.15,1.0,2.95)
        s.win(front,t,1.15,3.65,5.95); s.win(front,t,1.0,6.85,8.15)
    s.win(front,0.507,1.25,0.1,2.6,"door")
    s.win(front,0.507,0.95,2.62,3.28,"disc")  # fanlight
    s.box(-12.05,-11.42,-1.05,1.05,3.32,3.54,mat="trim")  # pedimented hood
    s.pyramid(-11.75,0,0.42,1.15,3.54,4.0,mat="roof")
    s.steps(front,0.507,w=1.8,top=0.4,n=3)
    # side elevations: upper windows only where the salt-box roof clears
    # them (front/mid), one lower rear window; no invented uniform grid
    for seg in (((-11.5,-6.8),(0.9,-6.8)),((0.9,6.6),(-11.5,6.6))):
        south = seg[0][1] < 0
        for u,h1 in ((-9.5,5.9),(-5.5,5.5)):
            t=(u+11.5)/12.4 if south else (0.9-u)/12.4
            s.win(seg,t,1.05,1.1,2.9); s.win(seg,t,1.0,3.7,h1)
        t=(-1.5+11.5)/12.4 if south else (0.9+1.5)/12.4
        s.win(seg,t,0.95,1.2,2.6)
    # ell: wooden part two bays, brick extension (u>7.8) one lower bay/side
    for seg in (((0.9,-6.2),(10.6,-6.2)),((10.6,0.2),(0.9,0.2))):
        south = seg[0][1] < 0
        for u in (2.8,5.6):
            t=(u-0.9)/9.7 if south else (10.6-u)/9.7
            s.win(seg,t,1.0,1.1,2.85); s.win(seg,t,0.95,3.65,5.3)
        t=(9.2-0.9)/9.7 if south else (10.6-9.2)/9.7
        s.win(seg,t,0.95,1.1,2.85)
    s.win(((10.6,-6.2),(10.6,0.2)),0.5,0.9,1.1,2.85)  # east end window, no invented door
    s.win(((10.6,-6.2),(10.6,0.2)),0.5,0.9,3.6,5.3)
    s.band(-11.5,0.9,-6.8,6.6,0,0.65,mat="trim",off=0.1)  # stone foundation
    s.band(0.9,10.6,-6.2,0.2,0,0.65,mat="trim",off=0.1)
    s.walls(7.8,10.6,-6.2,0.2,0.65,5.6,mat="accent",sides="NES")  # muted brick extension only
    # plaster cove (stepped) under projecting front cornice
    s.box(-11.68,-11.42,-6.9,6.7,7.95,8.22,mat="trim")
    s.box(-11.82,-11.42,-6.92,6.72,8.22,8.46,mat="trim")
    s.box(-11.98,-11.4,-6.95,6.75,8.46,8.86,mat="trim")
    for v in (-3.3,3.3): s.chimney(-7.2,v,8.8,11.3,w=1.0,mat="accent")  # project clear of ridge
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Front eave 8.8m (three full storeys), ridge 9.6m, rear saltbox eave about 5.0m, chimneys 10.8m; Overture height 5.89m is a rear/ML average, rejected for front.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: light texture + wall baseColorFactor so wall colour actually
    # renders (texture-only wall fell back to beige); TRIM sets trim colour.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
    import json; p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        if m["name"]=="trim": m["pbrMetallicRoughness"]["baseColorFactor"]=TRIM
    p.write_text(json.dumps(d,separators=(",",":")))
if __name__=="__main__":
    main()
