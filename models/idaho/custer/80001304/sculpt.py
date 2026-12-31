#!/usr/bin/env python3
"""Challis Cold Storage (80001304), Main Ave., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). One-story dressed/rubble rock cold storage, stepped parapet facade with outset cornice remnant, centered double panel door with transom, deep-set six-over-six sash either side, gable roof corrugated metal, cinder-block rear extension/right wall, rusticated tuff front + quoins, tuff lintels, water table west. Photo from southwest: pale tuff front, long rubble west side.
MATCH: Chosen de244e3a v4 score90 point-in area859m2 merged U footprint 37.2x31.8m. Modelled only west leg (12.4m wide, ~29m deep, front south) as the cold-storage building; east leg/south connector demoted as merged neighbours/additions, not overscaled. Rejected 7a857470 (Stone Building, separate ref).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5 judge-fix (=candidate).
Gaps: Merged footprint: west-leg extent from outline geometry; rear cinder extension included as low rear mass only."""
import math, sys
from pathlib import Path
REF="80001304"; NAME='Challis Cold Storage'; GERS="de244e3a-1b00-424f-9051-f8634bd94b30"
ANG=0; EAVE=4.6; TOTAL=6.8; W=11.6; D=22.0; CX=-14.6; CY=-9.0
WALL=[0.8, 0.72, 0.58, 1]; ROOF=[0.55, 0.53, 0.5, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="ashlar"
ANCHOR=(-114.2360128,44.505205000000004)
FOOTPRINTS=[
 {'gersId': 'de244e3a-1b00-424f-9051-f8634bd94b30', 'version': 4, 'outline': [[-114.236116, 44.505175], [-114.236129, 44.505305], [-114.236276, 44.505297], [-114.236247, 44.505017], [-114.235807, 44.50504], [-114.235826, 44.505222], [-114.235882, 44.505219], [-114.23589, 44.505299], [-114.235983, 44.505294], [-114.235972, 44.505182], [-114.236116, 44.505175]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000fd8348861c8f5cc0dfe00b93a9404640c828cfbc1c8f5cc0adc090d5ad4046401a355f251f8f5cc02ae27492ad404640cdb1bcab1e8f5cc04776a565a4404640be4a3e76178f5cc0ff959526a5404640fa62efc5178f5cc0209c4f1dab404640c4edd0b0188f5cc0ae282504ab40464005dd5ed2188f5cc0cbd93ba3ad4046405eda70581a8f5cc0b96e4a79ad40464064b14d2a1a8f5cc09143c4cda9404640fd8348861c8f5cc0dfe00b93a9404640",-114.2360128,44.505205000000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0,U1,V0,V1=CX-W2,CX+W2,CY-D2,CY+D2
FS=((U0,V0),(U1,V0)); FN=((U1,V1),(U0,V1)); FE=((U1,V0),(U1,V1)); FW=((U0,V1),(U0,V0))

# Plain openings: single-quad dark glazing (accent), simple trim frame,
# meeting rail only for sash. Segment order gives outward normal
# (FS L->R, FN R->L, FE bottom->top, FW top->bottom).
def _pt(seg,t,along,h,off):
    a,b=seg; du,dv=b[0]-a[0],b[1]-a[1]; L=math.hypot(du,dv) or 1
    cu=a[0]+du*t+du/L*along+dv/L*off; cv=a[1]+dv*t+dv/L*along-du/L*off
    x,y=T(cu,cv); return [x,h,-y]
def _quad(s,seg,t,mat,a0,a1,h0,h1,off=0.07):
    s.B.g.quad(mat,_pt(seg,t,a0,h0,off),_pt(seg,t,a1,h0,off),_pt(seg,t,a1,h1,off),_pt(seg,t,a0,h1,off),u=1,v=1)
def _shape(s,seg,t,mat,outline,off=0.07):
    pts=[_pt(seg,t,a,h,off) for a,h in outline]
    for i in range(1,len(pts)-1): s.B.g.triangle(mat,pts[0],pts[i],pts[i+1])
def win(s,seg,t,w,h0,h1,kind='sash',mat='accent',frame='trim'):
    if kind=='arch':
        def out(ww,hh0,hh1):
            r=ww/2; sp=hh1-r; o=[(-r,hh0),(r,hh0),(r,sp)]
            for i in range(1,8):
                ang=math.pi*i/8; o.append((r*math.cos(ang),sp+r*math.sin(ang)))
            o.append((-r,sp)); return o
        _shape(s,seg,t,frame,out(w+0.30,h0-0.07,h1+0.15),0.055)
        _shape(s,seg,t,mat,out(w,h0,h1),0.075)
        _quad(s,seg,t,frame,-w/2,w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,0.09)
        _quad(s,seg,t,frame,-w/2-0.15,w/2+0.15,h0-0.17,h0-0.03,0.09); return
    _quad(s,seg,t,frame,-w/2-0.09,w/2+0.09,h0-0.08,h1+0.08,0.055)
    _quad(s,seg,t,mat,-w/2,w/2,h0,h1,0.075)
    if kind=='sash':
        _quad(s,seg,t,frame,-w/2,w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,0.09)
    elif kind=='shop':
        n=max(1,int(w/1.15))
        for i in range(1,n): _quad(s,seg,t,frame,-w/2+w*i/n-0.035,-w/2+w*i/n+0.035,h0,h1,0.09)
        _quad(s,seg,t,frame,-w/2,w/2,h1-0.58,h1-0.50,0.09)
    elif kind=='door':
        _quad(s,seg,t,'accent',-w*0.32,w*0.32,h1-0.88,h1-0.20,0.09)
        if w>1.3: _quad(s,seg,t,frame,-0.04,0.04,h0,h1,0.095)
def panel(s,seg,t,w,h0,h1,mat='trim',off=0.06): _quad(s,seg,t,mat,-w/2,w/2,h0,h1,off)
def pediment(s,seg,t,w,h0,h1,mat='trim',off=0.12):
    _shape(s,seg,t,mat,[(-w/2,h0),(w/2,h0),(0,h1)],off)
    panel(s,seg,t,w+0.3,h0-0.28,h0,mat,off)
def band(s,u0,u1,v0,v1,h0,h1,mat='trim',off=0.06):
    for seg in (((u0,v0),(u1,v0)),((u1,v1),(u0,v1)),((u0,v1),(u0,v0)),((u1,v0),(u1,v1))):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]); _quad(s,seg,0.5,mat,-L/2,L/2,h0,h1,off)
def brackets(s,seg,h,n=8,mat='trim'):
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1])
    _quad(s,seg,0.5,mat,-L/2,L/2,h-0.54,h-0.40,0.06)
    for i in range(n):
        t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
        s.box(u-0.10,u+0.10,v-0.10,v+0.10,h-0.52,h,mat=mat)

