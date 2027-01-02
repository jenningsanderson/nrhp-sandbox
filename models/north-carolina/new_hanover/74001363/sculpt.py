#!/usr/bin/env python3
"""Federal Building and Courthouse (74001363), N. Water between Market and Princess St., Wilmington.
Evidence: NPS PDFs not-digitized placeholders. Nomination-derived extract (LivingPlaces): 1916-19 three-story Classical Revival light-sandstone building, 332x113 ft, central mass with balanced projecting wings with engaged pedimented porticos, rusticated first floor, stringcourse, columns/pilasters upper floors, frieze+cornice+solid balustrade, 15 openings across central mass and 5 on projecting ends, 8/8 windows, French doors with cast-iron balustrades on second floor; south facade 8 openings, north 7. Courtyard behind not modelled in detail.
MATCH: Chosen candidate 0: score 104.3 point-in-footprint, dist 0.0 m, area 2084.4 m2, name 'Alnton Lennon Federal Courthouse'; margin 95.2. Footprint length 99.9 m matches documented 332 ft (101.2 m); depth extent includes projecting wings.
Frame: u width 99.9m at 94.8deg, v depth 41.5m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74001363"; NAME='Federal Building and Courthouse'; GERS="1654c68c-c68b-4e02-8b98-74251c2dd868"
ANG=94.8; EAVE=16.0; TOTAL=17.4; W=99.9; D=41.5
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.45, 0.45, 0.47, 1]; ACCENT=[0.35, 0.38, 0.42, 1]; TEXTURE="stone"
ANCHOR=(-77.94967165454545,34.2357838)
FOOTPRINTS=[{'gersId': '1654c68c-c68b-4e02-8b98-74251c2dd868', 'version': 2, 'outline': [[-77.9496122, 34.2363075], [-77.9499662, 34.2362795], [-77.9499314, 34.2360933], [-77.9497222, 34.2361132], [-77.9496524, 34.2355921], [-77.9498294, 34.2355766], [-77.9497946, 34.2353881], [-77.9494271, 34.2354191], [-77.9494423, 34.2355321], [-77.9494636, 34.2356638], [-77.9495468, 34.2356565], [-77.9496122, 34.2363075]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000c0000007db83f72c67c53c05726fc523f1e41408c53083fcc7c53c08d9b1a683e1e4140621c12adcb7c53c00127254e381e414040529f3fc87c53c0b31314f5381e41405924dc1ac77c53c01559c6e1271e4140e0714001ca7c53c0f859c05f271e4140b73a4a6fc97c53c00daf7f32211e4140e91be269c37c53c048ad8b36221e414019fca2a9c37c53c0405475ea251e414084aff902c47c53c0f0ec3c3b2a1e41405f01f15fc57c53c07f4b00fe291e41407db83f72c67c53c05726fc523f1e4140",-77.94967165454545,34.2357838)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing tiles the footprint polygon (u -42.6..57.2, v -19.1..22.4):
    # recessed central mass, projecting north/south wings, rear south block.
    # Bands follow each mass, never across the recessed central front.
    CENT=(-21.3,36.7,-10.3,0.8); NW=(36.1,57.0,-10.3,21.7)
    SW=(-42.4,-21.4,-18.9,15.7); REARS=(-21.4,-14.9,-18.9,-10.3)
    for u0,u1,v0,v1 in (CENT,NW,SW,REARS):
        s.walls(u0,u1,v0,v1,0,EAVE)
        s.box(u0,u1,v0,v1,EAVE,16.7,mat='roof')
        s.band(u0,u1,v0,v1,0,4.9,mat='trim',off=0.05)  # rusticated first floor
        for h in (1.7,3.1):
            s.band(u0,u1,v0,v1,h,h+0.15,mat='trim',off=0.09)  # rustication grooves
        s.band(u0,u1,v0,v1,4.9,5.35,mat='trim',off=0.14)  # stringcourse
        s.band(u0,u1,v0,v1,15.35,16.0,mat='trim',off=0.18)  # frieze/cornice
        s.band(u0,u1,v0,v1,16.0,16.55,mat='trim',off=0.10)  # solid balustrade/parapet
    # inner wing faces (band() offsets the wrong way there): box bands
    for h0,h1 in ((4.9,5.35),(15.35,16.0),(16.0,16.55)):
        s.box(35.92,36.10,0.8,21.7,h0,h1,mat='trim')
        s.box(-21.40,-21.22,0.8,15.7,h0,h1,mat='trim')
    def floors(seg,n,entrance=False,french=False):
        for i in range(n):
            t=(i+0.5)/n
            if entrance and i==n//2:
                s.win(seg,t,2.2,0.15,4.4,'door')  # central entrance
            else:
                s.win(seg,t,1.5,1.2,4.2)
            if french:
                s.win(seg,t,1.3,5.6,10.4,'door')  # French doors, 2nd floor
            else:
                s.win(seg,t,1.5,6.2,10.6)
            s.win(seg,t,1.5,11.8,14.6)
    F=((36.7,0.8),(-21.3,0.8))  # recessed central front, 15 openings
    floors(F,15,entrance=True,french=True)
    s.steps(F,0.5,w=3.4,top=0.5,n=3)
    s.rail(((36.0,1.25),(-20.6,1.25)),5.6,6.5,n=41)  # cast-iron balustrade
    for i in range(16):  # engaged pilasters between central bays
        s.column(36.7-58.0*i/15,1.0,5.35,15.35,0.22)
    for seg,vf in ((((57.0,21.7),(36.1,21.7)),21.7),(((-21.4,15.7),(-42.4,15.7)),15.7)):
        floors(seg,5,french=True)  # projecting wing fronts, 5 openings
        u0,u1=min(seg[0][0],seg[1][0]),max(seg[0][0],seg[1][0])
        s.rail(((u1-0.5,vf+0.45),(u0+0.5,vf+0.45)),5.6,6.5,n=15)
        for i in range(4):  # engaged portico columns + entablature + pediment
            s.column(u0+2.6+i*5.2,vf+0.35,5.2,14.9,0.42)
        s.box(u0+0.4,u1-0.4,vf-0.1,vf+0.75,14.9,15.35,mat='trim')
        s.B.g.triangle('trim',P(T(u0+0.4,vf+0.78),15.35),P(T(u1-0.4,vf+0.78),15.35),P(T((u0+u1)/2,vf+0.78),17.4))
        s.B.g.triangle('wall',P(T(u0+1.2,vf+0.82),15.6),P(T(u1-1.2,vf+0.82),15.6),P(T((u0+u1)/2,vf+0.82),17.05))
    floors(((-42.4,15.7),(-42.4,-18.9)),8)  # south facade, 8 openings
    floors(((57.0,-10.3),(57.0,21.7)),7)  # north facade, 7 openings
    floors(((-14.9,-10.3),(57.0,-10.3)),12)  # rear
    floors(((-42.4,-18.9),(-14.9,-18.9)),6)  # rear south block
    for v in (5,10,15):  # inner wing faces, box windows (see band note)
        for h0,h1 in ((1.2,4.2),(6.2,10.6),(11.8,14.6)):
            s.box(35.92,36.10,v-0.85,v+0.85,h0-0.06,h1+0.06,mat='trim')
            s.box(35.84,35.94,v-0.75,v+0.75,h0,h1,mat='accent')
            s.box(-21.40,-21.22,v-0.85,v+0.85,h0-0.06,h1+0.06,mat='trim')
            s.box(-21.28,-21.18,v-0.75,v+0.75,h0,h1,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 16.0m/total 17.4m from documented storeys/form and footprint proportion; inference flagged in README.",photo_credit="NPS nomination not digitized; substitute source cited in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
