#!/usr/bin/env python3
"""Upper Rockville Mill (06000552), Hopkinton, Washington County, RI.
Evidence: Main mill 1844-45: 3.5 storeys, 102x52 ft, 13 bays south with projecting centre stair tower, 7 bays sides, granite foundation/walls/trim through 2nd floor, belt course between floors.
Evidence: Flank-gable asphalt roof, brick chimneys at east/west ends, full-length clerestory monitor; 3rd floor + monitor clapboard (pale in Photo 2 west gable), heavy wood gable trim/deep cornice.
Evidence: Stair tower 2 storeys, front gable, recessed loading door above entrance, pulley brace at peak; 12/12 sash 1st, 6/6 2nd, clerestory paired casements. Auxiliary 52x21ft 2-storey granite building ~25ft east unmodelled.
Match: REASSIGNED: supplied candidates 115-187m from NRHP point are village houses, rejected. NRHP point (-71.759566,41.522347) is ~230m north of published coordinate 41.52026,-71.76027. Chosen 8db316b7 v2 area ~580m2 h6.52(ML), centroid 2m from published coordinate, 102x52ft plan + stair tower; auxiliary 70e6e5a2 (127m2) sits ~27m east as text states, confirming identity. Main mill only.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="06000552"; NAME="Upper Rockville Mill"; GERS="8db316b7-4d33-4221-8cdb-444b4e3d78a3"
ANG=0; EAVE=10.6; TOTAL=14.6
WALL=[0.58, 0.55, 0.5]; ROOF=[0.27, 0.26, 0.25]; ACCENT=[0.4, 0.36, 0.32]; TEXTURE="ashlar"
ANCHOR=(-71.76029965, 41.52021467)
FOOTPRINTS=[
 {'gersId': '8db316b7-4d33-4221-8cdb-444b4e3d78a3', 'version': 2, 'outline': [[-71.7600866, 41.5203201], [-71.7604714, 41.5203565], [-71.7604974, 41.5202019], [-71.7603369, 41.5201867], [-71.7603421, 41.520156], [-71.7602777, 41.5201499], [-71.7602725, 41.5201807], [-71.7601126, 41.5201656], [-71.7600866, 41.5203201]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000002e484442a5f051c0c9795ad999c24440c6223c90abf051c069e1b20a9bc244405b6c49fdabf051c096e8d1f995c244404adc195ca9f051c03628507a95c244406851e971a9f051c0ba68c87894c244403358cc63a8f051c043c29c4594c2444015e3fc4da8f051c05441fb4795c24440c39151afa5f051c08a4050c994c244402e484442a5f051c0c9795ad999c24440",-71.76029965,41.52021467)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    # stage-1 massing: 31x15.8m granite block, clapboard third floor, monitor, stair tower
    s.walls(-15.5,15.5,-3,12.8,0,7.4)
    s.walls(-15.5,15.5,-3,12.8,7.4,10.6,mat="trim")
    s.roof_gable(-15.5,15.5,-3,12.8,10.6,13.4,axis="u",gable="trim")
    s.walls(-14.5,14.5,2.7,7.1,12.55,13.9,mat="trim"); s.roof_gable(-14.5,14.5,2.7,7.1,13.9,14.6,axis="u",over=0.2,gable="trim")
    s.walls(-1.6,1.6,-6.8,-3,0,7.4); s.roof_gable(-1.6,1.6,-6.8,-3,7.4,9.3,axis="v")
    # STAGE2
    # south 13 bays (centre tower), two granite floors
    for i in range(13):
        u=-14.3+i*2.38
        if i==6: continue
        s.win(((-15.5,-3),(15.5,-3)),(u+15.5)/31,1.15,1.2,3.3); s.win(((-15.5,-3),(15.5,-3)),(u+15.5)/31,1.15,4.7,6.8)
        s.win(((-15.5,12.8),(15.5,12.8)),(u+15.5)/31,1.15,1.2,3.3); s.win(((-15.5,12.8),(15.5,12.8)),(u+15.5)/31,1.15,4.7,6.8)
    for v in (-0.5,2.2,4.9,7.6,10.3):
        s.win(((-15.5,-3),(-15.5,12.8)),(v+3)/15.8,1.15,1.2,3.3); s.win(((-15.5,-3),(-15.5,12.8)),(v+3)/15.8,1.15,4.7,6.8)
        s.win(((15.5,-3),(15.5,12.8)),(v+3)/15.8,1.15,1.2,3.3); s.win(((15.5,-3),(15.5,12.8)),(v+3)/15.8,1.15,4.7,6.8)
    # west gable clapboard windows (Photo 2): 3 + 2 peak; east 2
    for v in (1.5,4.9,8.3): s.win(((-15.5,-3),(-15.5,12.8)),(v+3)/15.8,1.0,8.0,10.0)
    for v in (3.6,6.2): s.win(((-15.5,-3),(-15.5,12.8)),(v+3)/15.8,0.8,11.2,12.4)
    for v in (2.5,7.3): s.win(((15.5,-3),(15.5,12.8)),(v+3)/15.8,1.0,8.0,10.0)
    # clerestory paired casements
    for i in range(9):
        u=-12+i*3.0
        s.win(((-14.5,2.7),(14.5,2.7)),(u+14.5)/29,1.3,12.75,13.7); s.win(((-14.5,7.1),(14.5,7.1)),(u+14.5)/29,1.3,12.75,13.7)
    # tower entrance + loading door + pulley brace
    s.win(((-1.6,-6.8),(1.6,-6.8)),0.5,1.3,0.1,2.7,"door"); s.win(((-1.6,-6.8),(1.6,-6.8)),0.5,1.5,4.2,6.6,"door")
    s.box(-0.12,0.12,-7.6,-6.7,8.55,8.8,mat="accent")
    for u in (-14.3,14.3): s.win(((-15.5,-3),(15.5,-3)),(u+15.5)/31,1.1,0.1,2.6,"door")
    # STAGE3
    s.band(-15.5,15.5,-3,12.8,3.85,4.15,mat="trim",off=0.09)
    s.band(-15.5,15.5,-3,12.8,7.05,7.45,mat="trim",off=0.1); s.band(-15.5,15.5,-3,12.8,10.3,10.62,mat="trim",off=0.1)
    s.chimney(-14.2,4.9,12.6,15.2,w=0.95,mat="accent"); s.chimney(14.2,4.9,12.6,15.2,w=0.95,mat="accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Granite eave 7.4m, clapboard 3rd floor to 10.6m, ridge/monitor 14.6m from 3.5 storeys + monitor in Photo 2; Overture 6.52m is ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
