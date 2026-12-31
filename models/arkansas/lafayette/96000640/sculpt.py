#!/usr/bin/env python3
"""First Presbyterian Church (96000640), SW corner Market and Church Sts., Stamps.
Evidence: NPS nomination Section 7 + exterior/interior photos embedded in
Text PDF (north/east/NE views; separate Photos PDF is a not-digitized PNG
placeholder). 1905 Gothic Revival single-story wood-frame/weatherboard church
on brick foundation: main east-west gable sanctuary, intersecting gable
forming north front elevation, rear shed-roof section south, tall tower at
northeast corner with north double-leaf entrance, stained-glass transom,
four louvered belfry openings and tall hipped/wood-shingle spire. East,
north and west gable ends have central monumental multi-pane stained glass;
tall narrow lancet windows elsewhere; south rear square-headed windows.
MATCH: GERS 65170874-2e69-4ab0-b98d-68d0f7c0263f v4 score 90.0 point-in-
footprint, dist 0.0m, area 311.3m2, margin 68.1 over next candidate.
Footprint 16.7x21.7m L-plan. Anchor = footprint ring vertex-mean, never
NRHP point. Frame u=east, v=north, u at -1.0deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (judge HELD 3.5/3/3.5/3/3): custom cross-gable roofs with no
interior gable triangles poking through, rear shed lowered/inset and
subordinate, tower slimmed/shortened, monumental windows given tripartite
mullions, belfry louvers enlarged on four faces, diamond vents modelled
as diamonds, foundation in dark brick accent (accent recoloured from teal
to dark brick/stained-glass brown), extents pulled in (sign removed)."""
import math, sys
from pathlib import Path
REF="96000640"; NAME="First Presbyterian Church"; GERS="65170874-2e69-4ab0-b98d-68d0f7c0263f"
ANG=-1.0; EAVE=5.2; TOTAL=13.6; W=16.7; D=21.7
WALL=[0.92,0.90,0.84,1]; ROOF=[0.30,0.30,0.32,1]; ACCENT=[0.30,0.21,0.17,1]; TEXTURE="clapboard"  # accent: dark brick foundation / dark stained glass
ANCHOR=(-93.49468811, 33.36169707)
FOOTPRINTS=[{'gersId':GERS,'version':4,'outline':[[-93.4946931, 33.3617907], [-93.494694, 33.3617504], [-93.4947315, 33.3617509], [-93.4947337, 33.3616524], [-93.4947511, 33.3616527], [-93.4947523, 33.3615967], [-93.4945767, 33.361594], [-93.4945725, 33.3617888], [-93.4946931, 33.3617907]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000a4833f0da95f57c09c3f5c284fae4040c1e10511a95f57c04fa84cd64dae404044334faea95f57c037667eda4dae4040a96e89b7a95f57c08c4237a04aae40403e8a8400aa5f57c04b81bba24aae4040bb078d05aa5f57c0b76bf8cc48ae404045f70725a75f57c0043752b648ae404010406a13a75f57c090076c184fae4040a4833f0da95f57c09c3f5c284fae4040",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def tri(s,mat,pts):  # pts=[(u,v,h)]x3, hand-specified roof/gable plane
    s.B.g.triangle(mat,*[P(s.T(u,v),h) for u,v,h in pts])
def quad(s,mat,pts):
    tri(s,mat,pts[:3]); tri(s,mat,[pts[0],pts[2],pts[3]])
def diamond(s,seg,hc,w=0.9):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    s.B.poly(a,b,0.5,w+0.24,[(-.5,hc),(0,hc+0.62),(.5,hc),(0,hc-0.62)],'trim',0.07)
    s.B.poly(a,b,0.5,w,[(-.5,hc),(0,hc+0.5),(.5,hc),(0,hc-0.5)],'accent',0.09)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (stage5 custom roofs: exterior gable
    # triangles only, so nothing pokes through the intersecting roofs)
    s.walls(-4.2,10.6,-5.2,5.9,0,EAVE)                       # main sanctuary body
    quad(s,'roof',[(-4.45,-5.45,EAVE),(10.85,-5.45,EAVE),(10.85,0.35,8.6),(-4.45,0.35,8.6)])   # main south slope, E-W ridge
    quad(s,'roof',[(10.85,6.15,EAVE),(-4.45,6.15,EAVE),(-4.45,0.35,8.6),(10.85,0.35,8.6)])     # main north slope
    tri(s,'wall',[(-4.2,-5.2,EAVE),(-4.2,5.9,EAVE),(-4.2,0.35,8.6)])                          # west gable end
    tri(s,'wall',[(10.6,5.9,EAVE),(10.6,-5.2,EAVE),(10.6,0.35,8.6)])                          # east gable end
    s.walls(-0.4,7.0,0.0,10.3,0,EAVE)                        # intersecting front arm
    quad(s,'roof',[(7.25,0.35,EAVE),(7.25,10.55,EAVE),(3.3,10.55,8.4),(3.3,0.35,8.4)])        # front-arm east slope, ridge meets main ridge
    quad(s,'roof',[(-0.65,10.55,EAVE),(-0.65,0.35,EAVE),(3.3,0.35,8.4),(3.3,10.55,8.4)])      # front-arm west slope
    tri(s,'wall',[(7.0,10.3,EAVE),(-0.4,10.3,EAVE),(3.3,10.3,8.4)])                           # north gable end only (no south triangle)
    s.walls(7.4,10.6,6.9,10.3,0,9.2)                         # NE tower, slimmed, to belfry top
    s.pyramid(9.0,8.6,1.8,1.9,9.2,TOTAL,mat='roof')          # tall hipped spire, shortened
    s.walls(-5.6,10.3,-11.2,-5.0,0,3.0)                      # rear shed section, lowered/inset subordinate
    quad(s,'roof',[(-5.8,-11.4,3.0),(10.5,-11.4,3.0),(10.5,-4.9,4.2),(-5.8,-4.9,4.2)])        # rear shed roof, no end triangles
    tri(s,'wall',[(-5.6,-11.2,3.0),(-5.6,-5.0,4.2),(-5.6,-5.0,3.0)])                          # shed west cheek
    tri(s,'wall',[(10.3,-5.0,3.0),(10.3,-5.0,4.2),(10.3,-11.2,3.0)])                          # shed east cheek

    # Stage 2: openings/features
    NF=((-0.4,10.3),(7.0,10.3))
    s.win(NF,0.5,3.2,1.0,4.65,'arch')                                   # monumental north stained glass
    for u in (2.75,3.85): s.box(u-0.06,u+0.06,10.34,10.46,1.0,4.35,mat='trim')  # tripartite mullions (stage5)
    s.box(1.75,4.85,10.34,10.46,3.55,3.67,mat='trim')                   # monumental transom bar
    diamond(s,NF,6.85)                                                  # diamond gable vent
    TN=((7.4,10.3),(10.6,10.3)); TE=((10.6,6.9),(10.6,10.3))
    s.win(TN,0.5,1.65,0.3,3.25,'arch')                                  # tower double-leaf entrance
    s.box(8.25,9.75,10.34,10.46,2.55,2.67,mat='trim')                   # entrance transom bar, distinguished (stage5)
    s.win(TN,0.5,1.15,4.0,6.2,'gothic')                                 # tower lancet
    for seg in (TN,TE,((7.4,10.3),(7.4,6.9)),((10.6,6.9),(7.4,6.9))):
        s.win(seg,0.5,1.5,7.55,9.0,'gothic')                            # belfry louvers, enlarged, four faces
    EG=((10.6,-5.2),(10.6,5.9)); WG=((-4.2,5.9),(-4.2,-5.2))
    s.win(EG,0.5,3.1,1.0,4.65,'arch')                                   # monumental east stained glass
    for v in (-0.18,0.88): s.box(10.64,10.76,v-0.06,v+0.06,1.0,4.35,mat='trim')  # east tripartite mullions
    s.win(WG,0.5,3.0,1.0,4.65,'arch')                                   # monumental west stained glass
    for v in (-0.15,0.85): s.box(-4.36,-4.24,v-0.06,v+0.06,1.0,4.35,mat='trim')  # west tripartite mullions
    diamond(s,EG,6.95); diamond(s,WG,6.95)
    EA=((7.0,0.0),(7.0,6.4))
    for t in (0.3,0.7): s.win(EA,t,0.85,1.35,4.35,'gothic')             # east lancets, front arm
    NW=((-4.2,5.9),(-0.4,5.9))
    s.win(NW,0.5,0.85,1.35,4.35,'gothic')                               # north lancet west of front arm
    SW=((10.6,-5.2),(-4.2,-5.2))
    for t in (0.18,0.42,0.66,0.88): s.win(SW,t,0.8,3.2,4.95,'gothic')   # south lancets above lowered shed
    SR=((10.3,-11.2),(-5.6,-11.2))
    for t in (0.16,0.38,0.62,0.85): s.win(SR,t,1.05,0.95,2.45)          # rear square-headed windows
    s.win(((10.3,-11.2),(10.3,-5.0)),0.35,1.05,0.25,2.35,'door')        # rear east door (photo)
    s.win(((-5.6,-5.0),(-5.6,-11.2)),0.5,1.05,0.25,2.35,'door')         # rear west door (inferred)

    # Stage 3: materials/refinement
    s.band(-4.2,10.6,-5.2,5.9,0.0,0.6,mat='accent',off=0.08)            # brick foundation (dark brick accent, stage5)
    s.band(-0.4,7.0,0.0,10.3,0.0,0.6,mat='accent',off=0.08)
    s.band(7.4,10.6,6.9,10.3,0.0,0.6,mat='accent',off=0.08)
    s.band(-5.6,10.3,-11.2,-5.0,0.0,0.45,mat='accent',off=0.08)         # rear shed brick foundation
    s.band(-4.2,10.6,-5.2,5.9,4.9,5.2,mat='trim',off=0.09)              # eave trim
    s.band(7.4,10.6,6.9,10.3,7.3,7.55,mat='trim',off=0.1)               # belfry sill band
    s.band(7.4,10.6,6.9,10.3,8.95,9.25,mat='trim',off=0.12)             # belfry cornice under spire
    s.column(9.0,8.6,13.35,14.0,0.07,mat='trim')                        # spire finial
    s.steps(((7.4,10.3),(10.6,10.3)),0.5,w=2.2,top=0.45,n=3)            # tower entrance steps
    s.brackets(((-0.4,10.3),(7.0,10.3)),5.05,n=7)                       # front gable eave brackets approx.
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 5.2m, sanctuary ridge 8.6m, tower belfry 9.2m, spire 13.6m (stage5 slimmed/shortened tower), from Section 7 + photo proportion; Overture height 6.33m is below ridge/spire, not used as total.",
 photo_credit="NRHP nomination Text PDF embedded photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
