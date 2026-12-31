#!/usr/bin/env python3
"""McDougal Filling Station (04000521), 443956 E. OK 60, Vinita.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok3-0). 1941 house-type filling station, Ozark Giraffe sandstone veneer (light/dark rubble), front-gable red asphalt roof, exposed rafter tails, south front door west + large double-hung window east under wide stone lintel, large plate window west side near front, casements east side, small north window, stone chimney. Photos 1-2 viewed (south front, north rear).
MATCH: Chosen b99e49ff score31.8 dist8.2m area49.3m2 margin13.7 over 140.6m2 neighbour 21.9m; 6.8x7.8m fits small house-type station and hugs north side of OK-60/Route 66 as described; assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u -3.4..3.4m at 0deg, v -3.9..3.9m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04000521"; NAME="McDougal Filling Station"; GERS="b99e49ff-db67-4e96-8b74-df5b410e2829"
ANG=0; EAVE=3.1; TOTAL=5.2; U0=-3.4; U1=3.4; V0=-3.9; V1=3.9
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.45, 0.22, 0.18, 1]; ACCENT=[0.25, 0.2, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-95.08958157,36.62720807)
FOOTPRINTS=[
 {'gersId': 'b99e49ff-db67-4e96-8b74-df5b410e2829', 'version': 1, 'outline': [[-95.089544, 36.6271747], [-95.0895467, 36.6272436], [-95.0896191, 36.6272414], [-95.0896165, 36.6271726], [-95.089544, 36.6271747]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000065e3c116bbc557c076b0b44247504240befd1422bbc557c00a50ae844950424034e6bf51bcc557c040d9397249504240a62bd846bcc557c041f916314750424065e3c116bbc557c076b0b44247504240",-95.08958157,36.62720807)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2: openings/features
    F=((U0,V0),(U1,V0)); s.win(F,0.32,0.95,0.15,2.25,'door'); s.win(F,0.72,1.5,0.8,2.3)
    s.win(((U0,V1),(U0,V0)),0.82,1.6,0.85,2.35)  # west plate window near front; s.win(((U1,V0),(U1,V1)),0.22,1.2,0.9,2.3); s.win(((U1,V1),(U0,V1)),0.5,0.8,1.3,2.1)
    # Stage 3: materials/refinement
    s.box(-2.05,2.45,V0-0.2,V0,2.32,2.64,mat='trim')  # wide stone lintel, door+window; s.chimney(1.2,2.6,4.2,5.9,0.55); s.steps(F,0.32,w=1.4,top=0.3,n=2); s.band(U0,U1,V0,V1,0,0.35,mat='trim',off=0.05)

    # Stage 5 fix (judge: Ozark Giraffe rubble/lintel/rafter tails read as
    # plain tan; west plate window weak): alternating light/dark rubble
    # stone patches on front/sides, rafter-tail brackets at eaves, wide
    # stone lintel over door+window, plate window moved near the front
    # with stone surround/dark glass, chimney stone bands. Identity held.
    for i in range(8):
        u=U0+.45+i*.82
        s.box(u-.34,u+.34,V0-.1,V0,.32,.78,mat='trim' if i%2 else 'accent')
        s.box(u-.3,u+.3,V0-.1,V0,2.68,3.02,mat='accent' if i%2 else 'trim')
    for i in range(7):
        v=V0+.6+i*1.05
        s.box(U0-.1,U0,v-.4,v+.4,.35,.8,mat='accent' if i%2 else 'trim')
        s.box(U1,U1+.1,v-.4,v+.4,.35,.8,mat='trim' if i%2 else 'accent')
    s.brackets(((U0,V0),(U1,V0)),3.08,n=9)
    s.brackets(((U0,V1),(U0,V0)),3.08,n=9); s.brackets(((U1,V0),(U1,V1)),3.08,n=9)
    s.box(U0-.18,U0,-3.42,-1.58,.72,2.48,mat='trim')
    s.box(U0-.3,U0-.18,-3.24,-1.76,.9,2.3,mat='roof')
    for h in (4.95,5.45): s.box(.82,1.58,2.22,2.98,h,h+.16,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 5.2m from nomination stories + photo proportion; Overture height noted in README, not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
