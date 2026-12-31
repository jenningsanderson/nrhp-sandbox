#!/usr/bin/env python3
"""Markham House (83004044), Snow Hill Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory form, Section 7 equivalent) + Photos PDF, cache-cheshire-6. 1898 Shepley, Rutan & Coolidge large 3-story red gambrel-roof summer cottage, gambrel forming first-floor porches, shingle exterior, Georgian details 12/12 windows, porch columns, chimneys, long 2nd-floor shed dormer linking gabled windows, low small-paned 3rd-floor shed dormers, 1-story service wing west, terrace west over Dublin Lake, small gabled outbuilding south. Photo 1 viewed: dark red shingle, gambrel massing, porch under gambrel, dormers, tall chimney.
MATCH: Chosen 5ae5a124 v4 score7.2 dist32.8m area449.9m2 complex outline 17.1x35.1m; 25-50m WITH convergence: only large building near point (next 77.5m 91.7m2 = described small southern outbuilding, rejected as main house; 287m candidate rejected), size/complexity matches large 3-story cottage+service wing. Assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-72.06780271799994, 42.903092042000026].
Frame: u at -9.0deg from east, dimensions explicit per footprint outline.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004044"; NAME="Markham House"; GERS="5ae5a124-896c-4455-a5cf-85914882ccd4"
ANG=-9.0; EAVE=7.6; TOTAL=11.9
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.4, 0.32, 0.28, 1]; ACCENT=[0.42, 0.26, 0.2, 1]; TEXTURE='shingle'
ANCHOR=(-72.06768828, 42.90257899)
FOOTPRINTS=[{'gersId': '5ae5a124-896c-4455-a5cf-85914882ccd4', 'version': 4, 'outline': [[-72.0675939, 42.9027758], [-72.0677731, 42.9027962], [-72.0678194, 42.9025774], [-72.0677292, 42.9025672], [-72.0677494, 42.9024721], [-72.0676772, 42.9024639], [-72.0676703, 42.9024965], [-72.0676257, 42.9024914], [-72.0676085, 42.9025731], [-72.0676361, 42.9025763], [-72.0675939, 42.9027758]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000002f7a5d75530452c0644f4c288e7345401b03fc64560452c0fef96cd38e73454033422e27570452c0ea8dffa787734540febedaac550452c09d386f5287734540b6549401560452c0b686ad3484734540d52bc0d2540452c00a29e4ef83734540465acfb5540452c092205c01857345409f77befa530452c0ecf593d684734540a01b9ab2530452c0ea5fed8387734540db615d26540452c08552c59e877345402f7a5d75530452c0644f4c288e734540",-72.06768828,42.90257899)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: rebuilt gambrel over first-floor porch (steep lower slope from
    # porch columns to break, shallow upper gable, profiled ends) and
    # service wing cut to subordinate 1 storey (was huge 2-storey block).
    # Main block recessed west wall u=-5.4; porch under gambrel to u=-8.6.
    s.seg((-5.4,1.0),(-5.4,21.5),0,7.6)          # west wall
    s.seg((3.2,21.5),(3.2,1.0),0,5.2)            # east wall to gambrel foot
    s.seg((-5.4,21.5),(3.2,21.5),0,5.2)          # north end lower
    s.seg((3.2,1.0),(-5.4,1.0),0,5.2)            # south end lower
    # gambrel: lower west slope over porch, upper gable, lower east slope
    s.roof_shed_u(-8.8,-5.4,0.8,21.7,3.3,7.6,over=0.15)
    s.roof_gable(-5.4,1.6,1.0,21.5,7.6,11.9,axis='v',over=0.25)
    s.roof_shed_u(1.6,3.5,0.8,21.7,7.6,5.0,over=0.15)
    # gambrel-profile end walls
    prof=[(-8.6,3.3),(-5.4,7.6),(-1.9,11.9),(1.6,7.6),(3.2,5.2)]
    for v in (1.0,21.5):
        for i in range(len(prof)-1):
            s.B.g.triangle("wall",P(s.T(prof[0][0],v),prof[0][1]),
                           P(s.T(prof[i][0],v),prof[i][1]),P(s.T(prof[i+1][0],v),prof[i+1][1]))
    # first-floor porch under gambrel: deck, columns at slope foot, rail
    s.box(-8.6,-5.4,1.5,21.0,0,0.35,mat='trim')
    for v in (2.5,6.0,9.5,13.0,16.5,20.0): s.column(-8.3,v,0.35,3.3,r=0.13)
    s.rail(((-8.45,1.8),(-8.45,20.7)),0.35,1.1,n=20)
    # subordinate 1-storey west/south service wing
    s.walls(-2.5,4.5,-9.0,1.0,0,3.1)
    s.roof_gable(-2.5,4.5,-9.0,1.0,3.1,5.0,axis='v',over=0.3)
    for v in (-7.0,-4.0,-1.5):
        s.win(((-2.5,-1.0),(-2.5,-9.0)),(-1.0-v)/8.0,0.95,0.9,2.6)
        s.win(((4.5,-9.0),(4.5,1.0)),(v+9.0)/10.0,0.95,0.9,2.6)
    s.win(((-2.5,-9.0),(4.5,-9.0)),0.5,0.95,0.9,2.6)
    s.chimney(1.0,-4.0,4.2,5.9,w=0.65,mat='accent')
    # regular 12/12 rhythm: west (porch + upper), east, north
    W=((-5.4,21.5),(-5.4,1.0))
    for v in (4.0,8.0,12.0,16.0,19.5):
        s.win(W,(21.5-v)/20.5,1.0,0.9,2.7)
        s.win(W,(21.5-v)/20.5,1.0,3.9,5.7)
        s.win(W,(21.5-v)/20.5,0.9,6.2,7.4)
    E=((3.2,1.0),(3.2,21.5))
    for v in (5.0,10.0,15.0,19.5):
        s.win(E,(v-1.0)/20.5,1.0,0.9,2.7); s.win(E,(v-1.0)/20.5,1.0,3.4,4.9)
    N=((-5.4,21.5),(3.2,21.5))
    s.win(N,0.3,1.0,0.9,2.7); s.win(N,0.65,1.0,3.6,5.4); s.win(N,0.45,0.8,8.4,9.9)
    s.win(W,(21.5-10.0)/20.5,1.3,0.15,2.8,'door')
    # long 2nd-floor shed dormer in west gambrel slope + low 3rd dormers
    s.walls(-7.0,-5.5,5.0,17.0,4.9,7.3,mat='wall')
    s.roof_shed_u(-7.1,-5.4,4.9,17.1,7.3,7.9,over=0.1)
    for v in (7.0,9.5,12.0,14.5): s.win(((-7.0,17.0),(-7.0,5.0)),(17.0-v)/12.0,0.9,5.2,6.9)
    for v in (7.5,14.5): s.dormer(-4.6,v,'W',8.1,w=1.5,h=1.15,depth=1.4)
    s.chimney(-1.9,11.0,9.5,12.9,w=0.95,mat='accent')
    s.chimney(-1.9,18.5,9.5,12.5,w=0.85,mat='accent')
    s.band(-5.4,3.2,1.0,21.5,3.25,3.55,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/gambrel break 7.6m/total 12.2m main (wing 5.6/8.6m) from 3-story form + photo; chimneys to 13.2m.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
