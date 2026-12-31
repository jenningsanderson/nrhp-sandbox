#!/usr/bin/env python3
"""Morrill, John J., Store (80000266), Belknap Mountain Rd., Gilford, NH.
Evidence: Text + Photos viewed: 1857-8 John J. Morrill Store / Mt Belknap Grange, 2.5-story clapboard gable roof low stone foundation at road intersection, west gable facade Belknap Mountain Rd: two doors + two 2/2 store windows under porch roof, three 2nd-story windows, attic window; south side Potter Hill Rd 2 first + 3 above; east rear 2 each floor + attic; Greek Revival pilasters/entablature/frieze/raking cornice, 6/6 sash, brick chimney ridge near east wall; north wing 2.5st at main stepping to 1.5st (1928 form). Photo confirms sign/porch/wing stepping.
MATCH: Assumptive reassign: REJECTED top 562b21fe 2460.5m2 Gilford Community Church 28.1m; chose fbee62cf 237.5m2 dist32.2m (25-50m with convergence: main+stepped-wing L outline at Belknap Mtn/Potter Hill intersection opposite church). identity_held.
Frame: u at -52 deg from east, explicit dimensions rooted in Overture footprint
fbee62cf-84af-4262-ad09-6a75bd0493a1 v1 area 237.5 m2 score 7.8 dist 32.2 m.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="80000266"; NAME="Morrill, John J., Store"; GERS="fbee62cf-84af-4262-ad09-6a75bd0493a1"
ANG=-52; EAVE=6.2; TOTAL=9.2
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.55, 0.28, 0.2, 1]; TEXTURE="clapboard"  # brick chimney/doors; glass uses roof mat
ANCHOR=(-71.405836400,43.547501133)
FOOTPRINTS=[{'gersId': 'fbee62cf-84af-4262-ad09-6a75bd0493a1', 'version': 1, 'outline': [[-71.4059021, 43.5476071], [-71.4059908, 43.5475476], [-71.4057241, 43.5473386], [-71.4056591, 43.5473823], [-71.405883, 43.5475577], [-71.4058593, 43.5475735], [-71.4059021, 43.5476071]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002d38cd4cfad951c059c74cfd17c64540851ed6c0fbd951c06c802d0a16c64540bd2c3762f7d951c0526bf5300fc64540c9f49551f6d951c063748a9f10c6454027c0b0fcf9d951c02416e75e16c64540c2114999f9d951c0005471e316c645402d38cd4cfad951c059c74cfd17c64540",-71.405836400,43.547501133)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage5: blocks inscribed in tapered footprint (modelled area no longer
    # exceeds outline); wing steps down in plan and height toward east.
    s.walls(-12.3,-2.0,-6.0,1.2,0,6.2)
    s.roof_gable(-12.3,-2.0,-6.0,1.2,6.2,9.2,axis='u',over=0.28)
    s.walls(-2.0,8.0,-4.6,1.6,0,5.4)
    s.roof_gable(-2.0,8.0,-4.6,1.6,5.4,7.8,axis='u',over=0.25)
    s.walls(8.0,19.3,-3.8,2.9,0,3.6)
    s.roof_gable(8.0,19.3,-3.8,2.9,3.6,5.8,axis='u',over=0.22)
    # west gable facade: two doors + two store windows, three above, attic
    west=((-12.3,-6.0),(-12.3,1.2))
    s.win(west,0.16,1.05,0.2,2.55,'door'); s.win(west,0.84,1.05,0.2,2.55,'door')
    s.win(west,0.38,1.5,0.7,2.9,mat='roof'); s.win(west,0.62,1.5,0.7,2.9,mat='roof')
    for t in (0.25,0.5,0.75): s.win(west,t,0.95,3.7,5.6,mat='roof')
    s.win(west,0.5,0.85,6.9,8.3,mat='roof')
    # south side: 2 first + 3 above (documented); wing sparse, not invented-regular
    for u in (-9.0,-4.5): s.win(((-12.3,-6.0),(-2.0,-6.0)),(u+12.3)/10.3,0.95,0.95,2.7,mat='roof')
    for u in (-10.0,-6.5,-3.0): s.win(((-12.3,-6.0),(-2.0,-6.0)),(u+12.3)/10.3,0.95,3.7,5.6,mat='roof')
    for u in (1.5,5.5): s.win(((-2.0,-4.6),(8.0,-4.6)),(u+2.0)/10.0,0.9,0.95,2.6,mat='roof')
    s.win(((-2.0,-4.6),(8.0,-4.6)),0.35,0.9,3.6,5.0,mat='roof')
    s.win(((8.0,-3.8),(19.3,-3.8)),0.45,0.9,0.95,2.5,mat='roof')
    s.win(((19.3,2.9),(8.0,2.9)),0.6,0.9,0.95,2.5,mat='roof')  # north wing, offset single
    s.win(((8.0,1.6),(-2.0,1.6)),0.4,0.9,0.95,2.6,mat='roof')
    # east rear: 2 each floor + attic (documented for main; wing end shown)
    for t in (0.3,0.7):
        s.win(((19.3,-3.8),(19.3,2.9)),t,0.9,0.95,2.5,mat='roof')
    s.win(((19.3,-3.8),(19.3,2.9)),0.5,0.8,4.0,5.2,mat='roof')
    # porch + sign board (no lettering), Greek Revival pilasters/raking cornice
    s.box(-13.7,-12.3,-6.2,1.4,3.15,3.45,mat='roof')
    for v in (-5.7,-2.4,0.9): s.column(-13.45,v,0.2,3.15,0.1)
    s.box(-13.72,-13.62,-5.4,0.6,3.45,4.15,mat='trim')  # sign panel
    for v in (-6.0,1.2): s.box(-12.48,-12.3,v-0.2,v+0.2,0.45,5.75,mat='trim')  # pilasters
    for i in range(6):  # stepped raking cornice up both west gable slopes
        v=-6.0+3.6*i/5; h=6.2+3.0*i/5
        s.box(-12.5,-12.28,v-0.36,v+0.36,h-0.12,h+0.12,mat='trim')
        v2=1.2-3.6*i/5
        s.box(-12.5,-12.28,v2-0.36,v2+0.36,h-0.12,h+0.12,mat='trim')
    s.chimney(-3.2,-2.4,8.0,10.0,w=0.8,mat='accent')  # brick, ridge near east wall of main
    s.band(-12.3,-2.0,-6.0,1.2,5.75,6.2,mat='trim',off=0.09)  # entablature/frieze
    s.band(-12.3,-2.0,-6.0,1.2,0,0.45,mat='trim',off=0.05)  # low stone foundation
    s.band(-2.0,8.0,-4.6,1.6,0,0.4,mat='trim',off=0.04)
    s.band(8.0,19.3,-3.8,2.9,0,0.4,mat='trim',off=0.04)
    # stage6: sign panel framed + hanging blade sign (lettering still not
    # modelled), porch deck/steps, 6/6 sash cross-mullions on west facade,
    # corner boards articulating each wing step joint
    s.box(-13.78,-13.56,-5.65,0.85,4.12,4.32,mat='accent')  # sign top rail
    s.box(-13.78,-13.56,-5.65,0.85,3.28,3.48,mat='accent')  # sign bottom rail
    for v in (-5.55,0.75): s.box(-13.78,-13.56,v-0.1,v+0.1,3.28,4.32,mat='accent')
    s.box(-14.6,-13.7,-3.1,-2.9,3.9,4.05,mat='trim')  # hanging-sign bracket arm
    s.box(-14.65,-13.85,-3.08,-2.92,2.9,3.85,mat='trim')  # hanging blade sign
    s.box(-13.9,-12.3,-6.3,1.5,0,0.22,mat='trim')  # porch deck
    s.steps(((-13.9,-6.3),(-13.9,1.5)),0.5,w=2.4,top=0.22,n=2)
    for t in (0.25,0.5,0.75):  # sash cross mullions, upper west windows
        s.win(west,t,0.95,4.6,4.72,mat='trim'); s.win(west,t,0.09,3.7,5.6,mat='trim')
    for t in (0.38,0.62):  # store-window transom bars
        s.win(west,t,1.5,2.25,2.37,mat='trim')
    for (u,v0,v1,h) in [(-2.0,-4.6,1.6,5.4),(8.0,-3.8,2.9,3.6)]:  # wing step corner boards
        for v in (v0,v1): s.box(u-0.14,u+0.14,v-0.14,v+0.14,0.4,h,mat='trim')
    s.band(-2.0,8.0,-4.6,1.6,5.05,5.4,mat='trim',off=0.07)  # wing eave frieze
    s.band(8.0,19.3,-3.8,2.9,3.28,3.6,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.2m from nomination form/photo proportion (Overture height 5.654163837432861 not used as sole source).",photo_credit="NRHP nomination Photos PDF / web evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
