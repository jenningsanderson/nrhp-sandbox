#!/usr/bin/env python3
"""San Carlos Hotel (84000754), 106 1st St., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. Four-story reinforced-concrete hotel, irregular plan 90x100ft, flat roof concealed by undulating geometric band and central parapet with decorative geometric forms, flat-headed windows in horizontally banded recessed bays, three pilasters rising from above ground-floor entry to parapet, tapered light shafts with geometric floral motifs terminated by finials, central spandrels with geometric forms, awning over brick street front. Photo: five levels incl. ground, central pilaster bay, finials.
MATCH: identity_held: no candidate within 390m of NRHP point; reassigned to 5ea93443 named Hotel San Carlos Apartments (1272m2, h11.9) by exact name convergence, NRHP point ~465m from footprint; footprint merged/larger than 90x100ft, modelled main block within it. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 45.5m at 184.5deg, v depth 34.1m, front facade at +v (front S). Modelled main mass u -15.3..16.6, v -14.7..15.3; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Modelled width cut to documented 90 ft front (27.43 m) within merged footprint; side elevations given regular window bands. Name-convergence identity / merged footprint remains held.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000754"; NAME="San Carlos Hotel"; GERS="5ea93443-21bd-4519-a667-3b84369b506d"
ANG=184.53; EAVE=13.4; TOTAL=14.6; W=45.54; D=34.12
WALL=[0.84, 0.79, 0.7, 1]; ROOF=[0.55, 0.5, 0.45, 1]; ACCENT=[0.36, 0.31, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-114.61770986,32.72560984)
U0,U1,V0,V1=-13.08,14.36,-14.69,15.34  # modelled main mass (stage-5, documented dims)
FOOTPRINTS=[
 {'gersId': '5ea93443-21bd-4519-a667-3b84369b506d', 'version': 2, 'outline': [[-114.6178309, 32.7257389], [-114.6180049, 32.725718], [-114.6179788, 32.7254387], [-114.6176768, 32.7254543], [-114.6176798, 32.7255132], [-114.6176393, 32.7255159], [-114.6176392, 32.7255347], [-114.6176391, 32.7255539], [-114.6175921, 32.7255563], [-114.6175024, 32.7255608], [-114.6175281, 32.7257739], [-114.6177007, 32.7257537], [-114.6176984, 32.7257196], [-114.6178275, 32.7257059], [-114.6178309, 32.7257389]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000547d9d8a8aa75cc0af772403e55c404023916c648da75cc02c0fd253e45c4040c4e7f3f68ca75cc05ae0e12cdb5c4040dedf450488a75cc00d9fbeafdb5c40409719db1088a75cc07d68d59ddd5c40405b8efc6687a75cc02f9d7bb4dd5c4040912e916687a75cc07c4e3052de5c4040c7ce256687a75cc01dfe3ff3de5c404026f103a186a75cc011f46107df5c4040e64cc92885a75cc03aa1212ddf5c40401b77949485a75cc02b65be28e65c4040d84d846888a75cc0ba394b7fe55c4040a8b2de5e88a75cc079083e61e45c404072c45a7c8aa75cc0d38151eee35c4040547d9d8a8aa75cc0af772403e55c4040",-114.61770986,32.72560984)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,13.4)  # documented 90 ft front x ~100 ft deep
    s.box(U0,U1,V0,V1,13.28,13.4,mat='roof')
    s.band(U0,U1,V0,V1,13.4,14.6,mat='wall',off=0.04)
    for t in (0.12,0.28,0.72,0.88):
        for h0,h1 in ((3.9,5.9),(6.6,8.6),(9.3,11.3),(11.9,13.0)):
            s.win(((U0,V1),(U1,V1)),t,1.25,h0,h1,'rect')
    for t in (0.43,0.57):
        for h0,h1 in ((3.9,5.9),(6.6,8.6),(9.3,11.3)):
            s.win(((U0,V1),(U1,V1)),t,1.1,h0,h1,'rect')
    s.win(((U0,V1),(U1,V1)),0.5,2.0,0.15,3.3,'door')
    for t in (0.16,0.84): s.win(((U0,V1),(U1,V1)),t,1.8,0.6,3.1,'rect')
    for t in (0.2,0.42,0.64,0.86):  # side elevations, regular bands
        for h0,h1 in ((3.9,5.9),(6.6,8.6),(9.3,11.3)):
            s.win(((U0,V0),(U0,V1)),t,1.1,h0,h1,'rect')
            s.win(((U1,V1),(U1,V0)),t,1.1,h0,h1,'rect')
    for t in (0.38,0.5,0.62):
        u=U0+(U1-U0)*t
        s.box(u-0.32,u+0.32,V1,V1+0.3,3.4,14.3,mat='trim')
        s.cone(u,V1+0.15,0.22,14.3,15.5,mat='trim')
    s.box((U0+U1)/2-3.2,(U0+U1)/2+3.2,V1-0.2,V1+0.3,13.9,14.9,mat='trim')
    s.band(U0,U1,V0,V1,13.05,13.4,mat='trim',off=0.1)
    s.box(U0+0.5,U1-0.5,V1,V1+1.6,3.25,3.5,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.4m/total 14.6m from nomination form, story count and photo proportion; Overture height 11.918181419372559 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
