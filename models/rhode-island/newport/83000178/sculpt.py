#!/usr/bin/env python3
"""Seamen's Church Institute of Newport (83000178), Newport, Newport County, RI.
Evidence: Seamens Church Institute 1929-30 brick 2.5-story Georgian Revival, high podium, slate gambrel roof, parapetted end walls terminating in paired chimney stacks, high-shouldered profile; Flemish bond, string courses, gauged brick arches, moulded water table; north entrance front and west elevation symmetrical, nine bays long four wide, roughly ninety by thirty feet, nine gabled dormers north with 6/6 sash, segmental-head first/second windows cast-stone lug sills 9/9 sash below modillion cornice, twin twelve-light oculi flanking central entrance, cast-stone architrave broken segmental pediment with urn/pine cone, small single-story rear ell. Photo1 north/west: red brick, slate gambrel, white dormers, paired end chimneys.
Match: Stored top b516f665 score90.0 point-in-footprint area1307.2m2 REJECTED: named Newport Harbor Hotel & Marina merged complex, far larger than documented 90x30ft=251m2. Pool reassignment 30d9eb0c v3 named Seamens Church Institute area332.1m2 h8.98, 59.2m from NRHP point, plan 27.9x12.3m incl rear ell matches documented size. Provisional name/size reassignment.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, sys
from pathlib import Path
REF="83000178"; NAME="Seamen's Church Institute of Newport"; GERS="30d9eb0c-73b1-487b-8817-92ebd650d47c"
ANG=7; EAVE=8.4; TOTAL=12.1
WALL=[0.56, 0.29, 0.22]; ROOF=[0.3, 0.34, 0.38]; ACCENT=[0.12, 0.15, 0.19]; TRIM=[0.82, 0.78, 0.7]; TEXTURE="brick"
ANCHOR=(-71.31571274, 41.48679814)
FOOTPRINTS=[
 {'gersId': '30d9eb0c-73b1-487b-8817-92ebd650d47c', 'version': 3, 'outline': [[-71.3155786, 41.4868886], [-71.3159106, 41.4868586], [-71.315893, 41.4867491], [-71.3158047, 41.4867586], [-71.3156916, 41.4867668], [-71.3156917, 41.4867753], [-71.3155643, 41.48678], [-71.3155674, 41.4868081], [-71.3155786, 41.4868886]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000090000005194957032d451c0cae59a5d52be44406cdd17e137d451c05f63f26151be44404302469737d451c0c0ed64cb4dbe4440149bea2436d451c0fc05161b4ebe4440cd678a4a34d451c0a863df5f4ebe444098c7f54a34d451c013002da74ebe444040129b3432d451c0672c9ace4ebe4440c3ab9b4132d451c0c57652ba4fbe44405194957032d451c0cae59a5d52be4440",-71.31571274,41.48679814)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.1])
def build():
    s=UVSculptor(PTS,T,_th)
    def massing():
        s.walls(-15.4,12.1,-0.5,8.6,0,8.4); s.roof_gable(-15.4,12.1,-0.5,8.6,8.4,12.1,axis="u",over=0.45)
        s.walls(1.4,12.1,-3.5,-0.5,0,3.6); s.box(1.25,12.25,-3.65,-0.35,3.6,3.85,mat="roof")
        s.band(-15.4,12.1,-0.5,8.6,0,1.05,mat="trim",off=0.12)
    def identity():
        bays=[-13.9+i*3.05 for i in range(9)]
        for u in bays:
            if abs(u-(-1.65))>0.6: s.win(((-15.4,8.6),(12.1,8.6)),(u+15.4)/27.5,1.25,1.55,4.15,kind="arch")
            s.win(((-15.4,8.6),(12.1,8.6)),(u+15.4)/27.5,1.25,5.0,7.65,kind="arch")
            s.dormer(u,8.25,"N",8.75,w=1.25,h=1.65,depth=1.7)
        s.win(((-15.4,8.6),(12.1,8.6)),(-1.65+15.4)/27.5,1.9,1.05,4.15,kind="door")
        for du in (-2.15,2.15): s.win(((-15.4,8.6),(12.1,8.6)),(-1.65+du+15.4)/27.5,0.85,2.35,3.25,kind="disc")
        s.box(-3.15,-0.15,8.55,8.95,4.2,4.55,mat="trim"); s.pyramid(-1.65,8.95,1.55,0.45,4.55,5.35,mat="trim")
        s.steps(((-15.4,8.6),(12.1,8.6)),(-1.65+15.4)/27.5,w=2.8,top=1.05,n=5)
        # west 4-bay elevation + east/south irregular
        for v in (0.9,3.1,5.3,7.4):
            s.win(((-15.4,8.6),(-15.4,-0.5)),(8.6-v)/9.1,1.2,1.55,4.15,kind="arch"); s.win(((-15.4,8.6),(-15.4,-0.5)),(8.6-v)/9.1,1.2,5.0,7.65,kind="arch")
        for v in (1.6,4.2,6.8):
            s.win(((12.1,-0.5),(12.1,8.6)),(v+0.5)/9.1,1.15,1.6,4.1,kind="arch"); s.win(((12.1,-0.5),(12.1,8.6)),(v+0.5)/9.1,1.15,5.0,7.6,kind="arch")
        for u in (-12,-7,-2,3,8):
            s.win(((12.1,-0.5),(-15.4,-0.5)),(12.1-u)/27.5,1.2,5.0,7.65,kind="arch")
        # parapet end walls + paired chimneys
        for u in (-15.55,12.25):
            s.box(u-0.28,u+0.28,-0.65,8.75,8.2,11.15,mat="wall")
            for v in (1.35,6.75): s.chimney(u,v,10.6,13.15,w=1.05,mat="wall")
    def refinement():
        s.band(-15.4,12.1,-0.5,8.6,4.55,4.82,mat="trim",off=0.1); s.band(-15.4,12.1,-0.5,8.6,8.05,8.42,mat="trim",off=0.17)
        s.band(-15.4,12.1,-0.5,8.6,1.05,1.32,mat="trim",off=0.09)
    massing(); identity(); refinement()
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.4m/gambrel top 12.1m from 2.5-story podium building text+photo; Overture h8.98 mid-roof.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
