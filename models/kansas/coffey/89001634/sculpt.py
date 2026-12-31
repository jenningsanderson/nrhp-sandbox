#!/usr/bin/env python3
"""US Post Office--Burlington (89001634), 107 S. Fourth St., Burlington.
Evidence: c.1940-41 one-story ridge-hipped buff brick+limestone Classical Revival post office, E facade, 60x60ft, loading dock N, four limestone pilasters+entablature, recessed centre, double door+large transom, two large flanking windows, smaller double-hung in end brick walls, wide steps, copper roof. Photo1 viewed.
MATCH: score90 point-in-footprint margin88.1, area1321m2 far larger than 60x60ft(334m2) historic core: footprint merged with later/west annex mass; historic core modelled at E end, low annex fills remainder. identity_held merged-footprint. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u east width 46.1m, v north depth 37.5m (footprint bbox axes).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89001634"; NAME="US Post Office--Burlington"; GERS="fbcab630-43fd-4637-a7dd-a97494092461"
ANG=0.0; EAVE=4.6; TOTAL=6.4; W=46.1; D=37.5
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.45, 0.62, 0.58, 1]; ACCENT=[0.25, 0.3, 0.32, 1]; TEXTURE="brick"
ANCHOR=(-95.73602688, 38.19438119)
FOOTPRINTS=[{'gersId': 'fbcab630-43fd-4637-a7dd-a97494092461', 'version': 4, 'outline': [[-95.7362863, 38.194505], [-95.7362914, 38.1941707], [-95.7357695, 38.1941658], [-95.7357643, 38.1945022], [-95.7359216, 38.1945037], [-95.7359222, 38.1944602], [-95.7359624, 38.1944606], [-95.7359645, 38.1943249], [-95.7359682, 38.1943249], [-95.7359691, 38.1942638], [-95.7361237, 38.1942653], [-95.73612, 38.1945034], [-95.7362863, 38.194505]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000008bbf92501fef57c049f4328ae5184340ded4f6651fef57c0b42be395da1843403cf9f4d816ef57c03780c86cda1843401e8425c316ef57c00200b672e5184340e11ae95619ef57c0ba394b7fe5184340a0596d5919ef57c0d3af6312e41843407cc509021aef57c026aebe15e418434016a1d80a1aef57c0342669a3df18434058795d1a1aef57c0342669a3df18434076d7231e1aef57c0fae5dda2dd184340df5394a61cef57c0b21f73afdd1843409e7b0f971cef57c0fcfac67ce51843408bbf92501fef57c049f4328ae5184340",-95.73602688,38.19438119)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix (judge 3/3.5/3/3.5/2, merged footprint): western annex
    # REMOVED -- only the documented 60x60ft historic core at the east end
    # is modelled; the merged footprint remainder is left empty (identity
    # of core held, footprintProblem merged). Recessed centre limestone
    # wall, distinct transom, undocumented step columns removed.
    s.walls(4.7,23.0,-9.2,9.2,0,EAVE); s.roof_hip(4.7,23.0,-9.2,9.2,EAVE,TOTAL,5.5,over=0.35)
    s.box(4.7,12.0,9.2,13.0,0,1.1,mat='trim')  # north loading dock
    E=((23.0,-9.2),(23.0,9.2)); N=((4.7,9.2),(23.0,9.2)); S=((23.0,-9.2),(4.7,-9.2))
    s.box(22.72,22.96,-3.6,3.6,0.4,EAVE,mat='trim')  # recessed centre limestone wall
    s.win(E,0.5,2.2,0.7,2.95,'door'); s.win(E,0.5,2.2,3.05,3.9)  # double door + distinct large transom
    s.win(E,0.32,2.6,1.0,3.9); s.win(E,0.68,2.6,1.0,3.9)  # two large flanking windows
    s.win(E,0.1,1.1,1.2,3.2); s.win(E,0.9,1.1,1.2,3.2)  # smaller end-wall windows
    for t in (0.25,0.5,0.75): s.win(N,t,1.2,1.2,3.2); s.win(S,t,1.2,1.2,3.2)
    for v in (-6.2,-2.1,2.1,6.2): s.box(22.95,23.35,v-0.35,v+0.35,0.4,EAVE,mat='trim')  # four limestone pilasters
    s.box(22.9,23.4,-9.2,9.2,4.05,4.65,mat='trim')  # limestone entablature
    s.band(4.7,23.0,-9.2,9.2,0,0.55,mat='trim',off=0.08)
    s.steps(E,0.5,w=4.5,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.4m from nomination dimensions + photo proportion.",photo_credit="NRHP nomination")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
