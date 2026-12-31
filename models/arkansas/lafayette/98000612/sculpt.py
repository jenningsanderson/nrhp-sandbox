#!/usr/bin/env python3
"""P.D. Burton House (98000612), 305 Chestnut St., Lewisville.
Evidence: NPS nomination Section 7 + exterior photos embedded in Text PDF
(east front, north, west/rear views; separate Photos PDF is a not-digitized
PNG placeholder). 1916-17 two-story Craftsman weatherboard house, brick
foundation, jerkinhead gable roof (ridge N-S, shingled gable ends N/S),
shed dormers east/west, elbow brackets, full east front porch on four massive
ashlared brick columns with balustrade and centered second-story balcony
(french door), central door with sidelights/16-light transom, screened porch
and gabled porte cochere to north, 1930s one-story rear (west) addition,
ashlared brick chimneys. Two outbuildings to rear are not modelled.
MATCH (identity_held): nearest GERS 51fd1ccb-84cd-4295-b56a-7a7f95e76e8f v4
score 8.3, dist 31.7m, area 252.2m2, height 6.04m. Below score/dist
thresholds; reassigned by convergence: only large two-story house footprint
west of Chestnut/south of 4th, 19.9x15.2m fits main house+porch+rear
addition, east front/north porte-cochere orientation, large <2-acre lot
explains NRHP point at NE lot corner. Church footprint to north rejected
(that is 96000639); small sheds rejected by size. Anchor = footprint ring
vertex-mean, never NRHP point. Frame u=east, v=north, u at -1.7deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (judge HELD 3/3.5/3/3/2): true jerkinhead roof (clipped gable
ends, coursed-shingle trapezoid gable walls in roof material), wide shed
dormers with paired casements replacing gabled dormers, sloped porch roof,
porch/porte-cochere extents pulled toward footprint, undocumented south
chimney removed (north + rear-dormer chimneys only), gable-corner brackets,
sidelights/transom and Craftsman sash bars on front. Identity still held."""
import math, sys
from pathlib import Path
REF="98000612"; NAME="Burton, P.D., House"; GERS="51fd1ccb-84cd-4295-b56a-7a7f95e76e8f"
ANG=-1.7; EAVE=6.2; TOTAL=9.8; W=19.9; D=15.2
WALL=[0.88,0.84,0.74,1]; ROOF=[0.30,0.28,0.26,1]; ACCENT=[0.34,0.23,0.19,1]; TEXTURE="clapboard"
ANCHOR=(-93.57910653, 33.35775148)
FOOTPRINTS=[{'gersId':GERS,'version':4,'outline':[[-93.579022, 33.3577397], [-93.5790649, 33.3577408], [-93.579062, 33.3578213], [-93.5792309, 33.3578255], [-93.5792356, 33.3576934], [-93.5790238, 33.3576882], [-93.579022, 33.3577397]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000876a4ab20e6557c08dfd1b6acaad4040bdf039660f6557c0f2385673caad4040ce16105a0f6557c0f6a79e16cdad40404a157b1e126557c06116da39cdad404074ab3132126557c05e7fb7e5c8ad4040c326d7b90e6557c0229518bac8ad4040876a4ab20e6557c08dfd1b6acaad4040",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def tri(s,mat,pts):
    s.B.g.triangle(mat,*[P(s.T(u,v),h) for u,v,h in pts])
def fan(s,mat,pts):
    for i in range(1,len(pts)-1): tri(s,mat,[pts[0],pts[i],pts[i+1]])
def shed_dormer(s,front_u,back_u,vc):
    # Wide low shed dormer: front wall, paired casements, single sloped roof,
    # triangular cheeks (stage5; replaces gabled dormer houses).
    v0,v1=vc-2.6,vc+2.6
    s.seg((front_u,v0),(front_u,v1),6.55,8.05,'wall')
    fan(s,'roof',[(front_u,v0,8.05),(front_u,v1,8.05),(back_u,v1,8.8),(back_u,v0,8.8)])
    for v in (v0,v1): tri(s,'wall',[(front_u,v,6.55),(front_u,v,8.05),(back_u,v,8.8)])
    seg=((front_u,v0),(front_u,v1))
    for t in (0.28,0.72): s.win(seg,t,1.5,6.8,7.9)           # paired casements
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing. Jerkinhead: ridge u=-1.55 shortened
    # (v -5.3..6.4), gable ends clipped to shingled trapezoids topped at 8.6m
    # with small triangular clip planes up to the ridge ends (stage5).
    s.walls(-7.2,4.1,-6.8,7.9,0,EAVE)                        # main two-story block
    fan(s,'roof',[(4.45,-6.8,EAVE),(4.45,7.9,EAVE),(1.2,7.9,8.6),(-1.55,6.4,TOTAL),(-1.55,-5.3,TOTAL),(1.2,-6.8,8.6)])    # east slope
    fan(s,'roof',[(-7.55,7.9,EAVE),(-7.55,-6.8,EAVE),(-4.3,-6.8,8.6),(-1.55,-5.3,TOTAL),(-1.55,6.4,TOTAL),(-4.3,7.9,8.6)])  # west slope
    tri(s,'roof',[(-4.3,7.9,8.6),(1.2,7.9,8.6),(-1.55,6.4,TOTAL)])   # north jerkinhead clip plane
    tri(s,'roof',[(1.2,-6.8,8.6),(-4.3,-6.8,8.6),(-1.55,-5.3,TOTAL)])  # south jerkinhead clip plane
    fan(s,'roof',[(-7.2,7.92,EAVE),(4.1,7.92,EAVE),(1.2,7.92,8.6),(-4.3,7.92,8.6)])   # north coursed-shingle gable end (dark)
    fan(s,'roof',[(4.1,-6.82,EAVE),(-7.2,-6.82,EAVE),(-4.3,-6.82,8.6),(1.2,-6.82,8.6)])  # south shingle gable end
    s.walls(-11.8,-7.2,-4.5,5.5,0,3.4)                       # 1930s rear west addition
    s.roof_gable(-11.8,-7.2,-4.5,5.5,3.4,5.0,axis='v',over=0.25)
    s.box(4.1,7.55,-6.6,7.6,0.0,0.55,mat='trim')             # full east porch deck, pulled in
    fan(s,'roof',[(3.9,-6.75,4.15),(7.7,-6.75,3.55),(7.7,7.75,3.55),(3.9,7.75,4.15)])  # sloped open-eaved porch roof
    s.box(7.55,7.72,-6.75,7.75,3.35,3.58,mat='trim')         # porch roof fascia
    s.walls(-0.5,4.1,7.9,9.6,0,3.3,sides="EW")               # screened porch / porte-cochere sides, pulled in
    s.roof_gable(-0.5,4.1,7.9,9.85,3.5,5.2,axis='v',over=0.2)  # porte-cochere gable

    # Stage 2: openings/features
    EF=((4.1,-6.8),(4.1,7.9))
    s.win(EF,0.5,1.25,0.55,3.15,'door')                                 # central door, sidelights/transom in trim
    for t in (0.2,0.8): s.win(EF,t,1.55,1.05,3.25)                      # front windows either side
    s.win(EF,0.5,1.05,3.95,6.05,'door')                                 # balcony french door
    for t in (0.38,0.62): s.win(EF,t,0.65,4.25,5.95)                    # narrow windows flanking french door
    for t in (0.18,0.82): s.win(EF,t,1.45,4.15,5.95)                    # second-story front windows
    NF=((4.1,7.9),(-7.2,7.9)); SF=((-7.2,-6.8),(4.1,-6.8))
    for t in (0.18,0.4,0.62,0.84): s.win(NF,t,1.05,4.15,5.9)            # north second story, 4 windows
    for t in (0.32,0.5,0.68): s.win(NF,t,0.85,7.0,8.25)                 # north shingle-gable ribbon casements, centred in trapezoid
    for t in (0.18,0.4,0.62,0.84): s.win(SF,t,1.05,4.15,5.9); s.win(SF,t,1.05,1.05,3.1)  # south, 4+4
    for t in (0.32,0.5,0.68): s.win(SF,t,0.85,7.0,8.25)                 # south shingle-gable ribbon
    s.win(NF,0.72,1.05,0.55,2.9,'door')                                 # north screened-porch door
    WF=((-7.2,7.9),(-7.2,-6.8))
    for t in (0.16,0.38,0.62,0.86): s.win(WF,t,1.05,4.15,5.9)           # rear second story
    for t in (0.14,0.88): s.win(WF,t,1.05,1.05,3.1)                     # rear first story corners
    RA=((-11.8,5.5),(-11.8,-4.5))
    for t in (0.28,0.72): s.win(RA,t,1.05,1.05,2.7)                     # rear addition windows
    s.win(((-11.8,-4.5),(-7.2,-4.5)),0.5,1.05,0.4,2.7,'door')           # addition south door
    shed_dormer(s,3.6,0.6,0.55)                                         # east wide shed dormer (stage5)
    shed_dormer(s,-6.7,-3.7,0.55)                                       # west wide shed dormer (stage5)
    for t in (0.44,0.56): s.win(EF,t,0.35,0.7,2.9)                      # door sidelights
    s.box(4.14,4.24,-0.35,1.45,2.95,3.12,mat='trim')                    # 16-light transom bar over door
    for v in (-3.86,4.96): s.box(4.14,4.24,v-0.75,v+0.75,2.55,2.67,mat='trim')  # Craftsman geometric upper-sash bars, front windows

    # Stage 3: materials/refinement
    for v,h in ((-6.25,3.85),(-2.15,6.05),(2.15,6.05),(6.25,3.85)):
        s.box(6.7,7.45,v-0.42,v+0.42,0.55,h,mat='accent')               # massive ashlared brick porch columns
    s.rail(((7.42,-6.25),(7.42,-2.15)),0.65,1.55,n=11)                 # porch balustrade, south bay
    s.rail(((7.42,2.15),(7.42,6.25)),0.65,1.55,n=11)                   # porch balustrade, north bay
    s.rail(((7.42,-2.15),(7.42,2.15)),3.95,4.9,n=11)                   # second-story balcony balustrade
    s.box(6.55,7.55,-2.3,2.3,3.8,3.98,mat='trim')                       # balcony deck between tall columns
    s.steps(((7.55,-2.0),(7.55,2.0)),0.5,w=2.4,top=0.55,n=3)            # front porch steps
    for u,v in ((0.2,9.35),(3.7,9.35)):
        s.box(u-0.35,u+0.35,v-0.35,v+0.35,0.0,3.5,mat='accent')         # porte-cochere brick columns
    s.band(-7.2,4.1,-6.8,7.9,0.0,0.6,mat='accent',off=0.08)             # brick foundation
    s.band(-7.2,4.1,-6.8,7.9,5.9,6.2,mat='trim',off=0.09)               # eave band
    s.brackets(((4.1,-6.8),(4.1,7.9)),6.05,n=10)                       # east elbow brackets
    s.brackets(((-7.2,7.9),(-7.2,-6.8)),6.05,n=10)                      # west elbow brackets
    s.brackets(((4.1,7.9),(-7.2,7.9)),6.05,n=8)                        # north gable-corner elbow brackets
    s.brackets(((-7.2,-6.8),(4.1,-6.8)),6.05,n=8)                      # south gable-corner elbow brackets
    s.chimney(-1.55,6.3,8.2,10.4,0.85,mat='accent')                     # north interior ashlared brick chimney (documented)
    s.chimney(-6.6,2.8,7.4,9.6,0.75,mat='accent')                       # rear dormer chimney (documented; undocumented south chimney removed stage5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 6.2m, jerkinhead ridge 9.8m, chimneys to 10.4m, from Section 7 storeys + photo proportion; Overture height 6.04m approx. eave, not total. Identity held, see docstring.",
 photo_credit="NRHP nomination Text PDF embedded photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
