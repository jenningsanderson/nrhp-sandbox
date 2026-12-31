#!/usr/bin/env python3
"""Joseph, Lyman C., House (75000054), Middletown, Newport County, RI.
Evidence: 1882-83 Clarence Luce Shingle Style summer house: long rectangular 2.5-storey gambrel-and-gable structure E-W including attached former stable; random native ashlar foundations/porch surrounds/most first-floor walls, horizontal coursing; high weathered-shingle gambrel containing second floor and half-storey, many dormers; entrance/sitting porch cut under gambrel around west end, slender round columns on stone parapet; north stonework carried to second floor with arch sheltering modest main entrance; stable extending west, lower gabled roof, set back on north front, arched one-storey N-S passageway separating; former round tower gone (hurricane) - not modelled; two tall articulated brick chimneys corbelled at tops; three-sided bay east of entrance on north front, three-sided oriel south first floor; no applied ornamental trim.
Match: Chosen named candidate score 36.1 at 19.8 m, area 497 m2, name 'Lyman C. Josephs House', margin over next (6.6); long E-W footprint matches documented main house plus attached former stable. Confident.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement; stage-5 judge-fix, stage-7 re-judge fix (candidate)."""
import json, math, sys
from pathlib import Path
REF="75000054"; NAME='Joseph, Lyman C., House'; GERS="9acb055c-5a03-4ed8-b24a-737c253c9a3c"
ANG=-2; EAVE=4.5; TOTAL=11.6
WALL=[0.48,0.40,0.32]; ROOF=[0.34,0.30,0.26]; ACCENT=[0.52,0.30,0.24]; TRIM=[0.76,0.71,0.62]; TEXTURE="clapboard"  # valid plain_texture kind: horizontal courses read as weathered-shingle coursing on wall; trim=ashlar stone tone (random-ashlar geometry below), accent=brick
ANCHOR=(-71.27571176, 41.48703653)
FOOTPRINTS=[
 {'gersId': '9acb055c-5a03-4ed8-b24a-737c253c9a3c', 'version': 2, 'outline': [[-71.2754828, 41.4869741], [-71.2754847, 41.4870392], [-71.2756502, 41.4870365], [-71.2756506, 41.4870514], [-71.2756841, 41.4870509], [-71.2756852, 41.4870903], [-71.27603, 41.4870846], [-71.2760265, 41.4869652], [-71.2754828, 41.4869741]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("0103000000010000000900000013279c82a1d151c0e0bfd42a55be44401943948aa1d151c05cefed4c57be4440b288bc40a4d151c0aaba473657be4440dc076a42a4d151c04a3c45b357be4440be61eccea4d151c0627e13af57be4440707f89d3a4d151c0735996f958be4440c1adbb79aad151c050b1c5c958be444014950d6baad151c022252ce054be444013279c82a1d151c0e0bfd42a55be4440",-71.27571176,41.48703653)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,1.0])

import math as _m
# Stage-5 helpers. Palette slots (explicit colours in header): wall=main
# wall, roof=roof + dark glazing, accent=brick/stone secondary (green
# lantern only at 77000024), trim=light trim/stone/stucco. Openings are
# explicit-direction, proud of the wall plane, thin-framed, with glazing
# bars; mouldings are flat in the wall plane, never pyramids.
def _p(s,u,v,h):
    x,y=s.T(u,v); return [x,h,-y]
def _quad(s,mat,pts):
    n=max(1,int(_m.hypot(pts[1][0]-pts[0][0],pts[1][1]-pts[0][1],pts[1][2]-pts[0][2])/1.4))
    m=max(1,int(_m.hypot(pts[3][0]-pts[0][0],pts[3][1]-pts[0][1],pts[3][2]-pts[0][2])/1.4))
    def L(a,b,f): return tuple(a[k]+(b[k]-a[k])*f for k in range(3))
    for i in range(n):
        for j in range(m):
            a=L(L(pts[0],pts[1],i/n),L(pts[3],pts[2],i/n),j/m)
            b=L(L(pts[0],pts[1],(i+1)/n),L(pts[3],pts[2],(i+1)/n),j/m)
            c=L(L(pts[0],pts[1],(i+1)/n),L(pts[3],pts[2],(i+1)/n),(j+1)/m)
            d=L(L(pts[0],pts[1],i/n),L(pts[3],pts[2],i/n),(j+1)/m)
            s.B.g.quad(mat,*[_p(s,*r) for r in (a,b,c,d)],u=2,v=1)
def _tri(s,mat,pts):
    s.B.g.triangle(mat,*[_p(s,*r) for r in pts])
def _profile(s,axis,stations,mat="roof",cap="wall",cap_idx=(0,-1)):
    def pt(along,cross,h): return (along,cross,h) if axis=="u" else (cross,along,h)
    for (a0,p0),(a1,p1) in zip(stations,stations[1:]):
        for j in range(len(p0)-1):
            _quad(s,mat,[pt(a0,*p0[j]),pt(a1,*p1[j]),pt(a1,*p1[j+1]),pt(a0,*p0[j+1])])
    if cap:
        for idx in cap_idx:
            a,prof=stations[idx]
            for j in range(1,len(prof)-1):
                _tri(s,cap,[pt(a,*prof[0]),pt(a,*prof[j]),pt(a,*prof[j+1])])
def _strip(s,p,q,normal,w=0.22,mat="trim",proud=0.07):
    d=[q[k]-p[k] for k in range(3)]; L=_m.hypot(*d) or 1; d=[x/L for x in d]
    n=[normal[0],normal[1],0.0]
    perp=[d[1]*n[2]-d[2]*n[1],d[2]*n[0]-d[0]*n[2],d[0]*n[1]-d[1]*n[0]]
    pl=_m.hypot(*perp) or 1; perp=[x/pl*w/2 for x in perp]
    off=[normal[0]*proud,normal[1]*proud,0.0]
    pts=[tuple(p[k]-perp[k]+off[k] for k in range(3)),
         tuple(q[k]-perp[k]+off[k] for k in range(3)),
         tuple(q[k]+perp[k]+off[k] for k in range(3)),
         tuple(p[k]+perp[k]+off[k] for k in range(3))]
    _quad(s,mat,pts)
def _fquad(s,c,dir,w,h0,h1,off,mat):
    t=(-dir[1],dir[0]); cu,cv=c[0]+dir[0]*off,c[1]+dir[1]*off
    pts=[(cu-t[0]*w/2,cv-t[1]*w/2,h0),(cu+t[0]*w/2,cv+t[1]*w/2,h0),
         (cu+t[0]*w/2,cv+t[1]*w/2,h1),(cu-t[0]*w/2,cv-t[1]*w/2,h1)]
    _quad(s,mat,pts)
def _win(s,c,dir,w,h0,h1,cols=2,rows=2,mat="roof",frame=0.08,fmat="trim"):
    if frame: _fquad(s,c,dir,w+2*frame,h0-frame,h1+frame,0.055,fmat)
    _fquad(s,c,dir,w,h0,h1,0.095,mat)
    t=(-dir[1],dir[0])
    for k in range(1,cols):
        f=(k/cols-0.5)*w
        _fquad(s,(c[0]+t[0]*f,c[1]+t[1]*f),dir,0.045,h0,h1,0.125,fmat)
    for k in range(1,rows):
        hh=h0+(h1-h0)*k/rows
        _fquad(s,c,dir,w,hh-0.028,hh+0.028,0.125,fmat)
def _door(s,c,dir,w,h0,h1,mat="roof",double=False,panels=2):
    _fquad(s,c,dir,w+0.16,h0-0.04,h1+0.08,0.055,"trim")
    _fquad(s,c,dir,w,h0,h1,0.095,mat)
    t=(-dir[1],dir[0]); leaves=[-w/4,w/4] if double else [0]
    if double: _fquad(s,c,dir,0.05,h0,h1,0.125,"trim")
    for lf in leaves:
        cc=(c[0]+t[0]*lf,c[1]+t[1]*lf); pw=(w/2-0.18) if double else (w-0.3)
        for i in range(panels):
            ph0=h0+0.22+i*(h1-h0-0.44)/panels; ph1=ph0+(h1-h0-0.44)/panels-0.16
            _fquad(s,cc,dir,pw,ph0,ph1,0.115,"trim")
            _fquad(s,cc,dir,pw-0.05,ph0+0.025,ph1-0.025,0.13,mat)
def _disc(s,c,dir,r,hc,mat="roof"):
    t=(-dir[1],dir[0])
    for rr,off,mm in ((r+0.1,0.06,"trim"),(r,0.1,mat)):
        cu,cv=c[0]+dir[0]*off,c[1]+dir[1]*off; cen=(cu,cv,hc)
        pts=[(cu+t[0]*rr*_m.cos(2*_m.pi*i/16),cv+t[1]*rr*_m.cos(2*_m.pi*i/16),
              hc+rr*_m.sin(2*_m.pi*i/16)) for i in range(16)]
        for i in range(16): _tri(s,mm,[cen,pts[i],pts[(i+1)%16]])
def _eyebrow(s,c,dir,w,h0,h1):
    # flat triangular moulding in the wall plane: trim outer, wall inner
    t=(-dir[1],dir[0])
    for ww,hh0,hh1,off,mm in ((w,h0,h1,0.06,"trim"),(w-0.34,h0+0.1,h1-0.26,0.085,"wall")):
        cu,cv=c[0]+dir[0]*off,c[1]+dir[1]*off
        _tri(s,mm,[(cu-t[0]*ww/2,cv-t[1]*ww/2,hh0),(cu+t[0]*ww/2,cv+t[1]*ww/2,hh0),(cu,cv,hh1)])
def _dormer(s,u,v,face,hb,w=1.2,h=1.5,depth=1.4,mat="wall"):
    if face in "SN":
        sgn=1 if face=="S" else -1; v1=v+sgn*depth
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),hb,hb+h,mat=mat,sides="EW"+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),hb+h,hb+h+w*0.5,axis="v",over=0.14)
        _win(s,(u,v),(0,-sgn),w*0.58,hb+0.28,hb+h-0.18,cols=2,rows=2)
        _strip(s,(u-w/2-0.08,v,hb+h),(u,v,hb+h+w*0.52),(0,-sgn),w=0.16)
        _strip(s,(u+w/2+0.08,v,hb+h),(u,v,hb+h+w*0.52),(0,-sgn),w=0.16)
    else:
        sgn=1 if face=="W" else -1; u1=u+sgn*depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,hb,hb+h,mat=mat,sides="NS"+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,hb+h,hb+h+w*0.5,axis="u",over=0.14)
        _win(s,(u,v),(-sgn,0),w*0.58,hb+0.28,hb+h-0.18,cols=2,rows=2)
