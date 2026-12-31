#!/usr/bin/env python3
"""Clark House (78001070), On Hayden Lake, Clarksville, Idaho.
Evidence (Section 7 read, Photos viewed): two-story reinforced concrete American Colonial residence, main gable-roofed section six bays central double door, two hipped wings rear corners 45deg three bays, pergolaed porch left, 9/9 sash, second shutters, three steep gabled dormers slate roof, Palladian-like round-arched windows either end second hallway. Photo from north front, dormers/chimneys/wing/pergola.
MATCH: candidate dist5.2m complex 607m2 outline; main+wings inset, south-east merged fabric demoted; no name on outline
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001070"; NAME='Clark House'; GERS="99e25efc-84b8-4202-87ba-348add910e5d"
ANG=0; EAVE=6.6; TOTAL=9.8
WALL=[0.83, 0.82, 0.79, 1]; ROOF=[0.29, 0.33, 0.39, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
CENTER=(0, 2)
ANCHOR=(-116.726136764,47.756195668)
FOOTPRINTS=[
 {'gersId': '99e25efc-84b8-4202-87ba-348add910e5d', 'version': 4, 'outline': [[-116.7260921, 47.7561232], [-116.7260966, 47.7561167], [-116.7261013, 47.7560733], [-116.7260258, 47.7560696], [-116.7260122, 47.7560653], [-116.7259443, 47.756062], [-116.725932, 47.7561759], [-116.7258911, 47.7562346], [-116.7259271, 47.7562459], [-116.7259241, 47.7562738], [-116.7261583, 47.7563476], [-116.7262099, 47.7562736], [-116.726202, 47.7562712], [-116.7264122, 47.7562815], [-116.7264463, 47.7562922], [-116.7264989, 47.7562168], [-116.7263295, 47.7561635], [-116.7263001, 47.7562057], [-116.7261912, 47.7562003], [-116.726165, 47.7562379], [-116.7260617, 47.7562053], [-116.7260871, 47.7561688], [-116.7260921, 47.7561232]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001700000093d8ff4a782e5dc099df1fa5c8e0474028afdf5d782e5dc0cf3a996ec8e0474051459671782e5dc07c708802c7e0474058c3ea34772e5dc0f9bf7ee3c6e04740cfdfdffb762e5dc0fa916cbfc6e04740edcd14df752e5dc0cadfbda3c6e04740acc77dab752e5dc0fe42345fcae0474047bdf1ff742e5dc0448d9d4bcce04740ee71f096752e5dc0f71d68aacce0474035385b8a752e5dc02ce97294cde04740038ea960792e5dc03c3487ffcfe0474003a216397a2e5dc0026ac592cde047408c12f4177a2e5dc00e74a37ecde04740969a98897d2e5dc0f0880ad5cde0474037339f187e2e5dc0259ccc2ecee047401e053ef57e2e5dc0c7574cb6cbe04740af27ba2e7c2e5dc0e6762ff7c9e0474038256ab37b2e5dc03f462f59cbe0474027a9a7ea792e5dc0dadce22bcbe04740fd9fc37c792e5dc0743f4c67cce0474034187ecb772e5dc0eb47d455cbe047400a230736782e5dc0b620a523cae0474093d8ff4a782e5dc099df1fa5c8e04740",-116.726136764,47.756195668)
T,_th=uv_transform(ANG)
def pediment(s,u0,u1,v,h0,h1,mat='wall'):
    s.B.g.triangle(mat,P(s.T(u0,v),h0),P(s.T(u1,v),h0),P(s.T((u0+u1)/2,v),h1))
def pediment_u(s,u,v0,v1,h0,h1,mat='wall'):
    s.B.g.triangle(mat,P(s.T(u,v0),h0),P(s.T(u,v1),h0),P(s.T(u,(v0+v1)/2),h1))
def cross_(s,u,v,h,scale=1.0):
    s.box(u-0.09*scale,u+0.09*scale,v-0.09*scale,v+0.09*scale,h,h+1.5*scale,mat='trim')
    s.box(u-0.5*scale,u+0.5*scale,v-0.09*scale,v+0.09*scale,h+0.95*scale,h+1.13*scale,mat='trim')
def arch_roof(s,u0,u1,v0,v1,eave,ridge):
    prof=[(-1,0),(-0.84,0.42),(-0.58,0.76),(-0.28,0.95),(0,1),(0.28,0.95),(0.58,0.76),(0.84,0.42),(1,0)]
    um=(u0+u1)/2; hu=(u1-u0)/2
    pts=[(um+f*hu,eave+(ridge-eave)*h) for f,h in prof]
    for i in range(len(pts)-1):
        (a,ha),(b,hb)=pts[i],pts[i+1]
        s.B.g.quad('roof',P(s.T(a,v0),ha),P(s.T(b,v0),hb),P(s.T(b,v1),hb),P(s.T(a,v1),ha))
    for v in (v0,v1):
        for i in range(len(pts)-1):
            (a,ha),(b,hb)=pts[i],pts[i+1]
            s.B.g.triangle('wall',P(s.T(um,v),eave),P(s.T(a,v),ha),P(s.T(b,v),hb))
def stepped_gable(s,u0,u1,v,h0,h1,steps=5):
    for i in range(steps):
        f=i/steps; inset=(u1-u0)*0.5*f
        s.box(u0+inset,u1-inset,v-0.35,v+0.05,h0+(h1-h0)*f,h0+(h1-h0)*(i+1)/steps,mat='wall')
def stepped_gable_u(s,u,v0,v1,h0,h1,steps=4):
    for i in range(steps):
        f=i/steps; inset=(v1-v0)*0.5*f
        s.box(u-0.05,u+0.35,v0+inset,v1-inset,h0+(h1-h0)*f,h0+(h1-h0)*(i+1)/steps,mat='wall')
def new_sculptor():
    s=UVSculptor(PTS,T,_th)
    _CU,_CV=CENTER
    def _plain(seg,t,w,h0,h1,kind='rect',bars=0):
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
def _wing(s,cx,sgn):
    # stage5: hipped wing at 45deg from rear corner: length 11 along (sgn,-1)/sqrt2, width 7
    import math as _m
    d=(sgn*0.7071,-0.7071); n=(0.7071,sgn*0.7071); L,W=11.0,7.0
    def pt(a,b): return (cx+d[0]*a+n[0]*b, -3.0+d[1]*a+n[1]*b)
    pts=[pt(0,-W/2),pt(L,-W/2),pt(L,W/2),pt(0,W/2)]
    s.prism(pts,0,5.4,mat='wall')
    # hipped roof: ridge segment inset from both ends, quads + end triangles, seated at eave 5.4
    r0,r1=pt(2.2,0),pt(L-2.2,0)
    for a,b in ((pts[0],pts[1]),(pts[2],pts[3])):
        s.B.g.quad('roof',P(s.T(*a),5.4),P(s.T(*b),5.4),P(s.T(*r1),7.9),P(s.T(*r0),7.9))
    s.B.g.triangle('roof',P(s.T(*pts[1]),5.4),P(s.T(*pts[2]),5.4),P(s.T(*r1),7.9))
    s.B.g.triangle('roof',P(s.T(*pts[3]),5.4),P(s.T(*pts[0]),5.4),P(s.T(*r0),7.9))
    for a,b in ((pts[0],pts[1]),(pts[2],pts[3]),(pts[1],pts[2])):
        for tt in (0.28,0.55,0.82):
            s.win((a,b),tt,0.95,1.4,3.2,'rect',bars=1); s.win((a,b),tt,0.95,3.8,5.05,'rect',bars=1)
def build_massing(s):
    s.walls(12.0,17.0,-13.0,-9.0,0,1.0,mat='roof'); s.box(12.0,17.0,-13.0,-9.0,1.0,1.2,mat='roof')  # demoted merged fabric, shrunk/low
    s.walls(-12.0,12.0,-3.0,9.0,0,EAVE); s.roof_gable(-12.0,12.0,-3.0,9.0,EAVE,TOTAL,axis='u')  # six-bay main, not overlong bar
    _wing(s,-11.0,-1); _wing(s,11.0,1)  # 45-degree rear-corner wings
    s.box(-16.5,-12.0,9.0,11.8,0,0.6,mat='wall')  # pergola porch deck, left

def build_openings(s):
    F=((-12.0,9.0),(12.0,9.0))
    s.win(F,0.5,1.9,0.4,3.2,'rect')
    for t in (0.10,0.24,0.38,0.62,0.76,0.90):
        s.win(F,t,1.0,1.5,3.4,'rect',bars=1); s.win(F,t,1.0,4.2,6.1,'rect',bars=1)
    for seg in (((12.0,9.0),(12.0,-3.0)),((-12.0,-3.0),(-12.0,9.0))):
        s.win(seg,0.5,1.5,4.0,6.3,'arch',bars=1)  # Palladian-like hallway windows, both ends
        s.win(seg,0.5,1.0,1.5,3.4,'rect',bars=1)
    R=((12.0,-3.0),(-12.0,-3.0))
    for t in (0.3,0.5,0.7):
        s.win(R,t,1.0,1.5,3.4,'rect',bars=1); s.win(R,t,1.0,4.2,6.1,'rect',bars=1)

def build_refinement(s):
    for uu in (-5.5,0.5,6.5): s.dormer(uu,7.6,'N',7.0,w=1.25,h=1.5,depth=1.5)
    for uu in (-8.5,9.5): s.box(uu-0.45,uu+0.45,2.4,3.3,6.2,10.6,mat='wall')  # chimneys embedded in roof
    for uu in (-16.2,-14.3,-12.4): s.column(uu,11.5,0.6,3.2,0.11)
    for vv in (9.6,10.5,11.4,12.0): s.box(-16.7,-11.8,vv-0.09,vv+0.09,3.2,3.42,mat='trim')  # pergola beams, open
    for t in (0.10,0.24,0.38,0.62,0.76,0.90):
        uu=-12.0+24*t; s.box(uu-0.92,uu-0.6,9.02,9.18,4.2,6.1,mat='roof'); s.box(uu+0.6,uu+0.92,9.02,9.18,4.2,6.1,mat='roof')

def build():
    s=new_sculptor(); build_massing(s); build_openings(s); build_refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3)
    print(REF,res)
if __name__=="__main__":
    main()
