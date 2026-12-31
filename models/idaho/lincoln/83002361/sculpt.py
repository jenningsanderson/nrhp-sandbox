#!/usr/bin/env python3
"""Boussuet, Birdie, Farm (83002361), W of Richfield, Richfield, Idaho.
Evidence read/viewed: Section 7 + photos from north viewed: low one-story lava-rock house approx 30x38 ft, shallow gable roof enclosed eaves, white-painted shingles in gables above low rubble walls, full outset porch from gable front with shallower/lower gable roof, plain bargeboard, full stone corner columns and half-columns with battered square wood columns flanking centered entrance, porch framed in sides with window each side, two sets of square-paned horizontal windows in left side wall, other windows 1-over-1 sash with wood lintels; farm barn deteriorated (not modelled).
MATCH: Chosen GERS 651ddea7-92af-4502-8b2b-87584b904f11 v4, score 37.8, dist 2.2 m, area 125.8 m2, Overture 2026-12-16.0. Score 37.8, dist 2.2 m; 12.4x10.4 m / 126 m2 outline converges with house + outset porch; second candidate e1421a06 (184 m2, dist 7.1 m) rejected as barn/merged, not the house. One-of-several: barn not modelled.
Anchor = footprint ring vertex-mean (-114.190664725, 43.03173545), never the NRHP point (-114.19078396399999, 43.03176103100003).
Footprint problem: one-of-several. Gaps: Porch front taken as +u gable end; square-paned side windows plain.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import json, math, sys
from pathlib import Path
REF="83002361"; NAME='Boussuet, Birdie, Farm'; GERS="651ddea7-92af-4502-8b2b-87584b904f11"
ANG=19; EAVE=3.1; TOTAL=4.75  # low shallow gable per photo (rise 1.65 m)
WALL=[0.27, 0.23, 0.2, 1]; ROOF=[0.37, 0.33, 0.29, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"  # dark glazing
TRIM=[0.94,0.93,0.89,1]  # white-painted gable shingles
ANCHOR=(-114.190664725, 43.03173545)
FOOTPRINTS=[
 {'gersId': '651ddea7-92af-4502-8b2b-87584b904f11', 'version': 4, 'outline': [[-114.1905721, 43.0317106], [-114.1906146, 43.0317975], [-114.1907573, 43.0317603], [-114.1907149, 43.0316734], [-114.1905721, 43.0317106]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000ec415255328c5cc0e0f7ca170f844540f8489407338c5cc01b4cc3f0118445404a3e1b5e358c5cc0d4e7b4b810844540099744ac348c5cc09a93bcdf0d844540ec415255328c5cc0e0f7ca170f844540",-114.190664725,43.03173545)
T,_th=uv_transform(ANG)

# Plain openings: single-quad dark glazing, simple trim frame, meeting rail
# only for sash; outward from segment order, never centroid-fan X/star.
def _pt(seg,t,along,h,off):
    a,b=seg; du,dv=b[0]-a[0],b[1]-a[1]; L=math.hypot(du,dv) or 1
    cu=a[0]+du*t+du/L*along+dv/L*off; cv=a[1]+dv*t+dv/L*along-du/L*off
    x,y=T(cu,cv); return [x,h,-y]
def _quad(s,seg,t,mat,a0,a1,h0,h1,off=0.07):
    s.B.g.quad(mat,_pt(seg,t,a0,h0,off),_pt(seg,t,a1,h0,off),_pt(seg,t,a1,h1,off),_pt(seg,t,a0,h1,off),u=1,v=1)
def _shape(s,seg,t,mat,outline,off=0.07):
    pts=[_pt(seg,t,a,h,off) for a,h in outline]
    for i in range(1,len(pts)-1): s.B.g.triangle(mat,pts[0],pts[i],pts[i+1])
def win(s,seg,t,w,h0,h1,kind='sash'):
    if kind in ('arch','gothic'):
        def out(ww,hh0,hh1):
            r=ww/2; sp=hh1-r if kind=='arch' else hh1-r*1.4
            o=[(-r,hh0),(r,hh0),(r,sp)]
            for i in range(1,8):
                ang=math.pi*i/8; o.append((r*math.cos(ang),sp+(r if kind=='arch' else r*1.4)*math.sin(ang)))
            o.append((-r,sp)); return o
        _shape(s,seg,t,'trim',out(w+0.28,h0-0.06,h1+0.14),0.055)
        _shape(s,seg,t,'accent',out(w,h0,h1),0.075)
        _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,0.09)
        _quad(s,seg,t,'trim',-w/2-0.14,w/2+0.14,h0-0.16,h0-0.03,0.09); return
    _quad(s,seg,t,'trim',-w/2-0.13,w/2+0.13,h0-0.10,h1+0.10,0.10)
    _quad(s,seg,t,'accent',-w/2,w/2,h0,h1,0.16)
    if kind=='sash': _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,0.20)
    elif kind=='shop':
        n=max(1,int(w/1.15))
        for i in range(1,n): _quad(s,seg,t,'trim',-w/2+w*i/n-0.035,-w/2+w*i/n+0.035,h0,h1,0.09)
        _quad(s,seg,t,'trim',-w/2,w/2,h1-0.55,h1-0.47,0.09)
    elif kind=='door':
        _quad(s,seg,t,'trim',-w*0.30,w*0.30,h1-0.85,h1-0.18,0.20)
        if w>1.3: _quad(s,seg,t,'trim',-0.04,0.04,h0,h1,0.205)
def panel(s,seg,t,w,h0,h1,mat='trim',off=0.05): _quad(s,seg,t,mat,-w/2,w/2,h0,h1,off)
def band(s,u0,u1,v0,v1,h0,h1,mat='trim',off=0.06):
    for seg in (((u0,v0),(u1,v0)),((u1,v1),(u0,v1)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]); _quad(s,seg,0.5,mat,-L/2,L/2,h0,h1,off)
def steps(s,seg,t,w=2.0,top=0.6,n=3):
    a,b=seg; du,dv=b[0]-a[0],b[1]-a[1]; L=math.hypot(du,dv) or 1
    pa,pb=T(*a),T(*b); yaw=math.atan2(-(pb[1]-pa[1])/L,(pb[0]-pa[0])/L)
    for i in range(n):
        hh=top*(n-i)/n; off=0.26+i*0.32
        cu=a[0]+du*t+dv/L*off; cv=a[1]+dv*t-du/L*off; x,y=T(cu,cv)
        s.B.g.box('trim',[x,hh/2,-y],[w,hh,0.36],yaw=yaw)
def frustum(s,u0,u1,v0,v1,h0,h1,inset,mat='roof',over=0.25):
    a=[(u0-over,v0-over),(u1+over,v0-over),(u1+over,v1+over),(u0-over,v1+over)]
    b=[(u0+inset,v0+inset),(u1-inset,v0+inset),(u1-inset,v1-inset),(u0+inset,v1-inset)]
    for k in range(4):
        p=[a[k],a[(k+1)%4],b[(k+1)%4],b[k]]; hs=[h0,h0,h1,h1]; pts=[]
        for (u,v),h in zip(p,hs):
            x,y=T(u,v); pts.append([x,h,-y])
        s.B.g.quad(mat,*pts,u=3,v=2)
    s.box(b[0][0],b[2][0],b[0][1],b[2][1],h1-0.06,h1,mat=mat)
def dormer(s,u,v,face,h_base,w=1.1,h=1.3,depth=1.2):
    if face in 'SN':
        v1=v+depth if face=='S' else v-depth
        pwalls(s,u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,mat='trim',sides='EW'+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.45,axis='v',over=0.14,gable='trim')
        seg=((u-w/2,v),(u+w/2,v)) if face=='S' else ((u+w/2,v),(u-w/2,v))
    else:
        u1=u+depth if face=='W' else u-depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,sides='NS'+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.5,axis='u',over=0.12)
        seg=((u,v+w/2),(u,v-w/2)) if face=='W' else ((u,v-w/2),(u,v+w/2))
    win(s,seg,0.5,w*0.6,h_base+0.2,h_base+h-0.15)
# face segments, exterior on the RIGHT of a->b (offset outward): S/N/E/W

def pwalls(s,u0,u1,v0,v1,h0,h1,mat='wall',sides='NESW'):
    # panelized walls (~1.6 m panels) so painter/z-buffer renders sort correctly
    def split(a,b):
        n=max(1,int(abs(b-a)/1.6+0.5)); return [(a+(b-a)*i/n,a+(b-a)*(i+1)/n) for i in range(n)]
    if 'N' in sides:
        for a,b in split(u0,u1): s.seg((a,v1),(b,v1),h0,h1,mat)
    if 'S' in sides:
        for a,b in split(u0,u1): s.seg((b,v0),(a,v0),h0,h1,mat)
    if 'E' in sides:
        for a,b in split(v0,v1): s.seg((u1,a),(u1,b),h0,h1,mat)
    if 'W' in sides:
        for a,b in split(v0,v1): s.seg((u0,b),(u0,a),h0,h1,mat)

def FS(u0,u1,v): return ((u0,v),(u1,v))
def FN(u0,u1,v): return ((u1,v),(u0,v))
def FE(u,v0,v1): return ((u,v0),(u,v1))
def FW(u,v0,v1): return ((u,v1),(u,v0))



def massing(s):
    pwalls(s,-6.2,3.6,-5.2,5.2,0,EAVE)  # low lava-rock house 30x38 ft
    s.roof_gable(-6.2,3.6,-5.2,5.2,EAVE,TOTAL,axis='u',over=0.4,gable='trim')  # shallow, white shingle gables
    s.box(3.6,6.2,-4.6,4.6,0,0.45,mat='trim')  # porch floor
    pwalls(s,3.6,6.2,-4.6,-4.6,0.45,2.9,mat='wall',sides='S')  # framed porch sides
    pwalls(s,3.6,6.2,4.6,4.6,0.45,2.9,mat='wall',sides='N')
    s.roof_gable(3.6,6.2,-4.6,4.6,2.9,3.7,axis='u',over=0.35,gable='trim')  # lower shallow porch gable
def openings(s):
    F=FE(3.6,-5.2,5.2)  # house front behind porch: centred door visible between columns
    win(s,F,0.5,1.3,0.45,2.8,'door')
    win(s,F,0.18,1.0,1.1,2.85); win(s,F,0.82,1.0,1.1,2.85)
    for t in (0.3,0.62): win(s,FS(-6.2,3.6,-5.2),t,1.7,1.35,2.7)  # square-paned horizontal sets, plain sash
    for t in (0.25,0.55,0.85): win(s,FN(-6.2,3.6,5.2),t,0.95,1.0,2.85)
    Bk=FW(-6.2,-5.2,5.2); win(s,Bk,0.32,0.95,1.0,2.85); win(s,Bk,0.68,0.95,1.0,2.85)
    win(s,FS(3.6,6.2,-4.6),0.5,1.0,1.1,2.65); win(s,FN(3.6,6.2,4.6),0.5,1.0,1.1,2.65)  # porch side windows
def refinement(s):
    for v in (-4.35,4.35): s.box(5.75,6.2,v-0.42,v+0.42,0.45,2.92,mat='wall')  # stone corner columns
    for v in (-1.55,1.55):  # stone half-columns + battered white columns flanking entry
        s.box(5.72,6.24,v-0.44,v+0.44,0.45,1.55,mat='wall')
        s.box(5.80,6.20,v-0.20,v+0.20,1.55,2.92,mat='trim')
    s.box(5.95,6.25,-4.6,4.6,2.72,2.95,mat='trim')  # porch front beam / bargeboard
    for seg,ws in ((FE(3.6,-5.2,5.2),((3.5,7.6),(4.05,4.6))),(FW(-6.2,-5.2,5.2),((3.5,7.6),(4.05,4.6))),(FE(6.2,-4.6,4.6),((3.25,5.6),))):
        for h,w in ws: panel(s,seg,0.5,w,h,h+0.08,'roof',0.13)  # white-shingle course lines
    s.box(-2.85,-2.15,-0.35,0.35,4.0,5.35,mat='wall'); s.box(-2.94,-2.06,-0.44,0.44,5.21,5.35,mat='roof')  # chimney proud of shallow ridge (4.75)
    steps(s,FE(6.2,-4.6,4.6),0.5,w=1.9,top=0.45,n=2)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1 m/total 4.75 m shallow gable from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented wall colour, not the beige plain texture.
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:  # two-tone split: trim carries second documented colour
        m["pbrMetallicRoughness"]["baseColorFactor"]={'wall':WALL,'roof':ROOF,'trim':TRIM,'accent':ACCENT}[m["name"]]
    p.write_text(json.dumps(d,separators=(',',':'))); print(REF,res)
if __name__=="__main__":
    main()
