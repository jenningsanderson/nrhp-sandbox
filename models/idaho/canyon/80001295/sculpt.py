#!/usr/bin/env python3
"""Little, Thomas K., House (80001295), 703 E. Belmont St., Caldwell, Idaho.
Evidence (Section 7 read, Photos viewed): 1.5-story balloon-frame clapboard on lava-rock foundation, shingled roof four gables + offcenter hipped section, two transomed entrances either side of three-sided bay on southwest facade, gable above bay with fishscale shingles + small double-hung sash, side gables Queen Anne decoration, rear Palladian window, circular leaded window southeast, tripartite window, dining bay, large corbelled chimney, bungaloid front porch battered pillars. Photo view from west.
MATCH: nearest footprint dist6.9m score33.1 area214m2 rectangle 20.2x10.6m at 703 E Belmont; rejected NW neighbor 29.9m. Long axis NE-SW = depth, SW short facade + long SE side as photographed.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -45deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001295"; NAME='Little, Thomas K., House'; GERS="114e45a0-514f-4950-b6fd-069d1fdedfbc"
ANG=-45; EAVE=4.3; TOTAL=7.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.28, 0.24, 0.2, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="wood"
CENTER=(0, 0)
ANCHOR=(-116.685480650,43.668839400)
FOOTPRINTS=[
 {'gersId': '114e45a0-514f-4950-b6fd-069d1fdedfbc', 'version': 2, 'outline': [[-116.6853465, 43.6688729], [-116.685443, 43.6689384], [-116.6856148, 43.6688059], [-116.6855183, 43.6687404], [-116.6853465, 43.6688729]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000065fb90b7dc2b5dc020578fa09dd545406b11514cde2b5dc0f08403c69fd54540d4e9e51ce12b5dc099ef856e9bd54540cfd32588df2b5dc0c9c1114999d5454065fb90b7dc2b5dc020578fa09dd54540",-116.685480650,43.668839400)
T,_th=uv_transform(ANG)
def pediment(s,u0,u1,v,h0,h1):
    s.B.g.triangle("wall",P(s.T(u0,v),h0),P(s.T(u1,v),h0),P(s.T((u0+u1)/2,v),h1))
def new_sculptor():
    s=UVSculptor(PTS,T,_th)
    _CU,_CV=CENTER
    def _plain(seg,t,w,h0,h1,kind='rect',bars=0):
        # Plain sash helper: seated dark glazing + trim surround, outward
        # from the model centre (not merged-envelope centroid). No fan
        # triangulation; bars only where the caller documents them.
        (au,av),(bu,bv)=seg; cu,cv=au+(bu-au)*t,av+(bv-av)*t
        du,dv=bu-au,bv-av; L=(du*du+dv*dv)**.5 or 1; du,dv=du/L,dv/L
        nu,nv=-dv,du
        if (cu-_CU)*nu+(cv-_CV)*nv<0: nu,nv=-nu,-nv
        if kind=='disc': rows=[(w_,h0+(h1-h0)*i/9,h0+(h1-h0)*(i+1)/9) for i,w_ in enumerate((.44,.71,.87,.97,1.0,.97,.87,.71,.44))]  # 9-row round oculus, not plus
        elif kind in ('arch','gothic'):
            drop=w*(.30 if kind=='arch' else .55); rows=[(1.0,h0,h1-drop),(.72,h1-drop,h1-drop*.45),(.40,h1-drop*.45,h1)]
        else: rows=[(1.0,h0,h1)]
        if abs(du)>=abs(dv)*2.5 or abs(dv)>=abs(du)*2.5:
            horiz=abs(du)>=abs(dv)
            for fw,r0,r1 in rows:
                ww=w*fw
                for m,off,dep,pad in (('trim',.03,.16,.09),('accent',.06,.18,0)):
                    if horiz: s.box(cu-ww/2-pad,cu+ww/2+pad,cv+nv*off-dep/2,cv+nv*off+dep/2,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
                    else: s.box(cu+nu*off-dep/2,cu+nu*off+dep/2,cv-ww/2-pad,cv+ww/2+pad,r0-(pad if fw==1 else 0),r1+(pad if fw==rows[-1][0] and kind=='rect' else 0),mat=m)
            if bars>=1 and kind!='disc':
                hm=h0+(h1-h0)*.58
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
            if bars>=2 and kind!='disc':
                for f in (-1/6,1/6):
                    if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                    else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
        else:
            for m,off,pad in (('trim',.04,.10),('accent',.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    s.win=_plain
    return s
def build_massing(s):
    s.walls(-5.3,5.3,-10,10,0,EAVE)
    # Four gables, staggered (no symmetric cross/star): main longitudinal
    # ridge, tall SW front gable over the bay, SE and NW side gables offset
    # along the depth, lower rear gable; small off-centre hip cap between.
    # Lowered roof mass (stage 6): 1.5-story walls to 4.3 m eave, central
    # off-centre hip (documented) instead of a full-length steep gable slab,
    # four gables lower/narrower so walls and porch read.
    s.roof_hip(-5.3,5.3,-6.5,6.5,EAVE,6.6,3.5,over=0.35)               # central hipped section
    s.roof_gable(-3.4,3.4,-10.3,-3.5,EAVE+0.1,TOTAL,axis='v',over=0.3) # SW front gable
    s.roof_gable(0.5,5.6,1.5,7.5,EAVE+0.05,6.1,axis='u',over=0.3)      # SE side gable
    s.roof_gable(-5.6,-0.5,-6.5,-0.5,EAVE+0.05,6.1,axis='u',over=0.3)  # NW side gable
    s.roof_gable(-3.0,3.0,5.5,10.2,EAVE+0.05,6.6,axis='v',over=0.3)    # rear gable
    s.prism([(-2.2,-10),(2.2,-10),(1.4,-11.6),(-1.4,-11.6)],0,3.0,mat='wall',cap='roof')  # 3-sided SW bay
    # Full bungaloid porch flanking the bay, open on battered pillars.
    s.box(-5.6,-2.0,-12.1,-9.8,2.9,3.25,mat='roof'); s.box(2.0,5.6,-12.1,-9.8,2.9,3.25,mat='roof')
    # Wrap leg (stage 6): bungaloid porch continues along the SE side as in
    # the photo -- deck, low roof, shingled lower wall, battered pillars.
    s.box(5.2,7.1,-12.1,2.1,2.85,3.18,mat='roof')                      # side porch roof
    s.box(5.3,7.0,-12.0,2.0,0,0.28,mat='trim')                         # side porch deck
    s.box(6.72,6.95,-12.0,2.0,0.28,1.05,mat='roof')                    # shingled lower porch wall
    s.box(-5.5,-2.2,-12.0,-11.78,0.28,1.05,mat='roof'); s.box(2.2,5.5,-12.0,-11.78,0.28,1.05,mat='roof')
    s.box(-5.5,5.5,-12.0,-9.9,0,0.28,mat='trim')                       # porch deck
    s.box(-5.3,5.3,-10,10,0,0.55,mat='roof')                           # lava-rock foundation
def build_openings(s):
    F=((-5.3,-10),(5.3,-10))
    s.win(F,0.16,1.0,0.55,2.7,'door'); s.win(F,0.86,1.0,0.55,2.7,'door')
    s.win(((-1.4,-11.6),(1.4,-11.6)),0.5,1.5,1.0,2.7,'rect',bars=1)
    s.win(F,0.5,0.85,4.6,5.9,'rect',bars=1)
    SE=((5.3,-10),(5.3,10))
    s.win(SE,0.18,0.9,1.5,2.4,'disc'); s.win(SE,0.38,1.9,1.1,2.8,'rect',bars=2); s.win(SE,0.72,1.6,1.0,2.7,'rect',bars=1)
    NW=((-5.3,10),(-5.3,-10))
    for t in (0.3,0.6): s.win(NW,t,1.1,1.1,2.8,'rect',bars=1)
    s.win(NW,0.45,0.85,4.4,5.6,'rect',bars=1)
    # Rear Palladian: tall central arch flanked by narrow sashes.
    B=((5.3,10),(-5.3,10)); s.win(B,0.5,1.15,3.4,5.6,'arch',bars=1)
    for t in (0.36,0.64): s.win(B,t,0.75,3.6,5.0,'rect',bars=1)
    # Fishscale panel in the SW gable, behind its small sash.
    s.B.g.triangle('trim',P(s.T(-2.5,-10.08),4.45),P(s.T(2.5,-10.08),4.45),P(s.T(0,-10.08),6.45))
def build_refinement(s):
    s.chimney(0.6,1.5,5.0,TOTAL+0.35,w=1.1)
    for u in (-5.0,-2.7,2.7,5.0):  # battered pillars: wide base, narrower top
        s.box(u-0.34,u+0.34,-11.75,-11.05,0.28,1.5,mat='trim')
        s.box(u-0.24,u+0.24,-11.68,-11.12,1.5,2.9,mat='trim')
    for v in (-11.0,-8.0,-5.0,-2.0,1.0):  # wrap-leg pillars on the SE side
        s.box(6.35,7.0,v-0.34,v+0.34,0.28,1.5,mat='trim')
        s.box(6.43,6.92,v-0.24,v+0.24,1.5,2.88,mat='trim')
    s.band(-5.3,5.3,-10,10,3.85,4.12,mat='trim',off=0.09)
    s.steps(((-5.3,-10),(5.3,-10)),0.16,w=1.6,top=0.55,n=3)
def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 7.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate")
    import json as _j; _p=HERE/"candidate.gltf"; _d=_j.loads(_p.read_text())
    for _m in _d["materials"]:
        if _m["name"]=="wall": _m["pbrMetallicRoughness"]["baseColorFactor"]=[1,1,1,1]  # texture already carries WALL colour; factor=WALL would square/darken it
    _p.write_text(_j.dumps(_d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
