#!/usr/bin/env python3
"""MANUAL bespoke: North, Austin, House / The Castle (77000822), Billings 1902-03.
Read S7 + Photo p.1 front facade looking west-southwest (turret L, arched
porch center, stepped-gable dormer, evergreen obscures R portion).
Evidence: two-and-one-half story medieval brick + light sandstone, large
three-story turret SE corner terminating in pronounced brick battlement
with sandstone cappings, turret double-hung square-headed windows in
flattened masonry arches 1st/3rd, large 1st/2nd windows, smaller more
numerous 3rd, raised half-story, rusticated native stone foundation to
1st-floor sills, front porch semi-circular arches two front + single each
side, porch battlement w/ sandstone caps, flat porch roof, above it large
curved opening pronounced keystone (orig two large double-hung w/ divided
transom, now French doors + small side windows, awning), third floor brick
stepped-gable dormer sandstone caps single double-hung, similar stepped
dormers N/S/back, solarium/greenhouse SW corner original, rear 1-story red
brick garage arched door (behind, not in footprint -- not modeled).
Footprint ML rectangle 11.7x10.1m rotated 32deg: local u NE -5.9..5.9
(depth), v NW -5.1..5.1 (front width). Front = +u edge (NE, 29th St),
turret SE corner (u+,v-), solarium SW (u-,v-). Polygon omits turret/
porch/solarium projections -- modeled at corners, slight overhang flagged.
Eave 7.7m, ridge 10.9, turret battlement 10.3 by photo proportion
(area-default 5.0/9.77 too low for 2.5 raised stories). No generator/textures.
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
 {'gersId':'baf6c6f3-928c-4b78-acbd-5000f43263cf','version':1,
  'outline':[[-108.5122322,45.7862566],[-108.512104,45.7863126],[-108.5121748,45.7863893],[-108.512302,45.7863334],[-108.5122322,45.7862566]]},
]
footprints.use(FOOTPRINTS)
from manual_common import Builder
REF, GERS = "77000822", "baf6c6f3-928c-4b78-acbd-5000f43263cf"
EAVE, TOTAL = 7.7, 10.9
A = math.radians(32); EU=(math.cos(A),math.sin(A)); EV=(-math.sin(A),math.cos(A))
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
    # main body, rusticated stone foundation to first sills, stone bands
    walls(-5.9,5.9,-5.1,5.1,EAVE)
    for a,b in [seg(-5.9,-5.1,5.9,-5.1),seg(5.9,-5.1,5.9,5.1),seg(5.9,5.1,-5.9,5.1),seg(-5.9,5.1,-5.9,-5.1)]:
        B.strip(a,b,0,1.65,"trim",0.14,ref=T(0,0))
        for h in (0.55,1.1): B.strip(a,b,h,h+0.1,"wall",0.2,ref=T(0,0))
        B.strip(a,b,1.65,1.85,"trim",0.22,ref=T(0,0))
        B.strip(a,b,4.55,4.8,"trim",0.14,ref=T(0,0))     # sandstone band
        B.strip(a,b,7.35,EAVE,"trim",0.2,ref=T(0,0))     # eaves course
    # steep gable roof ridge along u (front/back gable ends), slate
    rv=0.0
    g.quad("roof",P(T(-6.25,-5.45),EAVE),P(T(6.25,-5.45),EAVE),P(T(6.25,rv),TOTAL),P(T(-6.25,rv),TOTAL),u=4,v=2)
    g.quad("roof",P(T(6.25,5.45),EAVE),P(T(-6.25,5.45),EAVE),P(T(-6.25,rv),TOTAL),P(T(6.25,rv),TOTAL),u=4,v=2)
    for u in (-5.9,5.9):
        g.triangle("wall",P(T(u,-5.1),EAVE),P(T(u,5.1),EAVE),P(T(u,rv),TOTAL))
    # stepped-gable dormers: front (+u, over porch), sides (+-v), back (-u)
    def stepped_dormer(cu,cv,face):
        # brick stepped plate + window; face F/B plate in v-h, S plate in u-h
        for i in range(4):
            w=1.15*(1-i/4*0.72); h0=7.0+i*0.62; h1=h0+0.62
            if face=="F": box_uv(cu-0.35,cu+0.35,cv-w,cv+w,h0,h1,"wall"); box_uv(cu-0.42,cu+0.42,cv-w-0.1,cv+w+0.1,h1-0.13,h1,"trim")
            elif face=="B": box_uv(cu-0.35,cu+0.35,cv-w,cv+w,h0,h1,"wall"); box_uv(cu-0.42,cu+0.42,cv-w-0.1,cv+w+0.1,h1-0.13,h1,"trim")
            else: box_uv(cu-w,cu+w,cv-0.35,cv+0.35,h0,h1,"wall"); box_uv(cu-w-0.1,cu+w+0.1,cv-0.42,cv+0.42,h1-0.13,h1,"trim")
        if face=="F":
            f=seg(cu+0.35,cv-1.15,cu+0.35,cv+1.15); B.window(f[0],f[1],0.5,0.85,7.15,8.75,ref=T(0,cv))
        elif face=="B":
            f=seg(cu-0.35,cv+1.15,cu-0.35,cv-1.15); B.window(f[0],f[1],0.5,0.85,7.15,8.75,ref=T(0,cv))
        else:
            sgn=1 if cv>0 else -1
            f=seg(cu-1.15,cv+sgn*0.35,cu+1.15,cv+sgn*0.35); B.window(f[0],f[1],0.5,0.85,7.15,8.75,ref=T(cu,0))
    stepped_dormer(5.9,0.6,"F"); stepped_dormer(-5.9,0.0,"B")
    stepped_dormer(0.5,5.1,"S"); stepped_dormer(0.5,-5.1,"S")
    # TURRET SE corner: round, 3 stories, battlement merlons sandstone caps
    tc=T(5.35,-4.55)
    g.cylinder("wall",[tc[0],0,-tc[1]],2.35,9.55,segments=20)
    g.cylinder("trim",[tc[0],0,-tc[1]],2.5,1.65,segments=20)
    g.cylinder("trim",[tc[0],4.55,-tc[1]],2.46,0.28,segments=20)
    g.cylinder("trim",[tc[0],9.35,-tc[1]],2.52,0.32,segments=20)
    for i in range(18):
        ang=2*math.pi*i/18; c=[tc[0]+2.28*math.cos(ang),tc[1]+2.28*math.sin(ang)]
        yaw=math.atan2(-math.sin(ang),math.cos(ang))
        g.box("wall",[c[0],9.95,-c[1]],[0.48,0.85,0.34],yaw=yaw)
        g.box("trim",[c[0],10.42,-c[1]],[0.56,0.14,0.42],yaw=yaw)
    # turret windows: large 1st/2nd, smaller numerous 3rd, flattened arches
    for ang_deg in (32,77,122,-13):
        a=math.radians(ang_deg); d=[math.cos(a),math.sin(a)]; tang=[-d[1],d[0]]
        c=[tc[0]+d[0]*2.38,tc[1]+d[1]*2.38]
        f=([c[0]-tang[0]*0.55,c[1]-tang[1]*0.55],[c[0]+tang[0]*0.55,c[1]+tang[1]*0.55])
        B.window(f[0],f[1],0.5,0.95,1.95,4.25,ref=tc)
        B.window(f[0],f[1],0.5,0.95,5.05,7.15,ref=tc)
        B.window(f[0],f[1],0.5,0.62,7.95,9.05,ref=tc)
    # FRONT PORCH: projecting, 2 arches front + 1 each side, battlement top
    walls(5.9,7.55,-1.7,2.9,4.15)
    box_uv(5.8,7.7,-1.85,3.05,4.15,4.38,"trim")          # flat roof slab
    for i in range(7):                                    # front merlons
        v=-1.55+i*0.72; box_uv(7.28,7.62,v,v+0.42,4.38,4.95,"wall"); box_uv(7.24,7.66,v-0.04,v+0.46,4.95,5.08,"trim")
    for i in range(3):
        u=6.05+i*0.62
        box_uv(u,u+0.38,2.72,3.02,4.38,4.95,"wall"); box_uv(u,u+0.38,-1.82,-1.52,4.38,4.95,"wall")
    pf=seg(7.55,-1.7,7.55,2.9)
    for t in (0.27,0.73): B.arch(pf[0],pf[1],t,1.65,1.15,3.85,mat="accent",ref=T(6.7,0.6))
    for v,sgn in [(2.9,1),(-1.7,-1)]:
        f=seg(5.9,v,7.55,v); B.arch(f[0],f[1],0.5,1.25,1.15,3.85,ref=T(6.7,0.6))
    B.door(seg(5.9,-1.7,5.9,2.9)[0],seg(5.9,-1.7,5.9,2.9)[1],0.5,w=1.25,h0=1.15,h1=3.5,ref=T(6.7,0.6))
    for i in range(4):  # entry steps down from raised porch
        box_uv(7.55+i*0.4,7.95+i*0.4,-0.3,1.5,0,1.05-0.26*i,"trim")
    # above porch: large curved opening, keystone, French doors, awning (photo)
    ff=seg(5.9,-5.1,5.9,5.1)
    B.arch(ff[0],ff[1],(0.6+5.1)/10.2,3.1,4.85,7.25,ref=T(0,0))
    B.rect(ff[0],ff[1],(0.6+5.1)/10.2,0.34,7.05,7.62,"trim",off=0.14,ref=T(0,0))  # keystone
    for dv in (-0.75,0.75):
        B.window(ff[0],ff[1],(0.6+dv+5.1)/10.2,1.05,4.95,6.95,mullions=2,ref=T(0,0))
    for dv in (-1.95,1.95):
        B.window(ff[0],ff[1],(0.6+dv+5.1)/10.2,0.62,5.3,6.6,ref=T(0,0))
    g.quad("roof",P(T(6.85,-0.95),6.7),P(T(6.85,2.15),6.7),P(T(5.95,2.15),7.1),P(T(5.95,-0.95),7.1),u=2,v=1)  # awning
    # front windows right of porch (obscured by evergreen in photo: inferred)
    for v in (3.9,):
        B.window(ff[0],ff[1],(v+5.1)/10.2,1.05,1.95,4.25,ref=T(0,0))
        B.window(ff[0],ff[1],(v+5.1)/10.2,1.05,5.05,7.15,ref=T(0,0))
    # side/back windows large square-headed
    for face,f,us,ur in [("N",seg(5.9,5.1,-5.9,5.1),[3.8,0.5,-2.8,-4.8],(5.9,-5.9)),
                         ("S",seg(-5.9,-5.1,5.9,-5.1),[-0.5,2.2],(-5.9,5.9)),
                         ("B",seg(-5.9,5.1,-5.9,-5.1),[3.2,0.6,-2.2],(5.1,-5.1))]:
        for u in us:
            t=(u-ur[0])/(ur[1]-ur[0])
            B.window(f[0],f[1],t,1.05,1.95,4.25,ref=T(0,0))
            B.window(f[0],f[1],t,1.05,5.05,7.15,ref=T(0,0))
    # SOLARIUM SW corner: glazed, shed roof
    walls(-7.3,-5.9,-5.1,-0.9,3.3)
    g.quad("roof",P(T(-7.55,-5.35),3.35),P(T(-7.55,-0.65),3.35),P(T(-5.8,-0.65),3.95),P(T(-5.8,-5.35),3.95),u=2,v=2)
    sf=seg(-7.3,-5.1,-7.3,-0.9)
    for t in (0.22,0.5,0.78): B.window(sf[0],sf[1],t,1.05,0.7,2.9,mullions=2,ref=T(-6.6,-3))
    sf2=seg(-7.3,-5.1,-5.9,-5.1)
    B.window(sf2[0],sf2[1],0.5,1.0,0.7,2.9,mullions=2,ref=T(-6.6,-3))
    # chimney brick w/ stone cap (photo, behind dormer)
    box_uv(-0.6,0.5,-0.55,0.55,9.6,11.55,"wall"); box_uv(-0.72,0.62,-0.67,0.67,11.55,11.78,"trim")
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"North, Austin, House",GERS,B,
      [0.55,0.36,0.28,1],[0.30,0.29,0.28,1],[0.15,0.18,0.22,1],EAVE,11.78,
      "Manual bespoke from S7+Photo p.1 viewed. Medieval brick/sandstone Castle: 3-story round SE turret battlement sandstone caps, arched front porch battlement, curved opening+keystone+French doors+awning above, stepped-gable dormers front/sides/back, rusticated stone foundation, SW solarium. Eave 7.7 ridge 10.9 turret 10.5. ML rectangle omits turret/porch/solarium projections, flagged. Rear garage not modeled. No generator/textures.",
      texture="brick")
