#!/usr/bin/env python3
"""Foskett, Dr. Wilson, Home and Drugstore (05000337), West side of River Rd., White Bird, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-12). Joined buildings facing east: south one-story drugstore ~20x40ft, storefront double door centred between two sets of three fixed window panels over diagonal-strip panels, square window over doors boarded, four knee-brace canopy (shake over slats), false front over canopy, corrugated metal over shake pitched roof; north house recessed, 1.5-story 16x14ft main + 12x16ft one-story lean-to north, wrap porch hipped roof turned posts, paired 1/1 sash south of door and in front gable, vent in peak, L-shaped rear addition/woodshed west, brick chimneys at both peaks, weathered wood siding traces of trim paint. Photos west/SW/NW.
MATCH: nearest 7.6m <=25m assumptive flagged (score 32.4); 246.3m2 outline covers joined house+drugstore, both modelled in outline extents.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence. Plain dark sash
openings (seated boxes, no X/star muntins), documented counts only.Stage-5 fix: Boarded square window over drugstore doors enlarged; diagonal-strip panels below storefront windows and four knee-brace canopy supports added; turned porch posts, paired 1/1 sash south of house door and in gable with peak vent; brick chimneys at both peaks; rear/north/west documented square windows and woodshed gable opening filled. Stage-6 fix: canopy knee braces rebuilt as chunky stepped diagonal braces (wall-low to sloped canopy edge, no facade lines/floating posts); weathered walls lightened [0.72,0.63,0.52] with white baseColorFactor over texture (no double-darkening), plain sash accent, chimneys grey-brown.
"""
import math, sys
from pathlib import Path
REF="05000337"; NAME='Foskett, Dr. Wilson, Home and Drugstore'; GERS="ae942eaf-50b5-4952-9b4c-ff6193489849"
ANG=0; EAVE=4.4; TOTAL=8.8
MU0=-10.9; MU1=7.3; MV0=-8.9; MV1=14.2; W=MU1-MU0; D=MV1-MV0
WALL=[0.72,0.63,0.52,1]; ROOF=[0.50,0.49,0.47,1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-116.30094604444444,45.762004822222224)
FOOTPRINTS=[{'gersId': 'ae942eaf-50b5-4952-9b4c-ff6193489849', 'version': 2, 'outline': [[-116.300852, 45.7620959], [-116.3009885, 45.7621331], [-116.3010862, 45.7619586], [-116.3010337, 45.7619443], [-116.3009596, 45.7619241], [-116.3009383, 45.761962], [-116.3009046, 45.7619602], [-116.3008656, 45.7620298], [-116.3008859, 45.7620354], [-116.300852, 45.7620959]]}]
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


    s.walls(-6.5,5.8,-8.6,2.6,0.4,4.4)
    s.roof_gable(-6.5,5.8,-8.6,2.6,4.4,6.6,axis='u',over=0.35)
    s.box(5.45,5.98,-8.6,2.6,4.4,7.55,mat='wall')
    s.box(5.35,6.08,-8.75,2.75,7.55,7.82,mat='trim')
    s.walls(-4.6,2.8,2.6,9.6,0.4,4.2)
    s.roof_gable(-4.6,2.8,2.6,9.6,4.2,7.8,axis='u',over=0.4)
    s.walls(-4.6,1.6,9.6,14.0,0.4,3.2)
    s.roof_shed_v(-4.6,1.6,9.6,14.0,4.05,3.2,over=0.3)
    s.walls(2.8,4.6,2.6,12.6,0.4,0.88,sides='SEN')
    s.roof_hip(2.4,4.9,2.2,13.0,3.38,4.08,1.1,over=0.2)
    s.walls(-9.8,-4.6,4.5,11.5,0.4,3.6)
    s.roof_gable(-9.8,-4.6,4.5,11.5,3.6,6.2,axis='u',over=0.3)
    F=segE(5.8,-8.6,2.6)
    win(F,-3.0,1.95,0.4,3.2,vbars=1,bars=0)
    win(F,-3.0,1.55,3.55,5.1,mat='roof',bars=0)
    wins(F,[-7.3,-6.15,-5.0,-1.0,0.15,1.3],0.98,1.42,3.3,bars=0)
    for v in (-6.15,0.15):
        for i in range(5):
            s.box(5.82,5.96,v-1.55+i*0.62,v-1.15+i*0.62,0.48,1.32,mat='roof')
    s.roof_shed_u(5.8,8.05,-8.85,2.85,3.95,3.55,over=0.12)
    for v in (-7.8,-4.6,-1.4,1.8):
        for i in range(5):  # chunky stepped knee brace, wall-low to canopy edge
            u0=5.85+i*0.42; h0=1.75+i*0.36
            s.box(u0,u0+0.52,v-0.11,v+0.11,h0,h0+0.34,mat='trim')
        s.box(5.78,6.02,v-0.13,v+0.13,1.45,2.05,mat='trim')
    H=segE(2.8,2.6,9.6)
    win(H,7.6,1.12,0.88,3.2,vbars=1,bars=0)
    wins(H,[4.25,5.45],0.92,1.4,3.3,bars=1)
    wins(H,[5.15,6.35],0.92,4.65,6.5,bars=1)
    win(H,5.75,0.62,6.75,7.45,kind='disc',bars=0)
    for v in (3.0,6.0,9.2,12.3):
        s.cyl(4.42,v,0.13,0.88,1.7,mat='trim',seg=10)
        s.cyl(4.42,v,0.09,1.7,2.55,mat='trim',seg=10)
        s.cyl(4.42,v,0.14,2.55,3.38,mat='trim',seg=10)
    wins(segE(1.6,9.6,14.0),[11.2,13.0],0.88,1.4,2.8,bars=1)
    wins(segS(-6.5,5.8,-8.6),[-3.5,0.5],1.0,1.6,3.3,bars=1)
    wins(segN(-4.6,1.6,14.0),[-3.2,-0.4],0.92,1.4,2.8,bars=1)
    wins(segW(-9.8,4.5,11.5),[6.2,8.0,9.8],0.92,1.55,3.0,bars=1)
    win(segW(-9.8,4.5,11.5),8.0,0.85,4.35,5.45,bars=0)
    wins(segW(-6.5,-8.6,2.6),[-5.5,0],0.92,1.6,3.3,bars=1)
    s.box(-0.95,-0.25,-3.35,-2.65,5.7,7.45,mat='roof')
    s.box(-1.07,-0.13,-3.47,-2.53,7.45,7.62,mat='trim')
    s.box(-1.55,-0.85,5.75,6.45,6.9,8.62,mat='roof')
    s.box(-1.67,-0.73,5.63,6.57,8.62,8.8,mat='trim')
    s.band(-6.5,5.8,-8.6,2.6,0,0.45,mat='roof',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/total 8.8m from nomination stories/dimensions and photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]  # texture carries WALL; white factor avoids texture x factor double-darkening
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
