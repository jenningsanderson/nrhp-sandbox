#!/usr/bin/env python3
"""MANUAL bespoke: Montana State Normal School / Old Main (80002398), Dillon.
Read S7 + Photos p.1 southwest facade (octagonal tower L, stepped gable,
square tower, long addition R), p.3 southeast facade, Main Hall left,
1925 library right foreground (library NOT modeled).
Evidence: four-story red brick, stone foundation; 1897 section 79x68ft
(24.1x20.7m) Queen Anne outline/eclectic-Gothic, octagonal tower 18ft
across partially set out from east end of north-facing front, tent roof,
centralized hip roof three gabled ends pitched 13.5:12, all gables stepped,
north gable triangle of stepped windows, four dormers one per slope,
pointed-arch windows encircling in two bands, dark brick corbelling band
mid-level, dentil corbelling at cornice; 1907 addition 88x94ft (26.8x28.7m)
joined west side by 20x30ft 3-story corridor, two 15x15ft square 4-story
towers set back slightly from north front, pyramidal roofs, T roof four
intersecting gables, three smaller gables stepped, larger north gable four
pointed-arch windows 2nd-4th level (inner pair in larger arch w/ small
window between points); 1925 2-story 28x46ft brick corridor west to library.
FOOTPRINT FLAG (MAJOR, merged): Overture polygon spans u-48.9..51.1,
v-38.6..20.6 (local, u=NE 51deg, v=NW) -- Old Main plus 1925 library and
links merged. Modeled: Old Main only, u-15..51 along NW front v=19.4:
1897 block u31..51 (depth v-1..19.4 = text 68ft), corridor u21..31
recessed, 1907 addition u-7..21 (depth v-7.7..19.4 = 89ft), west library
link u-15..-7 lower. Library extensions (u<-15, v<-7.7) left empty.
Eave 12.8m (4 stories), ridge 16.8, octagonal tent top 21.8, square tower
pyramids 17.6 by photo proportion; Overture ML 8.48 rejected as low.
No generator, no photo textures.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'4d22e24a-78fe-41ca-b212-3bf4c3c761ea','version':2,
  'outline':[[-112.6406136,45.2089563],[-112.6408847,45.2087181],[-112.6406889,45.2086074],[-112.6404693,45.2088004],[-112.6403942,45.208758],[-112.6404179,45.2087372],[-112.6400983,45.2085567],[-112.6399489,45.2086879],[-112.6402562,45.2088615],[-112.6399634,45.2091188],[-112.6398023,45.2092604],[-112.6400726,45.2094131],[-112.6402349,45.2092705],[-112.6401277,45.20921],[-112.6402057,45.2091415],[-112.6403134,45.2092024],[-112.6404698,45.2090649],[-112.640355,45.2090001],[-112.6404866,45.2088845],[-112.6406136,45.2089563]]},
]
footprints.use(FOOTPRINTS)
from manual_common import Builder
REF, GERS = "80002398", "4d22e24a-78fe-41ca-b212-3bf4c3c761ea"
EAVE, TOTAL = 12.8, 23.4
A = math.radians(51); EU=(math.cos(A),math.sin(A)); EV=(-math.sin(A),math.cos(A))
def T(u,v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def build():
    pts,_=footprint(GERS); B=Builder(pts); g=B.g
    def seg(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
    def walls(u0,u1,v0,v1,h,mat="wall",h0=0.0):
        ref=T((u0+u1)/2,(v0+v1)/2)
        for a,b in [seg(u0,v0,u1,v0),seg(u1,v0,u1,v1),seg(u1,v1,u0,v1),seg(u0,v1,u0,v0)]:
            B.wall(a,b,h,mat,h0,0,ref)
    def box_uv(u0,u1,v0,v1,h0,h1,mat="wall"):
        c=T((u0+u1)/2,(v0+v1)/2); yaw=math.atan2(-EU[1],EU[0])
        g.box(mat,[c[0],(h0+h1)/2,-c[1]],[u1-u0,h1-h0,v1-v0],yaw=yaw)
    def bands(u0,u1,v0,v1,hs):
        ref=T((u0+u1)/2,(v0+v1)/2)
        for a,b in [seg(u0,v0,u1,v0),seg(u1,v0,u1,v1),seg(u1,v1,u0,v1),seg(u0,v1,u0,v0)]:
            for h0,h1,mat,off in hs: B.strip(a,b,h0,h1,mat,off,ref=ref)
    def hip(u0,u1,v0,v1,eave,top,inset=5.0,over=0.35):
        c=[T(u0-over,v0-over),T(u1+over,v0-over),T(u1+over,v1+over),T(u0-over,v1+over)]
        r=[T(u0+inset,(v0+v1)/2),T(u1-inset,(v0+v1)/2)]
        g.quad("roof",P(c[0],eave),P(c[1],eave),P(r[1],top),P(r[0],top),u=6,v=2)
        g.quad("roof",P(c[2],eave),P(c[3],eave),P(r[0],top),P(r[1],top),u=6,v=2)
        g.triangle("roof",P(c[1],eave),P(c[2],eave),P(r[1],top))
        g.triangle("roof",P(c[3],eave),P(c[0],eave),P(r[0],top))
    def gable(u0,u1,v0,v1,eave,top,axis="u",over=0.35):
        if axis=="u":  # ridge along u, gable faces at u ends
            rv=(v0+v1)/2
            g.quad("roof",P(T(u0-over,v0-over),eave),P(T(u1+over,v0-over),eave),P(T(u1+over,rv),top),P(T(u0-over,rv),top),u=6,v=2)
            g.quad("roof",P(T(u1+over,v1+over),eave),P(T(u0-over,v1+over),eave),P(T(u0-over,rv),top),P(T(u1+over,rv),top),u=6,v=2)
            for u in (u0,u1): g.triangle("wall",P(T(u,v0),eave),P(T(u,v1),eave),P(T(u,rv),top))
        else:          # ridge along v, gable faces at v ends
            ru=(u0+u1)/2
            g.quad("roof",P(T(u1+over,v0-over),eave),P(T(u1+over,v1+over),eave),P(T(ru,v1+over),top),P(T(ru,v0-over),top),u=4,v=2)
            g.quad("roof",P(T(u0-over,v1+over),eave),P(T(u0-over,v0-over),eave),P(T(ru,v0-over),top),P(T(ru,v1+over),top),u=4,v=2)
            for v in (v0,v1): g.triangle("wall",P(T(u0,v),eave),P(T(u1,v),eave),P(T(ru,v),top))
    def stepped_gable_front(cu,v,half_w,base,apex,steps=5):
        # stepped brick gable plate on front (v=const), stone caps
        for i in range(steps):
            w=half_w*(1-i/steps*0.82); h0=base+(apex-base)*i/steps; h1=base+(apex-base)*(i+1)/steps
            box_uv(cu-w,cu+w,v-0.35,v+0.35,h0,h1,"wall")
            box_uv(cu-w-0.12,cu+w+0.12,v-0.42,v+0.42,h1-0.14,h1,"wall")
    def pointed_row(face_seg,us,u_range,h0,h1,w=1.05):
        a,b=face_seg
        for u in us:
            t=(u-u_range[0])/(u_range[1]-u_range[0])
            # gothic-ish: arch primitive (round) reads as pointed at scale; add peak
            B.arch(a,b,t,w,h0,h1,ref=T(20,6))
            B.poly_on_face(a,b,t,w*0.9,[(-0.5,h1-0.55),(0.5,h1-0.55),(0,h1+0.32)],"accent",0.085,ref=T(20,6))
    # ---------- 1897 section (east) ----------
    walls(31,51,-1,19.4,EAVE)
    bands(31,51,-1,19.4,[(0,1.1,"trim",0.12),(6.15,6.65,"accent",0.16),
                         (12.25,12.55,"trim",0.2),(12.55,EAVE,"wall",0.3)])
    hip(31,51,-1,19.4,EAVE,16.8,inset=6.0)
    # north stepped gable + triangle of stepped windows; E/W gabled ends
    walls(37.5,44.5,18.6,19.4,EAVE)  # front projection under gable
    stepped_gable_front(41,19.4,3.6,EAVE,16.4)
    nf=seg(31,19.4,51,19.4)
    for du,h in [(-1.8,13.4),(0,14.2),(1.8,13.4)]:
        B.arch(nf[0],nf[1],(41+du-31)/20,0.8,h,h+1.5,ref=T(20,6))
    # dormers one per slope (front/back shown)
    for cu,v,sgn in [(34.5,17.6,1),(47.5,17.6,1),(41,0.8,-1)]:
        walls(cu-1.1,cu+1.1,v-0.8,v+0.8,13.9)
        gable(cu-1.1,cu+1.1,v-0.8,v+0.8,13.9,15.2,axis="v")
        f=seg(cu-1.1,v+sgn*0.8,cu+1.1,v+sgn*0.8)
        B.arch(f[0],f[1],0.5,0.9,12.9,13.85,ref=T(20,6))
    # pointed-arch bands front/back/east (two bands per S7 + upper row)
    for h0,h1 in [(1.7,4.6),(7.1,10.0),(10.5,12.1)]:
        pointed_row(nf,[33,35.6,38.2,43.8,46.4],(31,51),h0,h1)
        pointed_row(seg(51,-1,31,-1),[33.5,37,40.5,44,47.5],(51,31),h0,h1)
    ef=seg(51,-1,51,19.4)
    for h0,h1 in [(1.7,4.6),(7.1,10.0)]:
        for v in (3,7,11,15):
            B.arch(ef[0],ef[1],(v+1)/20.4,1.05,h0,h1,ref=T(20,6))
    # entrance loggia + broad steps under north gable (photo p.1)
    for du in (-2.2,0,2.2):
        B.arch(nf[0],nf[1],(41+du-31)/20,1.7,0.4,4.4,ref=T(20,6))
    for i in range(5):
        box_uv(37.6,44.4,19.4+i*0.45,19.85+i*0.45,0,0.95-0.19*i,"trim")
    # octagonal tower, east end of north front, tent roof
    tc=T(49.2,17.8)
    g.cylinder("wall",[tc[0],0,-tc[1]],2.75,15.6,segments=8)
    g.cylinder("trim",[tc[0],0,-tc[1]],2.9,1.1,segments=8)
    g.cylinder("accent",[tc[0],6.15,-tc[1]],2.86,0.5,segments=8)
    g.cylinder("trim",[tc[0],15.35,-tc[1]],3.0,0.45,segments=8)
    g.cone("roof",[tc[0],15.75,-tc[1]],3.05,7.15,segments=8)   # tent to 22.9
    B.column(tc,0.06,22.8,23.4,"accent",seg=6)
    # tower windows facing NW/N/NE (plan angles)
    for ang in (141,90,39):
        a=math.radians(ang); d=[math.cos(a),math.sin(a)]
        c=[tc[0]+d[0]*2.78,tc[1]+d[1]*2.78]
        tang=[-d[1],d[0]]
        f=([c[0]-tang[0]*0.55,c[1]-tang[1]*0.55],[c[0]+tang[0]*0.55,c[1]+tang[1]*0.55])
        for h0,h1 in [(2.0,4.8),(7.4,10.4),(11.2,14.6)]:
            B.arch(f[0],f[1],0.5,0.95,h0,h1,ref=tc)
    # ---------- corridor 1897<->1907 (3-story, recessed front) ----------
    walls(21,31,6.0,16.5,10.2)
    gable(21,31,6.0,16.5,10.2,13.2,axis="u")
    cf=seg(21,16.5,31,16.5)
    for h0,h1 in [(1.7,4.4),(6.8,9.4)]:
        pointed_row(cf,[23.5,26,28.5],(21,31),h0,h1)
    # ---------- 1907 addition (west) ----------
    walls(-7,21,-7.7,19.4,EAVE)
    bands(-7,21,-7.7,19.4,[(0,1.1,"trim",0.12),(6.15,6.65,"accent",0.16),
                           (12.25,12.55,"trim",0.2),(12.55,EAVE,"wall",0.3)])
    # T roof: main gable along u + cross gable to north front
    gable(-7,21,-7.7,13.0,EAVE,16.6,axis="u")
    walls(1.5,12.5,13.0,19.4,EAVE)
    gable(1.5,12.5,6.0,19.4,EAVE,16.6,axis="v")
    stepped_gable_front(7,19.4,4.6,EAVE,16.9,steps=6)
    af=seg(-7,19.4,21,19.4)
    # four tall pointed windows in north gable, 2nd-4th level (S7)
    for du in (-3.3,-1.15,1.15,3.3):
        B.arch(af[0],af[1],(7+du+7)/28,1.25,5.2,12.2,ref=T(7,6))
    B.arch(af[0],af[1],0.5,3.6,9.8,13.4,ref=T(7,6))     # larger inner arch
    B.window(af[0],af[1],0.5,0.8,11.6,12.9,ref=T(7,6))  # small window between points
    for h0,h1 in [(1.7,4.6),(7.1,10.0),(10.5,12.1)]:
        pointed_row(af,[-5.5,-2.5,16.5,19.5],(-7,21),h0,h1)
        pointed_row(seg(21,-7.7,-7,-7.7),[-4,0,4,8,12,16,19.5],(21,-7),h0,h1)
    B.door(af[0],af[1],0.5,w=2.0,h0=0.3,h1=3.6,ref=T(7,6))
    for i in range(4):
        box_uv(4.6,9.4,19.4+i*0.45,19.85+i*0.45,0,0.8-0.2*i,"trim")
    # square towers set back slightly from north front, pyramidal roofs
    for cu in (-4.5,18.5):
        walls(cu-2.3,cu+2.3,13.2,17.8,14.6)
        bands(cu-2.3,cu+2.3,13.2,17.8,[(0,1.1,"trim",0.12),(14.15,14.6,"trim",0.24)])
        # pyramidal roof aligned to tower square (uv corners -> apex)
        apex=T(cu,15.5)
        for a,b in [((cu-2.55,13.0),(cu+2.55,13.0)),((cu+2.55,13.0),(cu+2.55,18.0)),
                    ((cu+2.55,18.0),(cu-2.55,18.0)),((cu-2.55,18.0),(cu-2.55,13.0))]:
            g.triangle("roof",P(T(*a),14.6),P(T(*b),14.6),P(apex,18.1))
        tf=seg(cu-2.3,17.8,cu+2.3,17.8)
        for h0,h1 in [(2.0,4.8),(7.4,10.2),(11.0,13.8)]:
            B.arch(tf[0],tf[1],0.5,1.1,h0,h1,ref=T(cu,15.5))
    # stepped gables on addition S/W ends (smaller gables stepped, S7)
    for cu in (7,):
        for i in range(5):
            w=4.2*(1-i/5*0.8); h0=EAVE+(16.2-EAVE)*i/5; h1=EAVE+(16.2-EAVE)*(i+1)/5
            box_uv(cu-w,cu+w,-8.05,-7.35,h0,h1,"wall")
    # ---------- west library link (2-story corridor, library not modeled) ----------
    walls(-15,-7,-2,7.9,7.4)
    gable(-15,-7,-2,7.9,7.4,9.6,axis="u")
    lf=seg(-15,7.9,-7,7.9)
    wf2=seg(-15,-2,-15,7.9)
    for h0,h1 in [(1.5,3.8),(4.6,6.8)]:
        for v in (0.5,3.0,5.5): B.arch(wf2[0],wf2[1],(v+2)/9.9,0.95,h0,h1,ref=T(-11,3))
    for h0,h1 in [(1.5,3.8),(4.6,6.8)]:
        pointed_row(lf,[-13,-11,-9],(-15,-7),h0,h1,w=0.95)
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Montana State Normal School",GERS,B,
      [0.52,0.27,0.20,1],[0.34,0.33,0.32,1],[0.14,0.17,0.21,1],EAVE,23.4,
      "Manual bespoke from S7+Photos pp.1,3 viewed. Red brick 4-story: 1897 E block hip+stepped gables, octagonal tent-roof tower NE front, pointed-arch bands, corbelling; corridor; 1907 W addition T-roof, N stepped gable 4 tall pointed windows, two square pyramidal towers; W library link. Eave 12.8 tent 21.8 (Overture ML 8.48 low). Footprint merged with 1925 library -- Old Main only modeled, flagged. No generator/textures.",
      texture="brick")
