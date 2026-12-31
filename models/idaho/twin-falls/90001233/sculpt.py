#!/usr/bin/env python3
"""Bickel School (90001233), 607 Second Ave. E., Twin Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). 1937-38 red-brick Colonial Revival school, V plan: diagonal NW primary facade across corner, two classroom wings parallel to streets, two stories (one-story auditorium inside V + library/gym projection), flat roof, main entry terra-cotta surround, Tuscan columns/pilasters, semicircular balcony, Palladian window above, pediment outline, two oculus windows, double-banked windows flanking, wings three sets of five windows each floor, end entrances with columns/balcony, rear auditorium five arched windows, belt course. Photos NW + SE.
MATCH: score 33.7 just under 34 but nearest 6.3m (assumptive, flagged); 2450m2 outline is merged V complex, model inset V prism.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: Rebuilt at documented scale inset from the merged outline: two distinct two-story classroom wings parallel to the streets, diagonal NW primary block, one-story auditorium inside the V and one-story library/gym projection at the east wing end; primary facade with terra-cotta entry, Tuscan columns/pilasters, semicircular balcony with iron rail, Palladian window, pediment outline and two oculi, double-banked flanking windows; three sets of five windows per floor on street facades, sets of five on inner-V facades, five arched auditorium windows; end entrances with columns/balconies; tall brick chimney. Merged outline remains footprintProblem too-big; massing does not fill it.
"""
import math, sys
from pathlib import Path
REF="90001233"; NAME='Bickel School'; GERS="d9c6b704-8a5c-44aa-9b5f-711a8e943501"
ANG=0; EAVE=8.2; TOTAL=12.2
MU0=-26; MU1=25; MV0=-46; MV1=40; W=MU1-MU0; D=MV1-MV0
WALL=[0.52,0.25,0.19,1]; ROOF=[0.31, 0.28, 0.26, 1]; ACCENT=[0.15,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-114.46224726,42.55205978666666)
FOOTPRINTS=[{'gersId': 'd9c6b704-8a5c-44aa-9b5f-711a8e943501', 'version': 2, 'outline': [[-114.4626188, 42.5519816], [-114.4620287, 42.5515663], [-114.4618871, 42.5516754], [-114.4620981, 42.5518239], [-114.4620827, 42.5518443], [-114.4623094, 42.5520121], [-114.4622906, 42.5520259], [-114.4622983, 42.55217], [-114.4623211, 42.5521859], [-114.462182, 42.5522937], [-114.4620897, 42.5522291], [-114.4620001, 42.5522986], [-114.4622647, 42.552484], [-114.4626188, 42.5522097], [-114.4626188, 42.5520963], [-114.4626188, 42.5519816]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, uv_transform, ModelSpec, write_model
_ring=FOOTPRINTS[0]['outline'][:-1]
assert abs(sum(q[0] for q in _ring)/len(_ring)-ANCHOR[0])<1e-9
assert abs(sum(q[1] for q in _ring)/len(_ring)-ANCHOR[1])<1e-9
PTS=[[(lon-ANCHOR[0])*111320*math.cos(math.radians(ANCHOR[1])),(lat-ANCHOR[1])*110540] for lon,lat in _ring]
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Plain seated openings: trim surround + dark sash + one sash bar.
    def op(seg,t,w,h0,h1,kind='rect',mat='accent',bars=1,vbars=0):
        (au,av),(bu,bv)=seg; cu,cv=au+(bu-au)*t,av+(bv-av)*t
        du,dv=bu-au,bv-av; L=(du*du+dv*dv)**.5 or 1; du,dv=du/L,dv/L
        nu,nv=dv,-du  # outward: right side of segment direction
        if kind=='disc': rows=[(.55,h0,h0+(h1-h0)*.28),(.92,h0+(h1-h0)*.28,h0+(h1-h0)*.72),(.55,h0+(h1-h0)*.72,h1)]
        elif kind in ('arch','gothic'):
            drop=w*(.30 if kind=='arch' else .55); rows=[(1.0,h0,h1-drop),(.72,h1-drop,h1-drop*.45),(.40,h1-drop*.45,h1)]
        else: rows=[(1.0,h0,h1)]
        if abs(du)>=abs(dv)*2.5 or abs(dv)>=abs(du)*2.5:
            horiz=abs(du)>=abs(dv)
            for fw,r0,r1 in rows:
                ww=w*fw
                for m,off,dep,pad in (('trim',.03,.16,.09),(mat,.06,.18,0)):
                    if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                    else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
            for i in range(1,bars+1):
                hm=h0+(h1-h0)*i/(bars+1)
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
            for i in range(1,vbars+1):
                f=i/(vbars+1)-0.5
                if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
        else:
            for m,off,pad in (('trim',.04,.10),(mat,.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    def segS(u0,u1,v): return ((u0,v),(u1,v))
    def segN(u0,u1,v): return ((u1,v),(u0,v))
    def segE(u,v0,v1): return ((u,v0),(u,v1))
    def segW(u,v0,v1): return ((u,v1),(u,v0))
    def at(seg,pos):  # t for absolute u (horiz seg) or v (vert seg)
        (au,av),(bu,bv)=seg
        return (pos-au)/(bu-au) if abs(bu-au)>=abs(bv-av) else (pos-av)/(bv-av)
    def win(seg,pos,w,h0,h1,kind='rect',mat='accent',bars=1,vbars=0): op(seg,at(seg,pos),w,h0,h1,kind,mat,bars,vbars)
    def wins(seg,poss,w,h0,h1,kind='rect',mat='accent',bars=1,vbars=0):
        for p in poss: win(seg,p,w,h0,h1,kind,mat,bars,vbars)


    NE=[(7,28),(23,20),(19,10),(3,18)]
    SW=[(-9,16),(-25,8),(-21,-2),(-5,6)]
    PR=[(-9,16),(7,28),(3,18),(-5,6)]
    for pts in (NE,SW,PR):
        s.prism(pts,0,8.2,mat='wall')
        s.prism(pts,8.2,8.62,mat='wall')
        cx=sum(p[0] for p in pts)/4; cy=sum(p[1] for p in pts)/4
        inset=[(cx+(p[0]-cx)*0.93,cy+(p[1]-cy)*0.93) for p in pts]
        s.prism(inset,8.28,8.40,mat='roof',cap='roof')
    s.walls(-6,8,-2,8,0,4.8)
    s.walls(-6,8,-2,8,4.8,5.18,sides='NESW')
    s.box(-5.6,7.6,-1.6,7.6,4.72,4.9,mat='roof')
    LIB=[(19,10),(25,7),(22,1),(16,4)]
    s.prism(LIB,0,4.8,mat='wall'); s.prism(LIB,4.8,5.15,mat='wall')
    s.prism([(20.2,8.6),(23.9,6.7),(21.7,2.4),(18,4.3)],4.75,4.88,mat='roof',cap='roof')
    s.box(-19.2,-17.9,4.6,5.9,8.0,12.05,mat='wall')
    s.box(-19.38,-17.72,4.42,6.08,12.05,12.2,mat='trim')
    F=((7,28),(-9,16))
    win(F,0.5,3.1,0.1,4.0,kind='arch',mat='trim',bars=0)
    win(F,0.5,1.95,0.2,3.35,vbars=1,bars=0)
    for u,v in ((-2.94,21.92),(0.62,23.84)): s.column(u,v,0.2,3.6,0.17)
    for u,v in ((-2.76,20.68),(0.76,23.32)):
        s.box(u-0.22,u+0.22,v-0.22,v+0.22,0.2,3.6,mat='trim')
    s.cyl(-1.42,22.56,1.95,3.6,3.85,mat='trim',seg=18)
    railpts=[]
    for i in range(9):
        a=math.radians(150-i*15)
        railpts.append((-1.42+1.85*math.cos(a),22.56+1.85*math.sin(a)))
    for u,v in railpts: s.column(u,v,3.85,4.7,0.035,mat='accent')
    for i in range(len(railpts)-1): s.rail((railpts[i],railpts[i+1]),4.62,4.72,n=2)
    win(F,0.5,3.0,4.55,7.85,kind='arch',mat='trim',bars=0)
    win(F,0.5,1.55,4.75,7.65,kind='arch',bars=0)
    op(F,0.415,0.68,4.75,6.95); op(F,0.585,0.68,4.75,6.95)
    for t in (0.20,0.80): op(F,t,0.95,5.95,6.9,kind='disc',bars=0)
    for t in (0.27,0.335,0.665,0.73):
        op(F,t,0.95,1.25,3.7); op(F,t,0.95,4.75,7.4)
    for t in (0.10,0.90): op(F,t,0.95,1.25,3.7)
    def strip3(p,q,h0,h1,mat='trim'):
        a=s.T(*p); b=s.T(*q)
        s.B.g.quad(mat,[a[0],h0,-a[1]],[b[0],h0,-b[1]],[b[0],h1,-b[1]],[a[0],h1,-a[1]])
    strip3((-4.1,17.9),(-1.6,23.3),7.72,7.92); strip3((-1.6,23.3),(1.3,24.9),7.72,7.92)
    s.B.strip(s.T(-9,16),s.T(7,28),4.08,4.38,'trim',0.08)
    s.B.strip(s.T(-9,16),s.T(7,28),7.68,7.95,'trim',0.08)
    for seg in (((23,20),(7,28)),((-9,16),(-25,8))):
        s.B.strip(s.T(*seg[0]),s.T(*seg[1]),4.08,4.38,'trim',0.08)
        s.B.strip(s.T(*seg[0]),s.T(*seg[1]),7.68,7.95,'trim',0.08)
        for c in (0.17,0.50,0.83):
            for dt in (-0.124,-0.062,0,0.062,0.124):
                op(seg,c+dt,0.72,1.25,3.7); op(seg,c+dt,0.72,4.75,7.4)
    for seg in (((3,18),(19,10)),((-21,-2),(-5,6))):
        for c in (0.45,0.80):
            for dt in (-0.124,-0.062,0,0.062,0.124):
                op(seg,c+dt,0.72,1.25,3.7); op(seg,c+dt,0.72,4.75,7.4)
        for dt in (-0.035,0,0.035):
            op(seg,0.10+dt,0.8,1.25,3.7); op(seg,0.10+dt,0.8,4.75,7.4)
    for seg,cu,cv in ((((19,10),(23,20)),22.2,15.6),(((-25,8),(-21,-2)),-24.2,3.6)):
        op(seg,0.5,2.6,0.1,3.9,kind='arch',mat='trim',bars=0)
        op(seg,0.5,1.85,0.2,3.3,vbars=1,bars=0)
        op(seg,0.5,1.05,4.75,7.3,kind='arch',bars=0)
        s.cyl(cu,cv,1.55,3.55,3.78,mat='trim',seg=14)
    A=segS(-6,8,-2)
    wins(A,[-4.4,-2.2,0,2.2,4.4],1.55,1.05,4.35,kind='arch',mat='trim',bars=0)
    wins(A,[-4.4,-2.2,0,2.2,4.4],1.2,1.15,4.05,bars=0)
    for t in (0.3,0.55,0.8): op(((22,1),(25,7)),t,0.95,1.25,3.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m/total 12.2m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
