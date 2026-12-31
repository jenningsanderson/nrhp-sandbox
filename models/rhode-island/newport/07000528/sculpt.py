#!/usr/bin/env python3
"""Borden Farm (07000528), Portsmouth, Newport County, RI.
Evidence: Main House c.1865 2.5-story Second Empire west-facing, approx 38x30 ft main block + 22x20 ft ell SE corner, high stone foundation, wood clapboard chamfered cornerboards, asphalt mansard roof 11 pedimented dormers, deep bracketed dentil eaves, 3 brick chimneys, 3-bay west facade paired 1/1 full-height 1st + paired 2nd under bracketed drip caps, 1-story full-width west porch 4 square posts flat roof balustrade double-leaf centre entry elliptical transom, 2-story projecting bay south main block, ell south/east entrances with bracketed hoods, oculus windows north ell. Barn NE/outbuildings east/well house south not modelled.
Match: REJECT top 465c4300 score27.0/13.0m area20.9m2 shed/well-house scale. REASSIGN pool f2ccf8ff 67.8m W of point area197m2: outline = main block west/north + SE ell exactly as documented, westmost farm building on East Main Rd setback, barn candidate 4654ba74 NE of it. Provisional reassignment, complex one-of-several.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials candidate."""
import json, sys
from pathlib import Path
REF="07000528"; NAME="Borden Farm"; GERS="f2ccf8ff-7afa-4efa-b1f6-bf4fe9dada41"
ANG=0; EAVE=7.2; TOTAL=10.6
WALL=[0.9, 0.87, 0.8]; ROOF=[0.28, 0.27, 0.27]; ACCENT=[0.14, 0.18, 0.2]; TRIM=[0.95, 0.93, 0.88]; TEXTURE="clapboard"
ANCHOR=(-71.2462444, 41.6089207)
FOOTPRINTS=[
 {'gersId': 'f2ccf8ff-7afa-4efa-b1f6-bf4fe9dada41', 'version': 4, 'outline': [[-71.2462169, 41.608997], [-71.2463559, 41.6090031], [-71.246365, 41.6088879], [-71.2462447, 41.6088826], [-71.246246, 41.6088659], [-71.2461551, 41.6088619], [-71.2461496, 41.6089318], [-71.2462218, 41.608935], [-71.2462169, 41.608997]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("010300000001000000090000003d4e8704c2cf51c05a2e1b9df3cd44404e6b894bc4cf51c0d1d446d0f3cd44404278b471c4cf51c00eb7e809f0cd44400e542179c2cf51c03e0d73ddefcd44405531957ec2cf51c026135c51efcd4440970f5201c1cf51c0e523ce2fefcd44401a7b40eac0cf51c0493f2b7af1cd4440fca31419c2cf51c0e4310395f1cd44403d4e8704c2cf51c05a2e1b9df3cd4440",-71.2462444,41.6089207)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,0.9])  # ~0.9m wall/opening panels, openings proud
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)

    # u east, v north; west front = -u. Outline: main x-10..2,y-4..9; ell SE
    s.walls(-9.6,1.8,-3.9,8.8,0,7.2)                 # main block 38x30ft approx
    s.B.mansard_rect(-9.6,1.8,-3.9,8.8,7.2,10.6,2.6,mat="roof",bell=True)
    s.walls(1.8,7.7,-6.2,1.4,0,6.8)                  # SE ell 22x20ft approx
    s.B.mansard_rect(1.8,7.7,-6.2,1.4,6.8,9.8,2.2,mat="roof",bell=True)
    s.walls(-5.5,-2.5,-5.6,-3.9,0,6.9)               # 2-story south bay window
    s.box(-5.8,-2.2,-5.9,-3.7,6.9,7.25,mat="roof")
    s.chimney(-4,6.5,9.6,11.4,w=0.8,mat="accent")
    s.chimney(-4,-1.5,9.6,11.4,w=0.8,mat="accent")
    s.chimney(6.2,-2.4,9.0,10.7,w=0.8,mat="accent")

    # west facade 3 bays paired windows; porch full width
    s.win(((-9.6,-3.9),(-9.6,8.8)),0.5,1.7,0.9,3.3,"door")
    for v in (-1.2,2.45,6.1):
        for dv in (-0.62,0.62):
            if abs(v-2.45)<0.1:
                s.win(((-9.6,-3.9),(-9.6,8.8)),(v+dv+3.9)/12.7,0.95,4.3,6.7)
            else:
                s.win(((-9.6,-3.9),(-9.6,8.8)),(v+dv+3.9)/12.7,0.95,1.0,3.6)
                s.win(((-9.6,-3.9),(-9.6,8.8)),(v+dv+3.9)/12.7,0.95,4.3,6.7)
    s.box(-11.8,-9.6,-3.9,8.8,0.55,0.85,mat="trim")  # porch deck
    s.box(-12.0,-9.5,-4.1,9.0,3.35,3.65,mat="roof")  # porch flat roof
    for v in (-3.5,0.4,4.4,8.4): s.column(-11.65,v,0.85,3.35,r=0.13,square=True) if False else s.box(-11.82,-11.48,v-0.17,v+0.17,0.85,3.35,mat="trim")
    s.rail(((-11.7,-3.7),(-11.7,8.6)),0.85,1.75,n=16)
    s.steps(((-9.6,-3.9),(-9.6,8.8)),0.5,w=2.4,top=0.85,n=3)
    # south main + bay, north main
    for u in (-8.2,-0.5):
        s.win(((-9.6,-3.9),(1.8,-3.9)),(u+9.6)/11.4,1.0,1.1,3.4); s.win(((-9.6,-3.9),(1.8,-3.9)),(u+9.6)/11.4,1.0,4.4,6.7)
    for u in (-5.0,-4.0,-3.0):
        s.win(((-5.5,-5.6),(-2.5,-5.6)),(u+5.5)/3.0,0.8,1.1,3.3); s.win(((-5.5,-5.6),(-2.5,-5.6)),(u+5.5)/3.0,0.8,4.3,6.6)
    for u in (-7.5,-4.0,-0.5):
        s.win(((1.8,8.8),(-9.6,8.8)),(1.8-u)/11.4,1.0,1.1,3.4); s.win(((1.8,8.8),(-9.6,8.8)),(1.8-u)/11.4,1.0,4.4,6.7)
    # ell south/east entrances + windows, north oculi
    s.win(((1.8,-6.2),(7.7,-6.2)),0.5,1.1,0.8,3.1,"door")
    for u in (2.8,6.7):
        s.win(((1.8,-6.2),(7.7,-6.2)),(u-1.8)/5.9,0.95,1.1,3.3); s.win(((1.8,-6.2),(7.7,-6.2)),(u-1.8)/5.9,0.95,4.2,6.4)
    s.win(((7.7,-6.2),(7.7,1.4)),0.68,1.1,0.8,3.1,"door")
    s.win(((7.7,-6.2),(7.7,1.4)),0.25,0.95,1.1,3.3); s.win(((7.7,-6.2),(7.7,1.4)),0.5,0.95,4.2,6.4)
    for u in (3.2,5.2): s.win(((7.7,1.4),(1.8,1.4)),(7.7-u)/5.9,0.75,3.9,4.65,"disc")
    # mansard dormers (11 documented): west 3, south 3, north 3, ell east 2
    for v in (-1.2,2.45,6.1): s.dormer(-9.3,v,"W",7.35,w=1.15,h=1.7,depth=1.15)
    for u in (-7.8,-4.0,-0.2): s.dormer(u,-3.6,"S",7.35,w=1.15,h=1.7,depth=1.15)
    for u in (-7.8,-4.0,-0.2): s.dormer(u,8.5,"N",7.35,w=1.15,h=1.7,depth=1.15)
    for v in (-4.2,-0.8): s.dormer(7.4,v,"E",6.95,w=1.1,h=1.6,depth=1.1)

    s.band(-9.6,1.8,-3.9,8.8,0,0.95,mat="accent",off=0.12)   # high stone foundation
    s.band(1.8,7.7,-6.2,1.4,0,0.9,mat="accent",off=0.12)
    s.band(-9.6,1.8,-3.9,8.8,6.85,7.25,mat="trim",off=0.16)  # dentil/bracket eaves
    s.band(1.8,7.7,-6.2,1.4,6.5,6.85,mat="trim",off=0.14)
    s.brackets(((-9.6,-3.9),(-9.6,8.8)),6.85,n=14)
    s.brackets(((-9.6,-3.9),(1.8,-3.9)),6.85,n=12)
    s.box(3.9,5.6,-6.85,-6.15,3.25,3.5,mat="roof")           # ell door hoods
    s.box(7.65,8.35,-1.9,-0.2,3.25,3.5,mat="roof")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m mansard top 10.6m 2.5-story; porch 3.4m; Overture h6.15 low for mansard, not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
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
