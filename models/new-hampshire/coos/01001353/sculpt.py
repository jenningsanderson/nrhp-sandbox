#!/usr/bin/env python3
"""Wallace Farm (01001353), 27 Wallace Rd., Columbia.
Evidence: Connected farm assemblage beginning with main house to north, detached dairy barn south. Farmhouse two-story framed L-plan hipped roof, granite underpinning, clapboard/vinyl, five-bay facade west to US3 with center entry, ell with five bays, one-story north wing, wagon/carriage shed south of ell then horse barn. Photos 1-3 viewed (barns+house, house from road, five-bay front).
MATCH: assumptive identity_held: all 4 candidates polygon-overlap 1.00 inside NRHP polygon (score 30, point 216-269m from farmstead); chosen northmost 6a36f9f0 as main-house/connected terminus per text 'beginning with Main House to north', rejecting southmost d3179df1 (detached dairy barn) and mid small/ell fragments; footprint is ML merged connected range, house modelled at NE end with ell/carriage range SW, rest of farm flagged. GERS 6a36f9f0-2e7c-4211-94ff-f374042c55cd v4 score 30.0 dist 268.7m area 492.4m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 32deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="01001353"; NAME='Wallace Farm'; GERS="6a36f9f0-2e7c-4211-94ff-f374042c55cd"
ANG=32; EAVE=6.0; TOTAL=9.0
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.3, 0.3, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-71.5288208,44.8697952)
FOOTPRINTS=[{'gersId': '6a36f9f0-2e7c-4211-94ff-f374042c55cd', 'version': 4, 'outline': [[-71.528887, 44.8698146], [-71.529072, 44.8696808], [-71.5289804, 44.8696171], [-71.5287176, 44.8698072], [-71.5286417, 44.8697545], [-71.5285559, 44.8698166], [-71.5287207, 44.869931], [-71.5288467, 44.8698399], [-71.5288741, 44.8698589], [-71.5289116, 44.8698317], [-71.528887, 44.8698146]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000e411dc48d9e151c0aa4ab615566f4640ad4ece50dce151c0c4fa50b3516f4640668e9bd0dae151c06c45f69c4f6f464074345882d6e151c0a4e9a2d7556f46405133ff43d5e151c040868e1d546f4640e72620dcd3e151c04b427d26566f4640f7cd588fd6e151c0676325e6596f46403e46d49fd8e151c0c2a0f1e9566f4640e4ccc012d9e151c038d15389576f4640671e0ab0d9e151c0154328a5566f4640e411dc48d9e151c0aa4ab615566f4640",-71.5288208,44.8697952)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: identity/footprint unresolved (merged ML range), so
    # model at farmhouse scale inside the outline instead of filling it:
    # main house shrunk 14x15m -> 10x9.5m, ell / one-story north wing /
    # wagon shed / horse barn distinguished by height, roof and doors.
    # Detached dairy barn to the south is not in this footprint.
    s.walls(8,18,-6,3.5,0,6.0); s.roof_hip(8,18,-6,3.5,6.0,9.0,4)  # main house, NE end
    s.walls(8,16,3.5,7,0,3.2); s.roof_gable(8,16,3.5,7,3.2,5.0,axis='u')  # one-story north wing
    s.walls(-2,8,-5,3,0,5.2); s.roof_hip(-2,8,-5,3,5.2,7.8,4)  # ell, five bays
    s.walls(-12,-2,-6,2,0,3.8); s.roof_gable(-12,-2,-6,2,3.8,6.0,axis='u')  # wagon/carriage shed
    s.walls(-21,-12,-7,2,0,4.8); s.roof_gable(-21,-12,-7,2,4.8,7.6,axis='u')  # horse barn, taller
    F=((8,-6),(18,-6))  # five-bay facade, centre entry
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.9,1.2,3.2); s.win(F,t,0.9,3.9,5.7)
    s.win(F,0.5,1.1,0.3,2.7,'door'); s.win(F,0.5,0.9,3.9,5.7)
    for t in (0.25,0.55,0.85):  # house east side, regular sash
        s.win(((18,-6),(18,3.5)),t,0.9,1.2,3.2); s.win(((18,-6),(18,3.5)),t,0.9,3.9,5.7)
    for t in (0.15,0.35,0.55,0.75,0.92):  # ell five bays south
        s.win(((-2,-5),(8,-5)),t,0.85,1.2,3.1)
    for t in (0.25,0.55,0.85):
        s.win(((-2,3),(8,3)),t,0.85,1.2,3.1)  # ell north
        s.win(((8,7),(16,7)),t,0.85,1.0,2.7)  # north wing, one story
    for t in (0.3,0.7):  # carriage shed wide doors south
        s.win(((-12,-6),(-2,-6)),t,2.2,0.2,3.2,'door')
    s.win(((-21,-7),(-12,-7)),0.5,3.0,0.2,3.8,'door')  # horse barn main door
    s.win(((-21,-7),(-12,-7)),0.5,1.0,4.0,5.4)  # hay-loft opening above
    for t in (0.2,0.8): s.win(((-21,-7),(-12,-7)),t,0.8,1.4,3.0)
    s.band(8,18,-6,3.5,0,0.7,mat='accent',off=0.07)  # granite underpinning
    s.band(8,18,-6,3.5,5.6,6.0,mat='trim',off=0.08)
    s.band(-21,-12,-7,2,4.4,4.8,mat='accent',off=0.06)  # barn eave board
    s.chimney(11,-1,7.5,9.8,0.8); s.chimney(15,-1,7.5,9.8,0.8); s.chimney(3,0,6.5,8.6,0.6)
    s.box(11.8,14.2,-7.2,-6,2.9,3.2,mat='trim')  # entry porch roof
    s.column(12.1,-7.0,0.3,2.9,0.09); s.column(13.9,-7.0,0.3,2.9,0.09)
    s.steps(F,0.5,w=1.8,top=0.3,n=2)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 9.0m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / embedded nomination photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
