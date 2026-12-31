#!/usr/bin/env python3
"""U.S. Post Office and Courthouse (300 E. Stewart Ave., Las Vegas).
Evidence: U.S. Post Office and Courthouse / Federal Building (1933, now Mob Museum, 300 E Stewart Ave). NPS Text Section 7 + Photo 1 (south facade) viewed: great three-story block 119'10 x 76'0, neoclassical, raised foundation, brick walls, terra-cotta first floor/trim, central colonnade of eight massive flat-sided fluted Ionic columns flanked by massive end bays, side colonnades six columns, colonnades in 2nd/3rd floors, six-bay arcade first floor front, entablature + Georgian balustraded parapet, wide granite stair. Lettering not modelled.
MATCH: ACCEPT top: score 90.0, point-in-footprint, named The Mob Museum, 697.1 m2, margin 50.9. Footprint is L/notched (underground speakeasy candidate adjacent); modelled documented 36.5x23.2 m block inside it.
Frame u at -28 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001108"; NAME='U.S. Post Office and Courthouse'; GERS="4e290206-f322-4cc9-9d3c-b62de4db0fe8"
ANG=-28; EAVE=13.0; TOTAL=14.6
WALL=[0.72, 0.55, 0.42, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-115.14123767777778, 36.17282566666667)
FOOTPRINTS=[
 {'gersId': '4e290206-f322-4cc9-9d3c-b62de4db0fe8', 'version': 3, 'outline': [[-115.1413851, 36.1729728], [-115.141515, 36.1727802], [-115.1411541, 36.1726217], [-115.141025, 36.1728195], [-115.1411147, 36.1728575], [-115.1411229, 36.172861], [-115.1411882, 36.1727612], [-115.1413493, 36.1728292], [-115.1412848, 36.1729279], [-115.1413851, 36.1729728]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000112917740cc95cc07c8c03f9231642402e39ee940ec95cc0bb325ea91d16424090cc34ab08c95cc03b0ac67718164240c7bab88d06c95cc0384e0af31e164240085ff30508c95cc025afce3120164240de0d582808c95cc07ee02a4f2016424031653b3a09c95cc04402fc091d1642400034efdd0bc95cc09de568441f16424000db66cf0ac95cc071885d8022164240112917740cc95cc07c8c03f923164240",-115.14123767777778,36.17282566666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind,mat)
    s.box(-18.4,18.4,-11.8,11.8,0,1.6,mat='trim')  # raised foundation
    s.walls(-18.2,18.2,-11.6,11.6,1.6,13.0)
    s.box(-18.6,18.6,-12.0,12.0,13.0,13.7,mat='trim')  # entablature
    s.walls(-18.2,18.2,-11.6,11.6,13.7,14.6,sides='NESW')  # parapet
    s.box(-17.5,17.5,-10.8,10.8,13.65,13.85,mat='roof')
    W((-18.2,-11.6),(18.2,-11.6),[0.1,0.24,0.38,0.5,0.62,0.76,0.9],1.7,1.8,4.6,'arch')  # six-bay arcade + entry
    W((-18.2,-11.6),(18.2,-11.6),[0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92],1.5,6.2,9.0)
    W((-18.2,-11.6),(18.2,-11.6),[0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92],1.5,9.7,12.4)
    W((18.2,-11.6),(18.2,11.6),[0.16,0.34,0.5,0.66,0.84],1.5,6.2,9.0)
    W((18.2,-11.6),(18.2,11.6),[0.16,0.34,0.5,0.66,0.84],1.5,9.7,12.4)
    W((-18.2,11.6),(-18.2,-11.6),[0.16,0.34,0.5,0.66,0.84],1.5,6.2,9.0)
    W((-18.2,11.6),(18.2,11.6),[0.2,0.4,0.6,0.8],1.6,6.2,9.6)  # rear Georgian windows
    for i in range(8):
        u=-14.0+i*4.0; s.column(u,-12.05,5.2,12.9,0.42)  # eight front Ionic columns (approx)
    for i in range(6):
        v=-8.5+i*3.4; s.column(18.65,v,5.2,12.9,0.38); s.column(-18.65,v,5.2,12.9,0.38)
    s.band(-18.2,18.2,-11.6,11.6,4.9,5.35,mat='trim',off=0.09)  # terra-cotta/brick break
    s.steps(((-18.2,-11.6),(18.2,-11.6)),0.5,w=7.0,top=1.6,n=6)  # wide granite stair

    # Stage-5 fix: flat entablature + balustraded parapet (no hip/pyramid roof),
    # eight-column front and six-column side colonnades with capitals/bases,
    # six-bay arcade piers, wide granite stair with cheek walls.
    s.band(-18.2,18.2,-11.6,11.6,12.55,13.0,mat='trim',off=0.12)  # entablature
    s.rail(((-18.0,-11.45),(18.0,-11.45)),13.7,14.6,n=36)  # balustraded parapet, front
    s.rail(((18.05,-11.4),(18.05,11.4)),13.7,14.6,n=22)
    s.rail(((-18.05,11.4),(-18.05,-11.4)),13.7,14.6,n=22)
    for i in range(8):
        u=-14.0+i*4.0
        s.box(u-0.55,u+0.55,-12.55,-11.55,12.35,12.95,mat='trim')  # Ionic capital
        s.box(u-0.55,u+0.55,-12.55,-11.55,5.2,5.75,mat='trim')  # column base
    s.box(-15.2,15.2,-12.6,-11.5,12.9,13.45,mat='trim')  # colonnade architrave
    for i in range(6):
        v=-8.5+i*3.4
        s.box(18.15,19.15,v-0.5,v+0.5,12.35,12.95,mat='trim')
        s.box(-19.15,-18.15,v-0.5,v+0.5,12.35,12.95,mat='trim')
    for u in (-16.4,-11.8,-7.2,-2.6,2.6,7.2,11.8,16.4):
        s.box(u-0.5,u+0.5,-11.85,-11.45,1.6,5.2,mat='accent')  # arcade piers, terra-cotta floor
    W((-18.2,-11.6),(18.2,-11.6),[0.5],2.2,1.6,4.7,'door')
    s.box(-4.4,-3.9,-14.6,-11.6,0,1.6,mat='trim'); s.box(3.9,4.4,-14.6,-11.6,0,1.6,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/entablature 13.0 m, parapet 14.6 m (three tall stories + raised basement); Overture height 21.98 m rejected as merged/ML outlier.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
