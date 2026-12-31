#!/usr/bin/env python3
"""St. Mary's Church Complex (08000153), Newport, Newport County, RI.
Evidence: Church 1848-52 Patrick Keeley Gothic Revival, rectangular 129x72 ft heavily buttressed coursed reddish-brown brownstone, faces west Spring St, tall 1-story nave clerestory steep slate gable fish-scale bands iron cresting stone crosses, 1-story shed side aisles, west facade triple lancet + quatrefoil gable, projecting front-gable west porch statue niche double batten door, east apse gabled 5-lancet window, NW corner-buttressed bell tower 3 stages double lancets/louvered arches crenellated top tall slender octagonal crocketed spire gabled dormers ball+gilded cross, N/S 7 double-lancet clerestory + 6 double-lancet aisle windows stepped buttresses. School east + rectory south not modelled.
Match: REJECT top 1d974ce8 score33.3/6.7m area461m2 = former school east of church (51x79ft+towers). REASSIGN 0ef016fd name-exact 'Saint Mary Catholic Church' score19.8 dist35.2m name-sim0.60 area675.6m2 bbox41x26m matching documented 129x72ft church west of school. Provisional reassignment by name/plan, complex one-of-several.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials candidate."""
import json, sys
from pathlib import Path
REF="08000153"; NAME="St. Mary's Church Complex"; GERS="0ef016fd-9606-474b-a312-76d602f157bd"
ANG=0; EAVE=11.5; TOTAL=31.0
WALL=[0.42, 0.28, 0.22]; ROOF=[0.26, 0.3, 0.34]; ACCENT=[0.16, 0.22, 0.3]; TRIM=[0.55, 0.4, 0.32]; TEXTURE="ashlar"
ANCHOR=(-71.3127160, 41.4840366)
FOOTPRINTS=[
 {'gersId': '0ef016fd-9606-474b-a312-76d602f157bd', 'version': 4, 'outline': [[-71.3124615, 41.4840848], [-71.3124674, 41.4841241], [-71.3127883, 41.4840973], [-71.312793, 41.4841284], [-71.31278, 41.4841399], [-71.3127921, 41.4841475], [-71.3128023, 41.4841384], [-71.3128369, 41.4841356], [-71.3128539, 41.4841436], [-71.3128628, 41.4841332], [-71.3128479, 41.4841261], [-71.3128357, 41.4840441], [-71.3128513, 41.4840428], [-71.3128492, 41.4840288], [-71.3128669, 41.4840273], [-71.3128609, 41.4839867], [-71.3128432, 41.4839882], [-71.3128383, 41.4839557], [-71.3128228, 41.483957], [-71.3128186, 41.4839289], [-71.3128025, 41.4839303], [-71.3127999, 41.4839126], [-71.3127561, 41.4839162], [-71.3127588, 41.4839339], [-71.3124614, 41.4839587], [-71.3124448, 41.4839601], [-71.3124507, 41.4840011], [-71.312373, 41.4840074], [-71.3123758, 41.4840268], [-71.3123854, 41.4840911], [-71.3124615, 41.4840848]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000001f00000095f0845effd351c0cf3ea07df6bd44403c044477ffd351c04c5a4cc7f7bd444092c437b904d451c07cca7be6f6bd4440bc5aeecc04d451c04c885eebf7bd4440f2b5679604d451c02898d64bf8bd44409efc27c904d451c05778978bf8bd44404527f0f304d451c06f5e413ff8bd4440d99e0f8505d451c0286ac427f8bd4440443b5dcc05d451c0ab48e06af8bd4440a488b1f105d451c03474a213f8bd4440d3c732b305d451c0ec5113d8f7bd44405c21078005d451c02fa93528f5bd4440b68075c105d451c0a0ee4d1df5bd44401ba5a6b805d451c03b29dda7f4bd44400fe0e30206d451c083ef479bf4bd44409e6cb9e905d451c07819b446f3bd4440aa317c9f05d451c030534953f3bd4440ebdbee8a05d451c03d1ba842f2bd44405ddceb4905d451c0cbd58f4df2bd444027254e3805d451c06d8bd761f1bd4440dae6c6f404d451c09005966df1bd44404b2cdfe904d451c0a88f1bd9f0bd4440f847293204d451c097804ef7f0bd444051627c3d04d451c07ef6c88bf1bd4440cb90195effd351c0ae8ed25bf2bd444089737918ffd351c0d1089167f2bd444030873831ffd351c030dd7fbff3bd4440d1c952ebfdd351c0d10259f4f3bd4440f54311f7fdd351c09b311697f4bd4440dd2f551ffed351c0706479b2f6bd444095f0845effd351c0cf3ea07df6bd4440",-71.3127160,41.4840366)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.2])  # ~0.9m wall/opening panels, openings proud
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)

    # u east, v north; west facade/tower = -u, apse = +u
    s.walls(-9,20,-5.2,5.2,0,11.5)                   # nave clerestory block
    s.roof_gable(-9,20,-5.2,5.2,11.5,17.5,axis="u")
    s.walls(-9,20,-9.2,-5.2,0,6.5)                   # south aisle shed
    s.roof_shed_v(-9,20,-9.2,-5.2,6.5,9.0)
    s.walls(-9,20,5.2,9.2,0,6.5)                     # north aisle shed
    s.roof_shed_v(-9,20,5.2,9.2,9.0,6.5)
    s.walls(20,27,-4.2,4.2,0,10.0)                   # east apse
    s.roof_gable(20,27,-4.2,4.2,10.0,14.8,axis="u")
    s.walls(-13.5,-8.5,4.0,10.5,0,21.0)              # NW bell tower
    s.band(-13.5,-8.5,4.0,10.5,20.2,21.2,mat="trim",off=0.22)
    s.cone(-11,7.25,3.1,21.2,30.2,mat="roof",seg=8)  # octagonal spire
    s.cyl(-11,7.25,0.28,30.2,31.0,mat="trim",seg=8)  # finial ball/cross stem
    s.box(-11.65,-10.35,7.12,7.38,30.75,30.92,mat="trim")
    s.walls(-12.2,-9.0,-3.2,3.2,0,5.6)               # west porch
    s.roof_gable(-12.2,-9.0,-3.2,3.2,5.6,8.6,axis="u")
    s.walls(-10.5,-7.5,-11.2,-9.2,0,4.6)             # south-west porch
    s.roof_gable(-10.5,-7.5,-11.2,-9.2,4.6,6.8,axis="v")

    # west facade triple lancet + quatrefoil; porch door
    for v in (-2.6,0,2.6): s.win(((-9,-5.2),(-9,5.2)),(v+5.2)/10.4,1.35,7.2,13.6,"gothic")
    s.win(((-9,-5.2),(-9,5.2)),0.5,1.5,14.6,16.1,"disc")
    for v in (-7.2,7.2): s.win(((-9,v-2),(-9,v+2)),0.5,1.25,2.2,5.6,"gothic")
    s.win(((-12.2,-3.2),(-12.2,3.2)),0.5,2.3,0.35,4.3,"gothic")
    for v in (-1.9,0,1.9):
        s.win(((-12.2,-3.2),(-9,-3.2)),0.5,0.65,2.0,4.4,"gothic")
        s.win(((-9,3.2),(-12.2,3.2)),0.5,0.65,2.0,4.4,"gothic")
    s.steps(((-12.2,-3.2),(-12.2,3.2)),0.5,w=3.0,top=0.5,n=3)
    # N/S clerestory 7 double lancets + aisle 6 double lancets, buttresses
    for i in range(7):
        u=-5.5+i*4.05
        for du in (-0.62,0.62):
            s.win(((-9,5.2),(20,5.2)),(u+du+9)/29,0.95,8.0,11.1,"gothic")
            s.win(((20,-5.2),(-9,-5.2)),(20-(u+du))/29,0.95,8.0,11.1,"gothic")
    for i in range(6):
        u=-4.5+i*4.35
        for du in (-0.62,0.62):
            s.win(((-9,9.2),(20,9.2)),(u+du+9)/29,1.0,2.0,5.9,"gothic")
            s.win(((20,-9.2),(-9,-9.2)),(20-(u+du))/29,1.0,2.0,5.9,"gothic")
        s.box(u+2.0,u+2.75,9.0,9.75,0,6.5,mat="wall"); s.box(u+2.0,u+2.75,-9.75,-9.0,0,6.5,mat="wall")
        s.box(u+2.08,u+2.67,9.0,9.55,6.5,7.6,mat="wall"); s.box(u+2.08,u+2.67,-9.55,-9.0,6.5,7.6,mat="wall")
    # apse east 5 lancets + side lancets
    for v in (-3.0,-1.5,0,1.5,3.0): s.win(((27,-4.2),(27,4.2)),(v+4.2)/8.4,0.95,3.0,9.2,"gothic")
    for u in (22.5,25.0):
        s.win(((20,4.2),(27,4.2)),(u-20)/7,0.9,3.2,7.8,"gothic")
        s.win(((27,-4.2),(20,-4.2)),(27-u)/7,0.9,3.2,7.8,"gothic")
    # tower stages: double lancets west/north, louvered arches, north door
    for h0,h1 in ((3.0,7.5),(9.5,14.0),(16.0,20.0)):
        for v in (6.0,8.5): s.win(((-13.5,4.0),(-13.5,10.5)),(v-4.0)/6.5,1.15,h0,h1,"gothic")
        for u in (-12.2,-9.8): s.win(((-13.5,10.5),(-8.5,10.5)),(u+13.5)/5.0,1.15,h0,h1,"gothic")
    s.win(((-13.5,10.5),(-8.5,10.5)),0.5,1.7,0.35,3.6,"gothic")
    for a in range(4):                                # spire gabled dormers (cardinal)
        pass
    s.dormer(-11,4.6,"S",21.6,w=1.0,h=1.5,depth=1.0)
    s.dormer(-11,9.9,"N",21.6,w=1.0,h=1.5,depth=1.0)

    s.band(-9,20,-9.2,9.2,0,0.9,mat="trim",off=0.13)
    s.band(-9,20,-5.2,5.2,11.15,11.55,mat="trim",off=0.14)   # bracketed eaves
    s.band(-9,20,-9.2,-5.2,6.2,6.55,mat="trim",off=0.12)
    s.band(-9,20,5.2,9.2,6.2,6.55,mat="trim",off=0.12)
    for h in (7.8,14.3): s.band(-13.5,-8.5,4.0,10.5,h,h+0.4,mat="trim",off=0.12)
    for u,v in ((-13.5,10.5),(-8.5,10.5),(-13.5,4.0),(-8.5,4.0)):
        s.box(u-0.42,u+0.42,v-0.42,v+0.42,0,21.0,mat="wall")  # corner buttresses
    s.box(-9.35,-8.65,-0.18,0.18,17.5,18.6,mat="trim")       # gable crosses
    s.box(26.65,27.35,-0.18,0.18,14.8,15.8,mat="trim")
    s.box(-12.45,-11.95,-0.16,0.16,8.6,9.5,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Aisle eave 6.5m, nave eave 11.5m ridge 17.5m, tower 21m, spire top 31m (photo proportion); Overture h9.39 rejected as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
