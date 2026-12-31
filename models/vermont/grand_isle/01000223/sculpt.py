#!/usr/bin/env python3
"""Methodist Episcopal Church of Isle La Motte (01000223), Isle La Motte, Grand Isle County, VT.
Evidence: 1843 Greek Revival, solid Chazy limestone (light gray, square-cut regular coursing), 2-story 2x3-bay gable-front main block 44x32x25 ft facing south.
Evidence: 14 windows: east/west upper 3 stained-glass each + south upper 2, lower 6/6 sash 3 each side; white frames, heavy stone lintels.
Evidence: Low-pitch slate gable roof, wide return box cornice/frieze, interior stone chimney at north end.
Evidence: 1877 two-stage white clapboard belfry at south end, entablatures, four pedimented gables with louvers; recessed double-leaf centre entry.
Evidence: North kitchen ell (1-story white clapboard, steep asphalt gable, brick chimney, 3 contiguous 6/6 each side) + 2-story white shed beyond; photos show ell/shed lower and narrower than main block.
Match: Chosen 76f24323 score109.9 point-in-footprint, name-sim 0.80 'United Methodist Church of Isle La Motte'; outline 21.2x11.4m = main block + north ell/shed. Rejected 6bf76df4 (16.7m, parsonage/neighbour) and distant candidates.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 65 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="01000223"; NAME="Methodist Episcopal Church of Isle La Motte"; GERS="76f24323-6424-4534-900e-a33285a144cf"
ANG=65; EAVE=6.6; TOTAL=11.6
WALL=[0.62, 0.6, 0.55]; ROOF=[0.3, 0.32, 0.36]; ACCENT=[0.16, 0.2, 0.28]; TEXTURE="ashlar"
ANCHOR=(-73.33756249999999, 44.87692505)
FOOTPRINTS=[
 {'gersId': '76f24323-6424-4534-900e-a33285a144cf', 'version': 1, 'outline': [[-73.3374415, 44.8769911], [-73.3375724, 44.8770331], [-73.3376835, 44.876859], [-73.3375526, 44.876817], [-73.3374415, 44.8769911]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000bb43ba4985552c008b18e3e41704640108244c99a5552c03701e19e427046408639419b9c5552c0051a6cea3c704640816b38769a5552c0d6c9198a3b7046400bb43ba4985552c008b18e3e41704640",-73.33756249999999,44.87692505)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing
    s.walls(-10.6,2.8,-4.9,4.9,0,6.6)
    s.roof_gable(-10.6,2.8,-4.9,4.9,6.6,8.2,axis="u")
    s.walls(2.8,7.2,-3.5,3.5,0,3.2,mat="trim"); s.roof_gable(2.8,7.2,-3.5,3.5,3.2,5.4,axis="u")
    s.walls(7.2,10.6,-4.4,4.4,0,4.6,mat="trim"); s.roof_gable(7.2,10.6,-4.4,4.4,4.6,6.5,axis="u")
    s.box(-10.2,-8.4,-0.9,0.9,7.4,9.3,mat="trim"); s.box(-10.0,-8.6,-0.7,0.7,9.3,10.7,mat="trim")
    s.pyramid(-9.3,0,1.05,1.05,10.7,11.6)
    # stage-2 identity/openings
    for v in (-4.9,4.9):
        seg=((-10.6,v),(2.8,v))
        for u in (-8.2,-4.6,-1.0):
            s.win(seg,(u+10.6)/13.4,1.15,3.7,6.1); s.win(seg,(u+10.6)/13.4,0.95,0.9,2.7)
    seg=((-10.6,-4.9),(-10.6,4.9))
    for v in (-2.4,2.4): s.win(seg,(v+4.9)/9.8,1.15,3.7,6.1)
    s.win(seg,0.5,1.7,0.1,2.9,"door")
    for v in (-3.5,3.5):
        seg=((2.8,v),(7.2,v))
        for u in (3.9,5.0,6.1): s.win(seg,(u-2.8)/4.4,0.8,1.0,2.6)
    s.win(((7.2,4.4),(10.6,4.4)),0.5,0.9,3.0,4.3)
    s.box(8.0,9.8,4.35,4.55,0.1,2.6,mat="accent")
    # stage-3 materials/refinement
    s.band(-10.6,2.8,-4.9,4.9,6.15,6.6,mat="trim",off=0.1)
    s.band(-10.6,2.8,-4.9,4.9,0,0.55,mat="accent",off=0.06)
    s.chimney(2.2,0,7.6,9.0,w=0.8)
    s.chimney(3.4,0,4.8,6.2,w=0.55,mat="accent")
    for v in (-0.95,0.95): s.box(-9.75,-8.85,v-0.06,v+0.06,9.55,10.45,mat="accent")
    s.box(-10.35,-8.25,-1.05,1.05,9.18,9.38,mat="trim")
    s.steps(((-10.6,-4.9),(-10.6,4.9)),0.5,w=2.4,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/ridge 8.2m/belfry 11.6m: nomination main block 44x32x25ft, low-pitch slate roof, two-stage belfry in photos; Overture height 9.5m between ridge and belfry.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
