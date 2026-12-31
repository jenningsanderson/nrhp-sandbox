#!/usr/bin/env python3
"""Redwood Library (66000015), Newport, Newport County, RI.
Evidence: 1747-50 Peter Harrison one-story frame temple, central room '26 feet wide by 36 feet long', west front pedimented four-column Doric portico, entablature around building, two office wings forming half-pediments, east front plain Doric pediment three Venetian windows in arches, exterior wood cut to resemble rusticated stone, shell/dolphin doorframe; later additions east within merged library footprint, octagonal garden pavilion separate.
Match: Chosen 2d5342e7 v1 score82.8 dist4.3m named 'Redwood Library and Athenaeum' area1182.3m2: library+additions merged/too-big; documented 1748 temple inset at west end, later east addition as lower secondary mass.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 16 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials, stage-5 judge fixes, stage-7 re-judge fixes (candidate)."""
import json, sys
from pathlib import Path
REF="66000015"; NAME="Redwood Library"; GERS="2d5342e7-560e-41e8-b447-ce4861dcb521"
ANG=16; EAVE=6.4; TOTAL=9.6
WALL=[0.93,0.91,0.86]; ROOF=[0.42,0.44,0.46]; ACCENT=[0.23,0.31,0.39]; TRIM=[0.97,0.95,0.91]; TEXTURE="ashlar"
ANCHOR=(-71.30833916, 41.48649591)
FOOTPRINTS=[
 {'gersId': '2d5342e7-560e-41e8-b447-ce4861dcb521', 'version': 1, 'outline': [[-71.3083652, 41.4864273], [-71.3083715, 41.4864432], [-71.3083495, 41.4864481], [-71.3083153, 41.4863623], [-71.3082105, 41.4863857], [-71.308217, 41.4864022], [-71.3081908, 41.4864081], [-71.3081705, 41.4863572], [-71.3080453, 41.4863852], [-71.3080825, 41.4864786], [-71.3080893, 41.486477], [-71.3080959, 41.4864938], [-71.3079742, 41.486521], [-71.3080287, 41.486658], [-71.3081479, 41.4866313], [-71.3081515, 41.4866403], [-71.3082588, 41.4866164], [-71.3082512, 41.4865973], [-71.3082875, 41.4865892], [-71.3083064, 41.4866367], [-71.3084149, 41.4866124], [-71.3083963, 41.4865658], [-71.3084184, 41.4865609], [-71.3084259, 41.4865799], [-71.3085465, 41.4865529], [-71.3085429, 41.4865439], [-71.3086627, 41.4865171], [-71.3086518, 41.4864897], [-71.3086955, 41.4864799], [-71.3086629, 41.4863978], [-71.3086191, 41.4864075], [-71.3086095, 41.4863835], [-71.3084897, 41.4864102], [-71.3084858, 41.4864004], [-71.3083652, 41.4864273]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform, P,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000230000005e4e6441bcd351c0d8b0f03f43be44402fe1d05bbcd351c048ae51c543be44403b8f8affbbd351c0c5596cee43be4440d0961870bbd351c0f140ae1e41be44402a7288b8b9d351c0fc5ef9e241be44408fc4cbd3b9d351c0ead9626d42be444066bbe765b9d351c03701e19e42be4440e3c5c210b9d351c04a16e6f340be4440f04ba203b7d351c014a1c7de41be4440137ea99fb7d351c0189a46ee44be4440d8ef2ebcb7d351c0cba0dae044be444007a2ddd7b7d351c0775ac86d45be4440c1406bd9b5d351c09be8f35146be4440ae2e02beb6d351c01b2b31cf4abe44403035f8b1b8d351c0e05a37ef49be4440a7ad11c1b8d351c033b5b63a4abe4440122d1e83bad351c040d9397249be4440fabc3d63bad351c034e900d248be444000917efbbad351c01c4b0e8e48be44407149c44abbd351c045c4831c4abe44405846d911bdd351c0fee9ab5049be444046add5c3bcd351c0112dc3c947be4440045f8720bdd351c09481a8a047be4440526ffc3fbdd351c00bb20a4048be4440e6b2d139bfd351c011a38c5d47be44406f3ab82abfd351c0be480d1247be4440af7f3221c1d351c0eeb83c3146be444080b67af3c0d351c0a1ab634b45be4440083bc5aac1d351c0a7542ef944be4440443f0922c1d351c055ec794842be4440f15a536ac0d351c0ba83d89942be4440096f0f42c0d351c032e884d041be4440c829954bbed351c06db87eb042be4440f291393bbed351c07361495e42be44405e4e6441bcd351c0d8b0f03f43be4440",-71.30833916,41.48649591)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th, gable_panel_step=1.4)

    # u east, v north; 1748 temple west, additions east
    # 1748 temple dominant; half-pediment office wings; east addition subordinate/inset
    s.walls(-24,-12,-4.5,4.5,0.8,6.8); s.roof_gable(-24,-12,-4.5,4.5,6.8,8.3,axis="u",over=0.35)  # low temple roof behind pediment
    s.walls(-24,-17,4.5,9.0,0.8,5.0); s.roof_shed_v(-24,-17,4.5,9.0,6.4,5.0)
    s.walls(-24,-17,-9.0,-4.5,0.8,5.0); s.roof_shed_v(-24,-17,-9.0,-4.5,5.0,6.4)
    for sgn in (-1,1):  # half-pediments: triangle to entablature + raking cornice
        s.B.g.triangle("wall",P(s.T(-24.06,sgn*4.5),4.95),P(s.T(-24.06,sgn*9.0),4.95),P(s.T(-24.06,sgn*4.5),6.82))
        s.B.g.quad("trim",P(s.T(-24.22,sgn*9.05),4.82),P(s.T(-24.22,sgn*4.45),6.7),
                   P(s.T(-24.22,sgn*4.45),6.95),P(s.T(-24.22,sgn*9.05),5.07),u=3,v=1)
        s.box(-24.2,-23.88,min(sgn*4.5,sgn*9.0),max(sgn*4.5,sgn*9.0),4.7,5.0,mat="trim")
        s.box(-24.16,-23.9,sgn*8.72-0.16,sgn*8.72+0.16,0.8,4.95,mat="trim")  # wing corner pilaster
    s.walls(-12,-1,-5,5,0,3.9); s.roof_hip(-12,-1,-5,5,3.9,5.25,3.6)  # documented 1875/1913 east addition, subordinate inset
    s.box(-28,-24,-5.2,5.2,0,0.85,mat="trim")
    # ==IDENT==
    for v in (-4.2,-1.4,1.4,4.2): s.column(-27.2,v,0.85,6.3,r=0.34)
    s.box(-28,-23.8,-5.6,5.6,6.3,7.0,mat="trim")  # portico entablature
    # proper triangular portico pediment: front triangle + two roof slopes to temple
    s.B.g.triangle("wall",P(s.T(-28,-5.6),7.0),P(s.T(-28,5.6),7.0),P(s.T(-28,0),9.55))
    s.B.roof_quad("roof",(s.T(-28,-5.6),7.0),(s.T(-23.8,-5.6),7.0),(s.T(-23.8,0),9.55),(s.T(-28,0),9.55))
    s.B.roof_quad("roof",(s.T(-23.8,5.6),7.0),(s.T(-28,5.6),7.0),(s.T(-28,0),9.55),(s.T(-23.8,0),9.55))
    s.win(((-28,1.2),(-28,-1.2)),0.5,0.9,7.45,8.35,"disc",mat="trim")
    s.win(((-24,4),(-24,-4)),0.5,1.7,0.85,4.4,"door")
    for v in (-2.6,2.6): s.win(((-24,4),(-24,-4)),(4-v)/8,1.25,1.7,4.5)
    for v in (-6.3,6.3):
        s.win(((-24,9.0),(-24,4.5)) if v>0 else ((-24,-4.5),(-24,-9.0)),0.5,1.35,1.8,4.3)
    s.steps(((-28,5.2),(-28,-5.2)),0.5,w=7,top=0.85,n=4)
    for u in (-20,-16.5):
        s.win(((-24,-4.5),(-12,-4.5)),(u+24)/12,1.25,1.9,4.8,"arch")
        s.win(((-12,4.5),(-24,4.5)),(-12-u)/12,1.25,1.9,4.8,"arch")
    for u in (-9.5,-6.5,-3.5):
        s.win(((-12,-5),(-1,-5)),(u+12)/11,1.2,1.1,3.45,"arch")
        s.win(((-1,5),(-12,5)),(-1-u)/11,1.2,1.1,3.45,"arch")
    for v in (-2.8,0,2.8):  # addition east end: proud boxes (poly outward flips)
        s.box(-1.04,-0.8,v-0.68,v+0.68,1.02,3.52,mat="trim"); s.box(-0.88,-0.68,v-0.55,v+0.55,1.1,3.45,mat="accent")
    # ==MAT==
    s.band(-24,-12,-4.5,4.5,6.25,6.82,mat="trim",off=0.17)  # continuous entablature
    for hh in (1.7,2.6,3.5,4.4,5.3): s.band(-24,-12,-4.5,4.5,hh,hh+0.14,mat="trim",off=0.055)  # rustication bands
    s.band(-12,-1,-5,5,3.58,3.92,mat="trim",off=0.13)
    s.band(-24,-12,-4.5,4.5,0,0.85,mat="trim",off=0.14)
    for u in (-22,-19):
        s.win(((-24,-9.0),(-17,-9.0)),(u+24)/7,1.2,1.8,4.3,"arch"); s.win(((-17,9.0),(-24,9.0)),(-17-u)/7,1.2,1.8,4.3,"arch")
    # shell/dolphin doorframe band (tablet + shell disc over west door)
    s.box(-24.28,-23.95,-1.35,1.35,4.45,4.95,mat="trim"); s.win(((-24.3,0.9),(-24.3,-0.9)),0.5,0.85,4.5,5.35,"disc",mat="trim")
    for vv in (-1.15,1.15): s.box(-24.24,-23.96,vv-0.16,vv+0.16,0.85,4.5,mat="trim")

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 9.6m from documented stories/form; see README.',photo_credit="NRHP nomination Text/Photos (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=7,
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
