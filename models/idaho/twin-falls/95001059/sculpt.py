#!/usr/bin/env python3
"""Twin Falls Milling and Elevator Company Warehouse (95001059), 516 Second St. S., Twin Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). 1914 brick warehouse 50x120ft, ~46ft high: basement + two floors + gable-roofed frame shed third story 25x25ft corrugated metal, NW rear second story stucco, slight-pitch gable obscured by stepped parapets NW/SE, concrete loading dock full SE wall, minimal fenestration, double doors 6.5ft (three SE, two SW, one NE, one NW) with five-light transoms, checkerboard corbelling/stepped courses, soldier-course lintels, brick pilaster bays. Photos SE/SW/NW; round tanks behind are separate.
MATCH: score 61.7, name-sim 1.00, dist 3.3m; 705.8m2 outline wider than documented 15.2m and notched by tanks, warehouse inset to documented width, tanks not modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 45.3deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: Third-story shed modelled as a distinct 25x25 ft frame/corrugated-metal story with its own gable, door and windows; slight-pitch main gable hidden behind stepped NW/SE parapets with coping; brick pilaster bays on all walls except rear, checkerboard corbelling and stepped courses at the wall head, soldier-course and heavy concrete lintels; plain double doors with five-light transoms at documented counts; brick deepened from salmon-orange; tanks excluded. Outline wider/notched by tanks remains footprintProblem too-big; warehouse inset to documented 50x120 ft.
"""
import math, sys
from pathlib import Path
REF="95001059"; NAME='Twin Falls Milling and Elevator Company Warehouse'; GERS="692737a6-8df3-4cf6-9e44-ba516ede6c58"
ANG=45.3; EAVE=10.6; TOTAL=14.6
MU0=-17.6; MU1=20; MV0=-12.6; MV1=8; W=MU1-MU0; D=MV1-MV0
WALL=[0.52,0.30,0.22,1]; ROOF=[0.45,0.44,0.42,1]; ACCENT=[0.15,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-114.472962075,42.5520962875)
FOOTPRINTS=[{'gersId': '692737a6-8df3-4cf6-9e44-ba516ede6c58', 'version': 2, 'outline': [[-114.4726815, 42.5521446], [-114.4728124, 42.5522395], [-114.4728815, 42.5521877], [-114.4729299, 42.5522228], [-114.4731534, 42.5520554], [-114.4731031, 42.552019], [-114.4731319, 42.5519974], [-114.4730029, 42.5519039], [-114.4726815, 42.5521446]]}]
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


    s.walls(-17.5,19.1,-12.4,2.8,0,10.6)
    s.roof_gable(-17.5,19.1,-12.4,2.8,10.6,11.75,axis='u',over=0.18,mat='accent')
    for u0,u1,h in ((-17.5,-9,11.85),(-9,3,12.55),(3,11,11.85),(11,19.1,12.25)):
        s.box(u0,u1,-12.68,-12.22,10.6,h,mat='wall')
        s.box(u0-0.05,u1+0.05,-12.74,-12.16,h,h+0.15,mat='trim')
        s.box(u0,u1,2.52,2.98,10.6,h-0.45,mat='wall')
        s.box(u0-0.05,u1+0.05,2.46,3.04,h-0.45,h-0.30,mat='trim')
    s.walls(-3.8,3.8,-8.6,-1.0,10.35,13.55,mat='roof')
    s.roof_gable(-3.8,3.8,-8.6,-1.0,13.55,14.6,axis='u',over=0.28,mat='roof',gable='roof')
    for u in [x*0.95 for x in range(-4,5)]:
        s.box(u-0.07,u+0.07,-8.72,-8.58,10.4,13.5,mat='accent')
    win(segS(-3.8,3.8,-8.6),0,1.5,10.75,13.15,vbars=1,bars=0)
    wins(segS(-3.8,3.8,-8.6),[-2.5,2.5],0.95,11.4,13.0,bars=1)
    wins(segE(3.8,-8.6,-1.0),[-6.8,-2.8],0.95,11.4,13.0,bars=1)
    wins(segW(-3.8,-8.6,-1.0),[-6.8,-2.8],0.95,11.4,13.0,bars=1)
    s.box(-17.5,19.1,-14.25,-12.4,0,1.12,mat='roof')
    s.box(-17.5,19.1,-14.32,-14.18,1.12,1.28,mat='trim')
    F=segS(-17.5,19.1,-12.4)
    for u in (-11,0.8,12.5):
        win(F,u,2.0,1.12,4.15,vbars=1,bars=0,mat='roof')
        win(F,u,2.0,4.28,4.92,vbars=4,bars=0)
        s.box(u-1.25,u+1.25,-12.62,-12.34,5.02,5.42,mat='trim')
    wins(F,[-14.5,-5.5,6.5,16],1.05,6.7,8.9,bars=1)
    wins(F,[-5.5,6.5],1.05,2.3,4.4,bars=1)
    for seg in (segW(-17.5,-12.4,2.8),segE(19.1,-12.4,2.8)):
        win(seg,-4.8,2.0,0.15,3.35,vbars=1,bars=0,mat='roof')
        win(seg,-4.8,2.0,3.48,4.1,vbars=4,bars=0)
        wins(seg,[-9.5,0.5],1.05,6.7,8.9,bars=1)
    win(segW(-17.5,-12.4,2.8),1.2,2.0,0.15,3.35,vbars=1,bars=0,mat='roof')
    win(segW(-17.5,-12.4,2.8),1.2,2.0,3.48,4.1,vbars=4,bars=0)
    R=segN(-17.5,19.1,2.8)
    win(R,-6,2.0,0.15,3.35,vbars=1,bars=0,mat='roof')
    win(R,-6,2.0,3.48,4.1,vbars=4,bars=0)
    for u in (-17.5,-11,-4.5,2,8.5,15,19.1):
        s.box(u-0.42,u+0.42,-12.74,-12.34,0,10.6,mat='wall')
    for v in (-12.4,-6,-0.5,2.8):
        s.box(-17.84,-17.44,v-0.42,v+0.42,0,10.6,mat='wall')
        s.box(18.74,19.14,v-0.42,v+0.42,0,10.6,mat='wall')
    for i,u in enumerate([x*1.55-16.7 for x in range(23)]):
        off=0.16 if i%2 else 0.05
        s.box(u-0.55,u+0.55,-12.4-off-0.14,-12.4-off+0.14,9.85,10.35,mat='wall')
    s.band(-17.5,19.1,-12.4,2.8,9.45,9.72,mat='wall',off=0.10)
    s.band(-17.5,19.1,-12.4,2.8,10.35,10.6,mat='wall',off=0.14)
    s.box(-17.5,19.1,2.80,2.96,5.6,10.6,mat='roof')
    wins(R,[-13,2,13],1.05,6.7,8.9,bars=1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.6m/total 14.6m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=WALL
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
