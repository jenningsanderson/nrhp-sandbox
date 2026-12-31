#!/usr/bin/env python3
"""American Women's League Chapter House (86002158), 217 N. Main St., Peck, Idaho.
Evidence read/viewed: 1909 one-story frame/stucco Prairie chapter house facing southwest on Main St, cruciform plan of two cross-gabled blocks, outset entry + flanking wings = seven-bay front, central door, three 6/6 sash either side, clapboard below sills / stucco above, corrugated metal gable roof, deep overhanging eaves, squat chimney NW wall with diagonal brick, AWL bas-relief in front gable. Photo confirms low horizontal front, dark lower band, central gable.
MATCH: ASSUMPTIVE nearest<=25m: chosen 3014a863 v4 score20.9 dist19.1m area131m2 cruciform outline; centroid matches published coordinates for the chapter house. Rejected 85a25f4d (72m2 plain rectangle 19.2m) as too small/undifferentiated for seven-bay cruciform plan, and 398c0d94 (31.5m) as farther neighbor.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 22.8deg, W=12.4m D=14.1m center offset CU=0 CV=0. Front = -u face; wings along v, entry block outset -u, cross gables shallow.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002158"; NAME="American Women's League Chapter House"; GERS="3014a863-861a-49a5-9d57-02d658e24b2a"
ANG=22.8; EAVE=3.3; TOTAL=5.1; W=12.4; D=14.1; CU=0; CV=0
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.3, 0.32, 0.3, 1]; ACCENT=[0.25, 0.22, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-116.422123675,46.475050817)
FOOTPRINTS=[
 {'gersId': '3014a863-861a-49a5-9d57-02d658e24b2a', 'version': 4, 'outline': [[-116.4221471, 46.4750092], [-116.4221288, 46.4749794], [-116.4220424, 46.4750046], [-116.4220675, 46.4750454], [-116.4220379, 46.475054], [-116.4220649, 46.4750978], [-116.422099, 46.4750879], [-116.4221192, 46.4751208], [-116.4222025, 46.4750965], [-116.4221813, 46.475062], [-116.4222131, 46.4750527], [-116.4221804, 46.4749995], [-116.4221471, 46.4750092]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000007b264575041b5dc04aa6f919cd3c4740c8ac8328041b5dc009a3fe1fcc3c47409f6120be021b5dc08b3963f3cc3c4740164d6727031b5dc0c08ea449ce3c47400b8b40ab021b5dc0c0eac891ce3c474087927f1c031b5dc066b33401d03c4740282b86ab031b5dc0d79c28aecf3c4740e0c03f00041b5dc01ed324c2d03c47408672a25d051b5dc0d7f84cf6cf3c4740e61eb704051b5dc043c9e4d4ce3c4740561c188a051b5dc03130e186ce3c4740c8c0f000051b5dc0e50e9bc8cc3c47407b264575041b5dc04aa6f919cd3c4740",-116.422123675,46.475050817)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 plain seated openings: dark sash boxes + trim surround, one
    # sash bar, outward from the historic block centre (not footprint
    # centroid, which flipped inset/offset faces and floated slabs).
    _CU,_CV=CU,CV
    def _plain(seg,t,w,h0,h1,kind='rect',mat=None):
        (au,av),(bu,bv)=seg; cu,cv=au+(bu-au)*t,av+(bv-av)*t
        du,dv=bu-au,bv-av; L=(du*du+dv*dv)**.5 or 1; du,dv=du/L,dv/L
        nu,nv=-dv,du
        if (cu-_CU)*nu+(cv-_CV)*nv<0: nu,nv=-nu,-nv
        if kind=='disc': rows=[(.55,h0,h0+(h1-h0)*.28),(.92,h0+(h1-h0)*.28,h0+(h1-h0)*.72),(.55,h0+(h1-h0)*.72,h1)]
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
            if kind!='disc':
                hm=h0+(h1-h0)*.58
                if horiz: s.box(cu-w/2,cu+w/2,cv+nv*.08-.10,cv+nv*.08+.10,hm-.035,hm+.035,mat='trim')
                else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv-w/2,cv+w/2,hm-.035,hm+.035,mat='trim')
                if w>1.45:
                    for f in (-1/6,1/6):
                        if horiz: s.box(cu+w*f-.035,cu+w*f+.035,cv+nv*.08-.10,cv+nv*.08+.10,h0,h1,mat='trim')
                        else: s.box(cu+nu*.08-.10,cu+nu*.08+.10,cv+w*f-.035,cv+w*f+.035,h0,h1,mat='trim')
        else:  # diagonal facet: solid plain quads, trim behind
            for m,off,pad in (('trim',.04,.10),('accent',.085,0)):
                pts=[]
                for f,hh in ((-0.5,h0-pad),(0.5,h0-pad),(0.5,h1+pad),(-0.5,h1+pad)):
                    x,y=s.T(cu+du*f*(w+2*pad)+nu*off,cv+dv*f*(w+2*pad)+nv*off); pts.append([x,hh,-y])
                s.B.g.quad(m,*pts)
    s.win=_plain
    s.walls(CU-3.4,CU+4.6,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-3.4,CU+4.6,CV-D2,CV+D2,EAVE,TOTAL-0.95,axis='v',over=0.5)  # stage-5: lower wing roofs so entry gable + seven bays read
    s.walls(CU-W2,CU-1.2,CV-3.1,CV+3.1,0,EAVE+0.25)
    s.roof_gable(CU-W2,CU-1.2,CV-3.1,CV+3.1,EAVE+0.25,TOTAL,axis='u',over=0.5)
    F=((CU-W2,CV-3.1),(CU-W2,CV+3.1)); s.win(F,0.5,1.15,0.15,2.55,'door')
    for t in (0.2,0.8): s.win(F,t,1.05,0.9,2.7)
    for vv in (-5.6,-3.9,3.9,5.6):
     s.win(((CU-3.4,CV+vv-0.8),(CU-3.4,CV+vv+0.8)),0.5,1.05,0.9,2.7)
    for t in (0.25,0.5,0.75): s.win(FE,t,0.95,0.95,2.6)
    s.band(CU-3.4,CU+4.6,CV-D2,CV+D2,0.05,0.95,mat='accent',off=0.05)
    s.band(CU-W2,CU-1.2,CV-3.1,CV+3.1,0.05,0.95,mat='accent',off=0.05)
    s.chimney(CU+1.5,CV+5.4,3.4,5.6,1.05,mat='wall')
    s.win(((CU-W2,CV-1.0),(CU-W2,CV+1.0)),0.5,0.85,3.75,4.45,'disc')
    s.steps(((CU-W2,CV-1.0),(CU-W2,CV+1.0)),0.5,w=1.8,top=0.35,n=2)
    # stage-5: trim pilasters + eave band articulate all seven front bays
    for vv in (-6.45,-4.75,-3.05,3.05,4.75,6.45): s.box(CU-3.55,CU-3.32,vv-0.11,vv+0.11,0.9,EAVE,mat='trim')
    for vv in (-3.05,-1.55,1.55,3.05): s.box(CU-W2-0.15,CU-W2+0.08,vv-0.11,vv+0.11,0.9,EAVE+0.25,mat='trim')
    s.box(CU-3.62,CU-3.3,CV-D2,CV+D2,EAVE-0.28,EAVE,mat='trim')
    s.box(CU-W2-0.22,CU-W2+0.05,CV-3.1,CV+3.1,EAVE-0.03,EAVE+0.25,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
