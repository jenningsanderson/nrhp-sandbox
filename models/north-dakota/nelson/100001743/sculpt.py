#!/usr/bin/env python3
"""Episcopal Church of the Good Shepard-Lakota (100001743), 216 D Ave. W., Lakota.
Evidence read/viewed 2026-12-30: 1885 granite fieldstone Victorian Gothic; interior 22x36ft; 8ft stone walls to eaves; steep 16:12 cedar-shingle gable, red shingle gable ends, green trim/doors; south stone-buttressed belltower 38ft + 7ft Celtic cross, open belfry, flared steep hipped roof, quatrefoil windows; south Gothic entry under projecting gable; SE vestry porch lower sloped roof; six small lancet stained-glass windows (three north, recessed south); west 8ft rose/Tudor window; east triptych pointed-arch stained glass in red gable; white crosses at gable peaks; approached from south. Photos PDF not digitized; Text PDF digitized and contains photos, read/viewed 2026-12-30. Mapillary panorama search 300m: none.
Match: held reassignment: nomination coordinates + 14.8x8.6m footprint; NRHP point-in-library rejected with evidence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging). Stage-5 fix round 2026-12-30 addressing the independent judge's largest discrepancy (see README stage-5 note); regression-checked, regular openings kept."""
import math, sys
from pathlib import Path
REF='100001743'; NAME='Episcopal Church of the Good Shepard-Lakota'; GERS='e23ee03f-6810-416f-a0fb-dd710e7d7e29'
ANG=-8; EAVE=2.44; TOTAL=13.7
WALL=[0.55, 0.52, 0.48, 1]; ROOF=[0.44, 0.2, 0.13, 1]; ACCENT=[0.16, 0.35, 0.28, 1]; TEXTURE='stone'
ANCHOR=(-98.346282825,48.0438694)
FOOTPRINTS=[
 {"gersId": 'e23ee03f-6810-416f-a0fb-dd710e7d7e29', "version": 1, "outline": [[-98.346176, 48.0438981], [-98.3463725, 48.0439176], [-98.3463896, 48.0438407], [-98.3461932, 48.0438212], [-98.346176, 48.0438981]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000003faa61bf279658c0a3edf3739e054840f6ee8ff72a9658c002dc87179f0548402beb483f2b9658c0eb5d72929c0548403f068607289658c08c6fdeee9b0548403faa61bf279658c0a3edf3739e054840',-98.346282825,48.0438694)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1))
SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def make():
    return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,8.1,axis="u",over=0.25,gable="roof")
    s.walls(CU-2.6,CU+0.6,V0,V0+3.2,0,7.8)  # south stone belltower shaft
    for du,dv in ((-2.6,0),(0.6,0),(-2.6,3.2),(0.6,3.2)):  # open belfry corner posts
        s.box(CU+du-0.22,CU+du+0.22,V0+dv-0.22,V0+dv+0.22,7.8,9.35,mat="accent")
    s.box(CU-2.75,CU+0.75,V0-0.15,V0+3.35,9.15,9.45,mat="accent")  # bracketed belfry plate
    s.pyramid(CU-1.0,V0+1.6,2.35,2.35,9.35,10.25)  # flared skirt, steep hipped roof
    s.pyramid(CU-1.0,V0+1.6,1.8,1.8,10.15,11.58)  # steep upper hip to 38ft tower top
    s.walls(U1-3.4,U1,V0,V0+2.6,0,2.6)  # SE vestry porch
    s.roof_shed_v(U1-3.4,U1,V0,V0+2.6,2.2,3.1)

def identity(s):
    for t in (0.18,0.5,0.82): s.win(SEG_N,t,0.75,0.7,2.35,"gothic")
    for t in (0.08,0.92): s.win(SEG_S,t,0.75,0.7,2.35,"gothic")
    s.win(SEG_W,0.5,2.44,2.9,5.34,"disc")  # west 8ft rose window
    for t in (0.30,0.5,0.70): s.win(SEG_E,t,0.8,2.55,6.35,"gothic")  # east triptych in red gable
    for seg in (((CU-2.6,V0),(CU+0.6,V0)),((CU+0.6,V0),(CU+0.6,V0+3.2)),((CU-2.6,V0+3.2),(CU-2.6,V0))):
        s.win(seg,0.5,0.85,5.9,7.15,"disc")  # quatrefoil tower windows, three sides
    s.win(((CU-2.6,V0),(CU+0.6,V0)),0.5,1.2,0.1,2.5,"gothic")  # south entry
    for seg in (((CU-2.6,V0),(CU+0.6,V0)),((CU+0.6,V0),(CU+0.6,V0+3.2)),((CU-2.6,V0+3.2),(CU-2.6,V0)),((CU+0.6,V0+3.2),(CU-2.6,V0+3.2))):
        s.win(seg,0.5,1.9,7.9,9.2,"gothic")  # open belfry arches, all faces

def finish(s):
    for du in (-2.7,0.7):
        s.box(CU+du-0.3,CU+du+0.3,V0-0.25,V0+0.45,0,3.4,mat="wall")  # tower buttresses
    s.cyl(CU-1.0,V0+1.6,0.34,8.15,8.95,mat="accent",seg=10)  # bronze bell, open belfry
    s.cone(CU-1.0,V0+1.6,0.42,7.95,8.35,mat="accent",seg=10)
    s.box(CU-1.09,CU-0.91,V0+1.51,V0+1.69,11.5,13.7,mat="accent")  # 7ft Celtic cross
    s.box(CU-1.55,CU-0.45,V0+1.51,V0+1.69,12.95,13.14,mat="accent")
    for du,dv in ((-0.38,0),(0.38,0),(0,-0.38),(0,0.38)):
        s.box(CU-1.0+du-0.09,CU-1.0+du+0.09,V0+1.6+dv-0.09,V0+1.6+dv+0.09,12.72,13.38,mat="accent")
    s.roof_gable(CU-2.3,CU+0.3,V0-0.85,V0+0.25,2.75,3.85,axis="v",over=0.15,gable="accent")  # entry gable
    for u in (U0+0.12,U1-0.12):  # green hammerhead trusses in red gables
        s.box(u-0.1,u+0.1,CV-1.15,CV+1.15,6.55,6.78,mat="accent")
        s.box(u-0.1,u+0.1,CV-0.1,CV+0.1,6.55,7.85,mat="accent")
    s.box(U0-0.08,U0+0.08,CV-0.08,CV+0.08,8.0,8.75,mat="trim")  # gable crosses
    s.box(U1-0.08,U1+0.08,CV-0.08,CV+0.08,8.0,8.75,mat="trim")
    s.band(U0,U1,V0,V1,2.28,2.52,mat="accent",off=0.07)  # green eave trim
    s.steps(SEG_S,0.43,w=1.8,top=0.35,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.44m = 8ft stone walls (nomination); total 13.7m = 38ft tower + 7ft Celtic cross.',photo_credit='NRHP nomination Text PDF photos (Photos PDF not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