def _chim(s,u,v,h0,h1,w=0.95,mat="accent"):
    s.chimney(u,v,h0,h1,w=w,mat=mat)
    s.box(u-w/2-0.1,u+w/2+0.1,v-w/2-0.1,v+w/2+0.1,h1-0.62,h1-0.44,mat=mat)
    s.box(u-w/2-0.07,u+w/2+0.07,v-w/2-0.07,v+w/2+0.07,h1-0.3,h1-0.16,mat=mat)
def _dentils(s,p,q,h,n):
    for i in range(n):
        f=(i+0.5)/n; u=p[0]+(q[0]-p[0])*f; v=p[1]+(q[1]-p[1])*f
        s.box(u-0.09,u+0.09,v-0.09,v+0.09,h-0.3,h,mat="trim")

def _ashlar(s,c0,c1,dir,h0,h1,seed=0):
    # Random native ashlar: long narrow stones, varied row heights and
    # stone lengths, irregular joints, two stone tones (trim/wall) proud
    # of a dark mortar base wall -- not regular coursing stripes.
    L=_m.hypot(c1[0]-c0[0],c1[1]-c0[1]); t=((c1[0]-c0[0])/L,(c1[1]-c0[1])/L)
    rows=[0.62,0.47,0.71,0.54,0.66,0.50,0.58,0.44]
    lens=[1.75,1.05,2.25,0.9,1.45,1.95,1.2,1.6,0.85,2.05]
    h=h0; j=0
    while h<h1-0.18:
        rh=min(rows[(j+seed)%len(rows)],h1-h); x=0.0; i=0
        while x<L-0.25:
            ln=min(lens[(i*3+j+seed)%len(lens)],L-x)
            proud=0.030+0.008*((i*7+j*3+seed)%3)
            mat="wall" if (i*11+j*7+seed)%8==0 else "trim"
            def pt(xx,hh):
                return (c0[0]+t[0]*xx+dir[0]*proud,c0[1]+t[1]*xx+dir[1]*proud,hh)
            _quad(s,mat,[pt(x+0.025,h+0.022),pt(x+ln-0.025,h+0.022),
                         pt(x+ln-0.025,h+rh-0.022),pt(x+0.025,h+rh-0.022)])
            x+=ln; i+=1
        h+=rh; j+=1
