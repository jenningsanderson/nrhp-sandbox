#!/usr/bin/env python3
"""Simpson, Charles A., House (86002831), 4354 Kahala Ave., Honolulu. Evidence: Text not digitized. One B/W photo viewed: Building #10, Tudor/French Norman Cottages, looking NE at front elevation. Steep shingled cross-gables, half-timbered front gable at right with narrow window, long main roof behind hedge, separate small half-timbered garage gable at left by driveway, low wing at right foreground.
Match: Nearest 14.8m (score 25.2) + convergence: photo looking NE at front => front faces SW, house on north side of Kahala Ave; chosen candidate is the north-row house (centroid lat 21.26352, NPS point 21.26324 between rows), rejecting south-row 259d3aa4 (19.9m) and west e0741421 (18.6m). Assumptive, flagged.
Local frame u at 107 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures. Held pending independent judge."""
import math, sys
from pathlib import Path

REF = "86002831"; NAME = "Simpson, Charles A., House"
GERS = "28ebaf84-1019-48dd-b99a-846c18c1c6bd"
FOOTPRINTS=[
 {'gersId': '28ebaf84-1019-48dd-b99a-846c18c1c6bd', 'version': 2, 'outline': [[-157.7894608, 21.2636471], [-157.7895388, 21.2636253], [-157.7894512, 21.2633534], [-157.7893619, 21.2633784], [-157.7893929, 21.2634747], [-157.789335, 21.2634909], [-157.7893263, 21.2634638], [-157.7892245, 21.2634923], [-157.789275, 21.263649], [-157.7893537, 21.263627], [-157.7893333, 21.2635639], [-157.789369, 21.2635539], [-157.7893744, 21.2635705], [-157.789431, 21.2635547], [-157.7894608, 21.2636471]]},
]
ANG = 107; EAVE = 3.6; TOTAL = 8.6
WALL = [0.92, 0.89, 0.8, 1]; ROOF = [0.4, 0.34, 0.28, 1]
ACCENT = [0.22, 0.16, 0.11, 1]; TEXTURE = "stucco"
ANCHOR = (-157.78937924, 21.263539466666668)
WKB = "0103000000010000000f0000002baf4b4343b963c06c2f58607e4335408a9ddfe643b963c0f0e599f27c43354037b9292f43b963c0584ae0206b433540ab26e37342b963c00a794ec46c4335403a26e6b442b963c0cbd2f31373433540d252793b42b963c02a4bbe2374433540ed8b3a2942b963c00dae145d724335407616bd5341b963c0713f3b3b744335409d11a5bd41b963c0849f38807e43354040cfb06242b963c0b4571f0f7d4335409aa4e83742b963c0fee77aec784335403defc68242b963c0b73bb5447843354097091a8e42b963c0bcb0355b794335405beecc0443b963c004352152784335402baf4b4343b963c06c2f58607e433540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: main block shortened to the photographed house (not filling
    # the merged footprint); steep front cross-gable at +u; SEPARATE small
    # garage at photo left, detached by a driveway gap; low wing +v.
    s.walls(-7,8,-5,5,0,3.6)
    s.roof_gable(-7,8,-5,5,3.6,7.8,axis="u",over=0.45)  # main ridge below cross-gable (photo)
    s.walls(3,10,-6,1,0,3.4)
    s.roof_gable(3,10,-6,1,3.4,8.6,axis="v",over=0.45)
    s.walls(-16.5,-12,-4.5,1.5,0,2.6)  # detached garage (photo left)
    s.roof_gable(-16.5,-12,-4.5,1.5,2.6,5.3,axis="v",over=0.4)
    s.walls(1,9,5,8.5,0,2.6)  # low foreground wing
    s.roof_hip(1,9,5,8.5,2.6,4.4,inset=2.0,over=0.35)
    front=((-7,-5),(8,-5)); back=((8,5),(-7,5))
    gable=((3,-6),(10,-6))
    s.win(gable,0.5,0.9,3.8,6.0)  # narrow half-timber gable window
    # Ground floor hedge-obscured in photo: regular windows, no invented
    # door/steps under the front gable.
    s.win(gable,0.28,1.1,1.1,2.8); s.win(gable,0.72,1.1,1.1,2.8)
    for t in (0.18,0.42,0.66,0.88):
        s.win(front,t,1.3,1.1,2.8); s.win(back,t,1.3,1.1,2.8)
    # Garage gable (photo): three small square windows over a dark opening.
    gar=(( -12,-4.5),(-16.5,-4.5))
    for t in (0.28,0.5,0.72): s.win(gar,t,0.55,3.05,3.65)
    s.win(gar,0.5,2.6,0.1,2.35,"door")
    for u in (3.7,4.7,5.7,7.3,8.3,9.3):  # densified half-timber, window bay clear
        s.box(u-0.11,u+0.11,-6.18,-5.95,3.2,8.15-abs(u-6.5)*1.05,"accent")
    s.box(3,10,-6.18,-5.95,3.25,3.55,"accent")
    for u in (-15.75,-14.75,-13.75,-12.75):  # garage half-timber, between windows
        s.box(u-0.1,u+0.1,-4.68,-4.45,2.55,5.0-abs(u+14.25)*0.95,"accent")
    s.box(-16.5,-12,-4.68,-4.45,2.5,2.78,"accent")
    s.band(-7,8,-5,5,0,0.65,mat="accent",off=0.07)
    s.band(-7,8,-5,5,3.35,3.6,mat="trim",off=0.08)
    # Timber rails completing front + garage gable grids; far-left gable
    # end expressed with its own window and verticals (photo left).
    s.box(3,10,-6.18,-5.95,5.15,5.38,"accent")
    s.box(-16.5,-12,-4.68,-4.45,4.05,4.25,"accent")
    s.win(((-7,5),(-7,-5)),0.5,0.95,4.3,6.1)
    for v in (-3.2,-1.6,1.6,3.2):
        s.box(-7.2,-7.0,v-0.1,v+0.1,3.55,7.45-abs(v)*0.72,"accent")
    s.box(-7.2,-7.0,-5,5,3.5,3.75,"accent")
    # Driveway slab in the gap, so the garage reads detached (photo).
    s.box(-12.0,-7.0,-4.6,0.6,-0.05,0.06,"trim")
    for u in (-15.4,-14.25,-13.1):  # garage door panel divisions
        s.box(u-0.05,u+0.05,-4.62,-4.42,0.15,2.3,"trim")
    # No chimney: none evidenced in the photo.

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.6 m / total 8.6 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "stage-6 fix, re-judge pending; see README"}))
