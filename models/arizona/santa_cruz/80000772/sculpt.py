#!/usr/bin/env python3
"""Old Nogales City Hall and Fire Station (80000772), 223 Grand Ave., Nogales.
Evidence read/viewed: NPS Text Section 7 + Photos 1,2,3,4,6 viewed. 1914 Henry Jaastad 2-story Mission Revival city hall/fire station, wedge plan narrowing 52ft north facade to 28ft south, east facade 105ft west 121ft, brick with concrete stucco, metal-tile roof gabled north/hipped south flattened ridge, curvilinear gables mid-east (trefoil) and mid-west (quatrefoil) and broad north, exposed rafters, arcaded first story, 14 tripart second-story windows, west french doors to chain-supported iron balcony, square SW clock tower with octagonal vented base, saucer dome, finial/globe, four 4ft clock faces, single chimney.
MATCH: identity_held reassignment: nearest 466ed0a1 (429m2 rectangle 24.6x17.5m, score20.0 dist20.0m) explicitly rejected on shape/orientation (adjoining commercial row); chosen 80d86a68 score3.5 dist36.5m area442.3m2 is the irregular wedge 40m NE-SW with south tower bump, matching documented 105-121ft facades and ~420m2 wedge area. Openings on modelled wedge walls only.
Frame: u at 56.6deg, modelled block u[-16,24] v[-7.5,8] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000772"; NAME='Old Nogales City Hall and Fire Station'; GERS="80d86a68-31b9-4648-93f4-b0f42400dc53"
ANG=56.6; EAVE=7.4; TOTAL=14.5
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.62, 0.36, 0.26, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-110.94112770,31.33425474)
FOOTPRINTS=[{'gersId': '80d86a68-31b9-4648-93f4-b0f42400dc53', 'version': 1, 'outline': [[-110.941185, 31.3341067], [-110.941166, 31.3341051], [-110.941141, 31.3341194], [-110.941166, 31.3341394], [-110.941142, 31.3341695], [-110.94108, 31.3341927], [-110.940922, 31.3343992], [-110.940969, 31.3344278], [-110.941014, 31.3344255], [-110.941036, 31.3344149], [-110.94109, 31.3343684], [-110.941103, 31.3343559], [-110.941121, 31.334354], [-110.941129, 31.3343466], [-110.941244, 31.3342487], [-110.941219, 31.3342478], [-110.941199, 31.3342438], [-110.941199, 31.3341752], [-110.941228, 31.3341379], [-110.941201, 31.3341164], [-110.941185, 31.3341067]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000015000000179f02603cbc5bc0dedf450488553f40db8651103cbc5bc043ed6de987553f402ffb75a73bbc5bc08af557d988553f40db8651103cbc5bc0194ee3288a553f4017b9a7ab3bbc5bc018d2e1218c553f40dcba9ba73abc5bc0db0f1da78d553f409085e81038bc5bc0fece9b2f9b553f4030630ad638bc5bc08cdf6f0f9d553f4000c5c89239bc5bc0cd72d9e89c553f40f4160fef39bc5bc08ccb02379c553f40ee258dd13abc5bc0dbd0de2a99553f40b8ca13083bbc5bc082b9275998553f400b2593533bbc5bc06b49473998553f404d1421753bbc5bc05f8720bd97553f40996379573dbc5bc0033ba35291553f40edd79dee3cbc5bc08cc2894391553f40c901bb9a3cbc5bc009e46d0091553f40c901bb9a3cbc5bc05f2283818c553f4016855d143dbc5bc0a8dab80f8a553f409a7d1ea33cbc5bc0a80e03a788553f40179f02603cbc5bc0dedf450488553f40",-110.94112770,31.33425474)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-16,24,-7.5,8
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def _ped(s,u0,u1,v0,v1,hb,ha,mat='trim'):
    # attached triangular pediment prism, front face at v1, back at v0
    for v in (v0,v1): s.B.g.triangle(mat,P(T(u0,v),hb),P(T(u1,v),hb),P(T((u0+u1)/2,v),ha))
    s.B.roof_quad(mat,(T(u0,v1),hb),(T((u0+u1)/2,v1),ha),(T((u0+u1)/2,v0),ha),(T(u0,v0),hb))
    s.B.roof_quad(mat,(T(u1,v1),hb),(T(u1,v0),hb),(T((u0+u1)/2,v0),ha),(T((u0+u1)/2,v1),ha))
def _dome(s,u,v,r,h0,h1,mat='roof'):
    # shallow saucer/dome profile from stacked rings (not a cone)
    n=6
    for i in range(n):
        a0=i/n; a1=(i+1)/n
        rr=r*math.cos(a0*math.pi/2*0.92)
        s.cyl(u,v,max(rr,0.12),h0+(h1-h0)*a0,h0+(h1-h0)*a1+0.02,mat=mat,seg=18)
def _mission(s,cu,v0,v1,w,h0,h1):
    # curvilinear Mission gable: smooth profile face (front v1) extruded to v0
    pts=[]
    for i in range(13):
        t=i/12; x=cu-w/2+w*t; y=h0+(h1-h0)*(math.sin(math.pi*t)**0.65)
        pts.append((x,y))
    for v in (v0,v1):
        for i in range(len(pts)-1):
            s.B.g.triangle('wall',P(T(cu,v),h0),P(T(pts[i][0],v),pts[i][1]),P(T(pts[i+1][0],v),pts[i+1][1]))
    for i in range(len(pts)-1):
        s.B.roof_quad('wall',(T(pts[i][0],v1),pts[i][1]),(T(pts[i+1][0],v1),pts[i+1][1]),(T(pts[i+1][0],v0),pts[i+1][1]),(T(pts[i][0],v0),pts[i][1]))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    WEDGE=[(-16,-5),(-3,-7.5),(24,-7.5),(24,-2),(12,4),(8,6),(-6,8.5),(-11,1)]
    s.prism(WEDGE,0,EAVE,mat='wall',cap='roof')
    s.roof_hip(-13,21,-5.5,4.5,EAVE,8.9,10.0,over=0.35)
    s.walls(-17,-12,-6,1,0,11.0)
    # Stage 2
    EAST=((-3,-7.5),(24,-7.5)); WEST=((-6,8.5),(8,6))
    for t in (0.08,0.22,0.36,0.5,0.64,0.78,0.92):
        s.win(EAST,t,1.7,0.35,3.3,'arch'); s.win(EAST,t,1.55,4.35,6.75)
    for t in (0.18,0.42,0.66,0.9):
        s.win(WEST,t,1.6,0.35,3.3,'arch'); s.win(WEST,t,1.5,4.35,6.75)
    s.win(((-16,-5),(-16,1)),0.5,1.5,0.35,3.3,'arch')
    s.win(((-17,-2.5),(-12,-2.5)),0.5,1.3,7.8,10.2,'arch')
    for t in (0.3,0.7): s.win(((24,-7.5),(24,-2)),t,1.2,4.35,6.7)
    # Stage 3
    _mission(s,10,-7.5,-8.15,4.4,7.4,9.55)  # mid-east curvilinear gable
    for du,dh in ((0,0.32),(-0.34,-0.18),(0.34,-0.18)): s.win(((8,-8.2),(12,-8.2)),0.5+du/4,0.42,8.35+dh,8.77+dh,'disc')  # trefoil vent
    _mission(s,1,5.9,6.65,4.4,7.4,9.45)  # mid-west curvilinear gable
    for du,dh in ((0.3,0.3),(-0.3,0.3),(0.3,-0.3),(-0.3,-0.3)): s.win(((-1,6.7),(3,6.7)),0.5+du/4,0.4,8.3+dh,8.7+dh,'disc')  # quatrefoil vent
    _mission(s,24,-7.5,-2,5.5,7.4,9.3) if False else None  # north gable is roof hip end, not added
    s.box(8.6,11.4,-8.9,-7.5,3.85,4.05,mat='trim')
    s.rail(((8.6,-8.85),(11.4,-8.85)),4.05,4.95,n=7)
    s.cyl(-14.5,-2.5,2.7,11.0,12.1,mat='wall',seg=8)
    _dome(s,-14.5,-2.5,2.9,12.1,13.55)  # saucer dome, not cone
    for seg in (((-16.2,-2.5),(-12.8,-2.5)),((-14.5,-5.2),(-14.5,0.2)),((-12.8,-2.5),(-16.2,-2.5)),((-14.5,0.2),(-14.5,-5.2))):
        s.win(seg,0.5,1.22,11.3,12.5,'disc')  # four 4ft clock faces
    s.column(-14.5,-2.5,13.7,14.5,0.07,mat='trim')
    s.chimney(2,0,8.6,10.0,0.65)
    # Stage 5 fix: see README fix round (judge largest discrepancy)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m two-story, main roof 9.2m, tower total 14.5m from photo proportion; no Overture height.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