def _slope_bands(s,u0,u1,prof,step=0.55,mat="roof"):
    # Shingle coursing relief: thin proud bands across a roof/wall
    # profile (v,h) at shingle-course intervals, following the slope.
    for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
        dv,dh=v1-v0,h1-h0; L=_m.hypot(dv,dh); n=max(1,int(L/step))
        tv,th=dv/L,dh/L; nv,nh=-th,tv
        for k in range(1,n):
            f=k/n; cv,ch=v0+dv*f+nv*0.07,h0+dh*f+nh*0.07
            _quad(s,mat,[(u0,cv-tv*0.045,ch-th*0.045),(u1,cv-tv*0.045,ch-th*0.045),
                         (u1,cv+tv*0.045,ch+th*0.045),(u0,cv+tv*0.045,ch+th*0.045)])

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-7: main house raised/enlarged within the footprint to its
    # documented presence -- high gambrel (ridge 11.6 m) overspreading
    # the west porch as documented ("larger second-story mass covers
    # the porch voids"), first floor 4.5 m -- and the long stable made
    # subordinate (eave 3.2 m, ridge 5.4 m). True gambrel kept: steep
    # lower slope containing the second floor, shallower upper slope.
    # Random ashlar geometry (varied long narrow stones, two tones,
    # dark mortar) replaces the even grey coursing stripes; valid
    # clapboard texture + proud coursing bands give shingle relief.
    # Lost round tower remains omitted. Footprint/GERS unchanged.
    # ashlar first floor on dark mortar base
    s.walls(7,19,-7,0.5,0,4.5,mat="roof")
    _ashlar(s,(7,-7),(19,-7),(0,-1),0,4.5,seed=1)
    _ashlar(s,(19,0.5),(7,0.5),(0,1),0,4.5,seed=3)
    _ashlar(s,(19,-7),(19,0.5),(1,0),0,4.5,seed=5)
    _ashlar(s,(7,0.5),(7,-7),(-1,0),0,4.5,seed=2)
    # gambrel loft over main house AND west porch, shingle tone + relief
    prof=[(-7.7,4.3),(-6.25,8.5),(-3.25,11.6),(-0.25,8.5),(1.2,4.3)]
    _profile(s,"u",[(2.9,prof),(19.3,prof)],mat="wall",cap="wall")
    _slope_bands(s,2.9,19.3,prof,step=0.55,mat="roof")
    s.box(2.9,19.3,-3.45,-3.05,11.52,11.68,mat="roof")
    # west porch cut under gambrel: ashlar parapet, slender columns
    s.box(2.6,7,-7.15,-6.75,0,0.95,mat="roof")
    _ashlar(s,(2.6,-7.15),(7,-7.15),(0,-1),0,0.95,seed=4)
    s.box(2.6,3.0,-7,0.5,0,0.95,mat="roof")
    _ashlar(s,(2.6,0.5),(2.6,-7),(-1,0),0,0.95,seed=6)
    for u in (3.1,5.2,6.8):
        s.column(u,-6.7,0.95,4.3,r=0.14); s.column(u,0.2,0.95,4.3,r=0.14)
    _win(s,(4.8,-6.85),(0,-1),1.6,1.1,3.9,cols=2,rows=2)
    # north stonework carried to second floor, arched entrance
    s.walls(2.6,7,0.5,1.8,0,5.9,mat="roof")
    _ashlar(s,(2.6,1.8),(7,1.8),(0,1),0,5.9,seed=7)
    s.win(((2.6,1.8),(7,1.8)),0.5,1.5,0.3,3.6,"arch",mat="roof")
    s.steps(((2.6,1.8),(7,1.8)),0.5,w=2.2,top=0.45,n=3)
    # three-sided bay east of entrance, ashlar
    s.prism([(10.8,0.5),(11.4,1.7),(13.2,1.7),(13.8,0.5)],0.7,4.2,mat="roof",cap="roof")
    _ashlar(s,(11.4,1.7),(13.2,1.7),(0,1),0.7,4.2,seed=8)
    _win(s,(12.3,1.7),(0,1),1.2,1.2,3.9,cols=2,rows=2)
    _win(s,(11.1,1.1),(-1,1),0.7,1.2,3.9,cols=1,rows=2)
    _win(s,(13.5,1.1),(1,1),0.7,1.2,3.9,cols=1,rows=2)
    # south three-sided oriel, shingle with coursing bands
    s.prism([(12.8,-7),(13.4,-8.1),(15.2,-8.1),(15.8,-7)],1.4,4.3,mat="wall",cap="roof")
    for hh in (1.85,2.3,2.75,3.2,3.65,4.05):
        _fquad(s,(14.3,-8.1),(0,-1),1.84,hh,hh+0.07,0.04,"roof")
    _win(s,(14.3,-8.1),(0,-1),1.2,1.8,4.0,cols=2,rows=2)
    _win(s,(13.1,-7.55),(-1,-1),0.7,1.8,4.0,cols=1,rows=2)
    _win(s,(15.5,-7.55),(1,-1),0.7,1.8,4.0,cols=1,rows=2)
    for u in (9.5,16.5,18.2):
        _win(s,(u,0.5),(0,1),1.1,1.25,3.75,cols=2,rows=2)
    for u in (9.5,11.0,17.2,18.4):
        _win(s,(u,-7),(0,-1),1.1,1.25,3.75,cols=2,rows=2)
    # many dormers in the steep lower gambrel slope, both elevations
    for u in (5.0,8.8,11.8,14.8,17.8):
        _dormer(s,u,-7.35,"S",5.7,w=1.35,h=1.95,depth=1.7)
        _dormer(s,u,0.85,"N",5.7,w=1.35,h=1.95,depth=1.7)
    # gambrel end windows (east gable + documented west-end arrangement)
    for v in (-5,-3.25,-1.5):
        _win(s,(19.3,v),(1,0),0.95,5.4,7.8,cols=2,rows=2)
    _win(s,(19.3,-3.25),(1,0),0.85,8.6,10.2,cols=2,rows=2)
    for v in (-5,-1.5):
        _win(s,(2.9,v),(-1,0),0.95,5.4,7.8,cols=2,rows=2)
    _win(s,(2.9,-3.25),(-1,0),0.85,8.6,10.2,cols=2,rows=2)
    # arched passage, low, separating house from stable
    s.walls(0,2.6,-6,1.2,0,3.0,mat="roof")
    _ashlar(s,(0,1.2),(2.6,1.2),(0,1),0,3.0,seed=9)
    _ashlar(s,(2.6,-6),(0,-6),(0,-1),0,3.0,seed=10)
    s.roof_gable(0,2.6,-6,1.2,3.0,4.1,axis="v")
    s.win(((0,1.2),(2.6,1.2)),0.5,1.4,0.25,2.75,"arch",mat="roof")
    s.win(((2.6,-6),(0,-6)),0.5,1.4,0.25,2.75,"arch",mat="roof")
    # stable: subordinate -- low eave/ridge, shingle walls, ashlar foot
    s.walls(-25.5,0,-7.5,3.8,0,3.2)
    _ashlar(s,(-25.5,-7.5),(0,-7.5),(0,-1),0,0.65,seed=11)
    _ashlar(s,(0,3.8),(-25.5,3.8),(0,1),0,0.65,seed=12)
    s.roof_gable(-25.5,0,-7.5,3.8,3.2,5.4,axis="u")
    _slope_bands(s,-25.8,0.3,[(-7.8,3.2),(-1.85,5.4),(4.1,3.2)],step=0.6,mat="wall")
    for u in (-22,-17,-12,-7,-2):
        _win(s,(u,3.8),(0,1),1.0,1.15,2.75,cols=2,rows=2)
        _win(s,(u,-7.5),(0,-1),1.0,1.15,2.75,cols=2,rows=2)
    s.win(((-25.5,3.8),(-25.5,-7.5)),0.5,2.1,0.25,3.0,"arch",mat="roof")
    _door(s,(-14.5,-7.5),(0,-1),1.9,0.25,2.85,double=True)
    _chim(s,10,-3.25,9.5,12.8,w=1.05); _chim(s,16,-3.25,9.5,12.8,w=1.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main gambrel ridge 11.6 m overspreading west porch / stable ridge 5.4 m subordinate, from documented 2.5-storey house vs lower stable; Overture height 4.6 m rejected as partial.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=7,
                    texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
