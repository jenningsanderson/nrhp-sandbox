#!/usr/bin/env python3
"""Kingscote (73000058), Newport, Newport County, RI.
Evidence: Victorian cottage orne 1839-41, timber frame on low smooth coursed granite foundation, brick-filled walls faced horizontal matched boarding painted stone-grey, trim red and black, red slate roof; irregular plan/masses/heights, one-and-a-half storeys west and two-and-a-half east, varied gables/dormers/porches; main front south, wide Tudor-arched front door flanked narrow stained-glass windows in partially recessed porch with concave shed roof and sawn pendants; west steep gables deep eaves bargeboards/pinnacles, gabled dormers, Tudor drip-moulds, small rectangular bay capped by machicolation; east block hipped roof/hipped dormers, semi-hexagonal south bay, Bellevue Ave east facade four bays with one-story porch slim clustered columns concave roof; tall slender chimneys; rambling storey-and-half domestic wing north-west; 1880-81 three-storey grey-shingled hipped dining block inserted. Stable separate, unmodelled.
Match: Chosen d5685254 v2 score77.8/9.5m area535m2 name 'Kingscote Mansion' polygon-overlap 1.00. Confident; one-of-several (stable grounds building separate).
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import json, sys
from pathlib import Path
REF="73000058"; NAME="Kingscote"; GERS="d5685254-9b86-4ed5-a537-92bebb6be67a"
ANG=-5; EAVE=8.6; TOTAL=12.6
WALL=[0.60, 0.60, 0.57]; ROOF=[0.54, 0.27, 0.22]; ACCENT=[0.14, 0.16, 0.18]; TRIM=[0.46, 0.20, 0.16]; TEXTURE="clapboard"
ANCHOR=(-71.30903828, 41.48153282)
FOOTPRINTS=[
 {'gersId': 'd5685254-9b86-4ed5-a537-92bebb6be67a', 'version': 2, 'outline': [[-71.3091011, 41.4816628], [-71.3092613, 41.4816727], [-71.3092716, 41.4816133], [-71.3091873, 41.4816045], [-71.3091873, 41.4815696], [-71.3091289, 41.4815657], [-71.3091328, 41.481487], [-71.3090848, 41.4814821], [-71.3090861, 41.4814646], [-71.3090277, 41.4814578], [-71.309029, 41.4814219], [-71.3089473, 41.481416], [-71.3089279, 41.4813879], [-71.308863, 41.481382], [-71.3088332, 41.4814073], [-71.3088163, 41.4815249], [-71.3089485, 41.4815395], [-71.3089447, 41.4815746], [-71.3089872, 41.4815772], [-71.3089854, 41.4815935], [-71.3090138, 41.4815952], [-71.3090106, 41.4816244], [-71.3091047, 41.4816303], [-71.3091011, 41.4816628]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000001800000017eafa4fc8d351c093d96a20a7bd4440c85ae8efcad351c021f07673a7bd444039e51b1bcbd351c0c9682e81a5bd4440ab7587b9c9d351c0a08d5c37a5bd4440ab7587b9c9d351c0b85f9912a4bd4440e7ef94c4c8d351c00b30e2f1a3bd4440bd87f0d4c8d351c07e39b35da1bd444034ec9c0bc8d351c0018e9834a1bd44407cc91011c8d351c04397cba1a0bd4440b8431e1cc7d351c0bab3c068a0bd4440ff209221c7d351c0020a9a3b9fbd4440006ce5cac5d351c0b5e21b0a9fbd44409bd48679c5d351c05698631e9ebd444072fc5069c4d351c00971e5ec9dbd4440d17a53ecc3d351c020c720c19ebd4440313e71a5c3d351c0d6daa09ba2bd44407de9edcfc5d351c0b81d1a16a3bd444071b1fdbfc5d351c0caca8a3ca4bd44407db83f72c6d351c0e73f5a52a4bd444041fcb26ac6d351c0ac3b16dba4bd4440d040d1e1c6d351c08ef458e9a4bd4440824765d4c6d351c0527a4bdea5bd44408e62145fc8d351c09fa1c90fa6bd444017eafa4fc8d351c093d96a20a7bd4440",-71.30903828,41.48153282)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.2])
def build():
    s=UVSculptor(PTS,T,_th)
    s.gable_panel_step=1.2

    s.walls(4,17,-14,1,0,8.6); s.roof_hip(4,17,-14,1,8.6,12.0,4.0)  # east hipped block
    s.walls(-7,5,-7,6,0,5.6); s.roof_gable(-7,5,-7,6,5.6,9.9,axis="v",over=0.45)  # steep south gable, not hip
    s.walls(-12,-3,0,11,0,9.2); s.roof_gable(-12,-3,0,11,9.2,12.6,axis="v",over=0.45)  # west steep gable
    s.walls(-19,-11,6,15,0,5.2); s.roof_gable(-19,-11,6,15,5.2,8.9,axis="v",over=0.4)
    # semi-hexagonal south bay, distinct, with pyramidal cap
    s.prism([(7.5,-13.8),(13.5,-13.8),(14.4,-15.2),(12.6,-16.5),(8.4,-16.5),(6.6,-15.2)],0,7.4,mat="wall")
    s.pyramid(10.5,-15.1,3.9,1.9,7.4,9.1,mat="roof")
    # bargeboards on steep south/west gables (trim strips along slopes)
    for (a,b,c,d) in [((-7,-7.5,5.5),(-1,-7.5,9.85),(-1,-7.5,10.2),(-7,-7.5,5.85)),
                      ((-1,-7.5,9.85),(5,-7.5,5.5),(5,-7.5,5.85),(-1,-7.5,10.2)),
                      ((-12,-0.5,9.1),(-7.5,-0.5,12.55),(-7.5,-0.5,12.9),(-12,-0.5,9.45)),
                      ((-7.5,-0.5,12.55),(-3,-0.5,9.1),(-3,-0.5,9.45),(-7.5,-0.5,12.9))]:
        s.B.roof_quad("trim",(s.T(a[0],a[1]),a[2]),(s.T(b[0],b[1]),b[2]),(s.T(c[0],c[1]),c[2]),(s.T(d[0],d[1]),d[2]))
    # --- identity/openings ---
    s.win(((-7,-7),(5,-7)),(0+7)/12,1.7,0.25,3.6,"gothic",mat="trim")
    for u in (-1.6,1.6):
        s.win(((-7,-7),(5,-7)),(u+7)/12,0.55,0.7,3.3,mat="accent")
    s.box(-2.6,2.6,-8.3,-6.9,3.75,4.05,mat="trim")
    for u in (-2.35,2.35): s.column(u,-8.15,0.2,3.75,r=0.13,mat="trim")
    for u in (-5.2,3.8):
        s.win(((-7,-7),(5,-7)),(u+7)/12,1.15,1.15,3.55)
        s.win(((-7,-7),(5,-7)),(u+7)/12,1.0,4.15,5.35)
    # machicolated bay left of entrance: corbelled overhanging parapet with slots
    s.walls(-6.4,-3.6,-8.4,-7,0,4.4)
    for i in range(3):
        s.box(-6.55-i*0.14,-3.45+i*0.14,-8.55-i*0.14,-6.9,4.4+i*0.24,4.64+i*0.24,mat="trim")
    for u in (-5.7,-5.0,-4.3):
        s.box(u-0.16,u+0.16,-8.95,-8.72,4.72,5.12,mat="accent")  # machicolation slots
    s.win(((-6.4,-8.4),(-3.6,-8.4)),0.5,1.35,1.0,3.6)
    s.win(((-6.4,-8.4),(-6.4,-7)),0.5,0.8,1.2,3.4)
    s.win(((-3.6,-7),(-3.6,-8.4)),0.5,0.8,1.2,3.4)
    for v in (-11,-7.5,-4,-0.5):
        s.win(((17,-14),(17,1)),(v+14)/15,1.35,0.7,4.1)
        s.win(((17,-14),(17,1)),(v+14)/15,1.2,4.9,7.9)
    for v in (-12.5,-9,-5.5,-2):
        s.column(18.35,v,0.3,3.9,r=0.13,mat="trim")
    s.box(17.0,18.65,-13.6,0.6,3.9,4.25,mat="trim")
    s.roof_shed_u(17.0,18.8,-13.8,0.8,4.75,4.25)
    for u in (7,10.5,14):
        s.win(((17,-14),(4,-14)),(17-u)/13,1.25,1.0,4.0)
        s.win(((17,-14),(4,-14)),(17-u)/13,1.15,4.9,7.9)
    # south/rear fenestration at documented density + Tudor drip moulds
    for u in (-5.2,3.8):
        s.box(u-0.8,u+0.8,-7.22,-6.92,3.6,3.82,mat="trim")
        s.box(u-0.7,u+0.7,-7.22,-6.92,5.4,5.6,mat="trim")
    s.win(((-7,-7),(5,-7)),0.5,1.0,6.2,8.4,"gothic",mat="accent")  # south gable window
    for u in (6.5,14.5):
        s.win(((17,-14),(4,-14)),(17-u)/13,1.15,1.0,4.0)
        s.win(((17,-14),(4,-14)),(17-u)/13,1.05,4.9,7.9)
    for seg in [((8.4,-16.5),(12.6,-16.5)),((6.6,-15.2),(8.4,-16.5)),((12.6,-16.5),(14.4,-15.2))]:
        s.win(seg,0.5,1.25,1.0,3.9); s.win(seg,0.5,1.1,4.6,6.9)
    for u in (-10,-7.5,-5):  # rear/north dining block
        s.win(((-12,11),(-3,11)),(u+12)/9,1.1,1.2,3.9)
        s.win(((-12,11),(-3,11)),(u+12)/9,1.05,4.6,7.2)
        s.win(((-12,11),(-3,11)),(u+12)/9,1.0,7.7,9.0)
        s.box(u-0.75,u+0.75,10.92,11.22,3.95,4.17,mat="trim")
    for u in (-4,0,3.5):  # central rear
        s.win(((5,6),(-7,6)),(5-u)/12,1.1,1.2,3.7)
        s.win(((5,6),(-7,6)),(5-u)/12,1.0,4.15,5.35)
    for u in (7,10.5,14):  # east block rear
        s.win(((4,1),(17,1)),(u-4)/13,1.2,1.0,4.0)
        s.win(((4,1),(17,1)),(u-4)/13,1.1,4.9,7.9)
    for v in (-3,0,3):  # central west
        s.win(((-7,6),(-7,-7)),(6-v)/13,1.05,1.2,3.7)
    for u in (-16.5,-13.5):
        s.win(((-19,6),(-11,6)),(u+19)/8,1.0,1.1,3.3)
        s.win(((-19,15),(-11,15)),(u+19)/8,1.0,1.1,3.3)
        s.win(((-19,6),(-11,6)),(u+19)/8,0.95,3.6,4.9)
        s.win(((-19,15),(-11,15)),(u+19)/8,0.95,3.6,4.9)
    for v in (-11,-7,-3):
        s.win(((4,-14),(4,1)),(v+14)/15,1.05,1.2,3.9)
        s.win(((4,-14),(4,1)),(v+14)/15,1.0,4.9,7.9)
    for v in (8.5,12.5):
        s.win(((-19,15),(-19,6)),(15-v)/9,1.0,1.1,3.3)
        s.win(((-11,6),(-11,15)),(v-6)/9,1.0,1.1,3.3)
    for v in (2.5,5.5,8.5):
        s.win(((-12,11),(-12,0)),(11-v)/11,1.1,1.2,3.8)
        s.win(((-12,11),(-12,0)),(11-v)/11,1.05,4.6,7.2)
        s.win(((-12,11),(-12,0)),(11-v)/11,1.0,7.7,9.0)
    # --- materials/refinement ---
    s.band(4,17,-14,1,0,0.65,mat="trim",off=0.12)
    s.band(-7,5,-7,6,0,0.65,mat="trim",off=0.12)
    s.dormer(-4.5,-5.6,"S",5.85,w=1.1,h=1.55,depth=1.3)
    s.dormer(2.8,-5.6,"S",5.85,w=1.1,h=1.55,depth=1.3)
    s.dormer(16.0,-7.5,"E",8.85,w=1.1,h=1.4,depth=1.25)
    s.dormer(16.0,-2.0,"E",8.85,w=1.1,h=1.4,depth=1.25)
    for u,v,z in ((-6.7,-6.7,5.6),(4.7,-6.7,5.6),(-11.7,0.3,9.2),(-3.3,0.3,9.2),(-18.7,14.7,5.2),(-11.3,14.7,5.2)):
        s.box(u-0.27,u+0.27,v-0.27,v+0.27,z-0.5,z+0.35,mat="trim")  # pinnacle base on wall corner
        s.cone(u,v,0.30,z+0.35,z+1.75,mat="trim",seg=8)
    s.cone(-1,-7.3,0.26,9.9,11.2,mat="trim",seg=8)  # south gable finial, attached at apex
    for u,v,z in ((7,-8,11.2),(13,-3,11.2),(-2,0,9.0),(-7.5,5.5,11.6),(-15,10.5,8.2)):
        s.chimney(u,v,z,z+2.3,w=0.72,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m/total 12.4m from documented storeys/form in nomination Section 7 and photos.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