def massing(s):
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.3)
    s.box(U0-0.1,U1+0.1,V0-0.35,V0+0.1,0,5.7,mat='wall')
    s.walls(U0+0.6,U1-0.6,V1-4.5,V1+0.4,0,3.4); s.roof_shed_v(U0+0.6,U1-0.6,V1-4.5,V1+0.4,3.9,3.5,over=0.2)

def openings(s):
    FF=((U0,V0-0.35),(U1,V0-0.35)); win(s,FF,0.5,2.0,0.12,3.15,'door',frame='roof')
    panel(s,FF,0.5,2.0,3.25,3.85,'accent',0.10)
    for t in (0.17,0.83): win(s,FF,t,1.15,0.95,3.45,frame='roof')
    for t in (0.14,0.32,0.5,0.68,0.86): win(s,FW,t,0.9,1.15,3.0,frame='roof')
    for t in (0.3,0.62): win(s,FE,t,0.9,1.15,3.0,frame='roof')

def refinement(s):
    s.box(U0+1.4,U1-1.4,V0-0.48,V0+0.05,5.7,6.45,mat='wall')
    s.box(U0+3.2,U1-3.2,V0-0.52,V0+0.02,6.45,7.05,mat='wall')
    s.box(U0-0.22,U1+0.22,V0-0.5,V0+0.12,5.42,5.72,mat='trim')
    band(s,U0,U1,V0,V1,0.72,0.95,'trim',0.10)
    for u in (U0+0.3,U1-0.3):
        for h in (0.4,1.5,2.6,3.7,4.8): s.box(u-0.36,u+0.36,V0-0.48,V0+0.08,h,h+0.62,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.8m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
