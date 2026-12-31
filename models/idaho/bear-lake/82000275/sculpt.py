#!/usr/bin/env python3
"""Hotel Paris (82000275), 7 Main St., Paris, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Hotel Paris SE corner Main/Center, approx. square on daylight basement, red brick street sides buff brick segmental-arch south/rear, concrete/wood/metal trim, outset flat-roof porch centered each street side on short block battered wood piers tall concrete-capped brick bases (Main primary, front+side walls, extra brick pillars flanking steps), rough-textured brick basement/first story to continuous concrete sill, smooth above to crested parapeted roofline, mixed fixed/casement/sash windows concrete sills transom lights, truncated pilasters hip-roofed wood/metal caps separating windows, geometric header/inset brick patterns upper, broad flat Prairie-esque metal cornice midway window heads/roofline, metal awning right front. Photo from northwest.
MATCH: Chosen score 37.4 dist 2.6m area 477.1m2 22.2x21.7m square converges; rejected smaller east blocks (other Main St buildings).
Anchor = footprint ring vertex-mean (-111.4006837, 42.2266280), never NRHP point (-111.40051831799997, 42.226623431000064).
Footprint problem: none. Gaps: Porch/window rhythm from photo/text; basement daylight approximated by plinth band.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
REF="82000275"; NAME='Hotel Paris'; GERS="0985f173-a19c-4947-b6e3-9145a1d3ec54"
ANG=0; EAVE=8.6; TOTAL=9.4; CX=0.021; CY=0.000  # bbox centre rel. ring-mean anchor
WALL=[0.56, 0.3, 0.22, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE="brick"  # dark plain sash
TRIM=[0.82, 0.74, 0.62, 1]  # second documented tone
ANCHOR=(-111.4006837,42.2266280)
FOOTPRINTS=[
 {'gersId': '0985f173-a19c-4947-b6e3-9145a1d3ec54', 'version': 2, 'outline': [[-111.400549, 42.226531], [-111.40055, 42.226726], [-111.400818, 42.226725], [-111.400818, 42.22653], [-111.400549, 42.226531]]},
]
WKB="0103000000010000000500000083dc4598a2d95bc0dd43c2f7fe1c45406b9a779ca2d95bc09293895b051d45407b698a00a7d95bc0c2172653051d45407b698a00a7d95bc00cc85eeffe1c454083dc4598a2d95bc0dd43c2f7fe1c4540"
HEIGHT_NOTE="Eave 8.6m/total 9.4m from nomination stories/dimensions and photo proportion; footprint 22.2x21.7m."

import json, math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb(WKB,ANCHOR[0],ANCHOR[1])
T0,_th=uv_transform(ANG)
def T(u,v):
    x,y=T0(u,v); return [x+CX,y+CY]
# Plain openings: single-quad dark glazing proud of wall (off 0.16), trim
# frame behind, meeting rail for sash; exterior on RIGHT of a->b.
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
        _shape(s,seg,t,'accent',out(w,h0,h1),0.16)
        _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,0.20)
        _quad(s,seg,t,'trim',-w/2-0.14,w/2+0.14,h0-0.16,h0-0.03,0.09); return
    _quad(s,seg,t,'trim',-w/2-0.13,w/2+0.13,h0-0.10,h1+0.10,0.10)
    _quad(s,seg,t,'accent',-w/2,w/2,h0,h1,0.16)
    if kind=='sash': _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,0.20)
    elif kind=='shop':
        n=max(1,int(w/1.15))
        for i in range(1,n): _quad(s,seg,t,'trim',-w/2+w*i/n-0.035,-w/2+w*i/n+0.035,h0,h1,0.20)
        _quad(s,seg,t,'trim',-w/2,w/2,h1-0.55,h1-0.47,0.20)
    elif kind=='door':
        _quad(s,seg,t,'trim',-w*0.30,w*0.30,h1-0.85,h1-0.18,0.20)
        if w>1.3: _quad(s,seg,t,'trim',-0.04,0.04,h0,h1,0.205)
def panel(s,seg,t,w,h0,h1,mat='trim',off=0.05): _quad(s,seg,t,mat,-w/2,w/2,h0,h1,off)
def band(s,u0,u1,v0,v1,h0,h1,mat='trim',off=0.06):
    for seg in (((u0,v0),(u1,v0)),((u1,v1),(u0,v1)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        n=max(1,int(L/1.8))
        for i in range(n): _quad(s,seg,(i+0.5)/n,mat,-L/n/2,L/n/2,h0,h1,off)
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
def mansard(s,u0,u1,v0,v1,h0,h1,inset=1.3):
    # true two-slope mansard: steep lower frustum + shallow hip cap
    frustum(s,u0,u1,v0,v1,h0,h1-0.9,inset,over=0.3)
    s.roof_hip(u0+inset,u1-inset,v0+inset,v1-inset,h1-0.9,h1,1.2,over=0.05)
def gambrel(s,u0,u1,v0,v1,eave,top,axis='v'):
    # true gambrel: steep lower + shallow upper slopes, gable ends
    mid=eave+(top-eave)*0.55
    if axis=='v':
        um=(u0+u1)/2; inset=(u1-u0)*0.22
        for sgn,ue in ((-1,u0),(1,u1)):
            ui=um+sgn*((u1-u0)/2-inset)
            for a,b,c,d,ha,hb in [((ue,v0),(ue,v1),(ui,v1),(ui,v0),eave,mid),
                                  ((ui,v0),(ui,v1),(um,v1),(um,v0),mid,top)]:
                pts=[]
                for (u,v),h in zip([a,b,c,d],[ha,ha,hb,hb]):
                    x,y=T(u,v); pts.append([x,h,-y])
                if sgn<0: pts=[pts[1],pts[0],pts[3],pts[2]]
                s.B.g.quad('roof',*pts,u=3,v=2)
        for v in (v0,v1):
            prof=[(u0,eave),(u0+inset,mid),(um,top),(u1-inset,mid),(u1,eave)]
            pts=[]
            for u,h in prof:
                x,y=T(u,v); pts.append([x,h,-y])
            for i in range(1,len(pts)-1): s.B.g.triangle('wall',pts[0],pts[i],pts[i+1])
    else:
        vm=(v0+v1)/2; inset=(v1-v0)*0.22
        for sgn,ve in ((-1,v0),(1,v1)):
            vi=vm+sgn*((v1-v0)/2-inset)
            for a,b,c,d,ha,hb in [((u0,ve),(u1,ve),(u1,vi),(u0,vi),eave,mid),
                                  ((u0,vi),(u1,vi),(u1,vm),(u0,vm),mid,top)]:
                pts=[]
                for (u,v),h in zip([a,b,c,d],[ha,ha,hb,hb]):
                    x,y=T(u,v); pts.append([x,h,-y])
                if sgn>0: pts=[pts[1],pts[0],pts[3],pts[2]]
                s.B.g.quad('roof',*pts,u=3,v=2)
        for u in (u0,u1):
            prof=[(v0,eave),(v0+inset,mid),(vm,top),(v1-inset,mid),(v1,eave)]
            pts=[]
            for v,h in prof:
                x,y=T(u,v); pts.append([x,h,-y])
            for i in range(1,len(pts)-1): s.B.g.triangle('wall',pts[0],pts[i],pts[i+1])
def dormer(s,u,v,face,h_base,w=1.1,h=1.3,depth=1.2):
    if face in 'SN':
        v1=v+depth if face=='S' else v-depth
        pwalls(s,u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,mat='trim',sides='EW'+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.45,axis='v',over=0.14,gable='trim')
        seg=((u-w/2,v),(u+w/2,v)) if face=='S' else ((u+w/2,v),(u-w/2,v))
    else:
        u1=u+depth if face=='W' else u-depth
        pwalls(s,min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,mat='trim',sides='NS'+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.45,axis='u',over=0.14,gable='trim')
        seg=((u,v+w/2),(u,v-w/2)) if face=='W' else ((u,v-w/2),(u,v+w/2))
    win(s,seg,0.5,w*0.6,h_base+0.2,h_base+h-0.15)
def pwalls(s,u0,u1,v0,v1,h0,h1,mat='wall',sides='NESW'):
    # panelized walls (~1.6 m panels) for painter/z-buffer sorting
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
    pwalls(s,-11.0,11.0,-10.7,10.7,0,EAVE)  # square hotel block
    s.box(-11.0,11.0,-10.7,10.7,EAVE,9.0,mat='roof')  # flat roof behind parapet
    pwalls(s,-11.0,11.0,-10.7,10.7,EAVE,9.4,sides='NESW')  # parapet ring approx.
def openings(s):
    E=FE(11.0,-10.7,10.7); N=FN(-11.0,11.0,10.7)
    for seg in (E,N):
        for i in range(6):
            t=0.10+i*0.16
            if abs(t-0.5)>0.09: win(s,seg,t,1.25,1.5,3.9)  # first-story windows
            win(s,seg,t,1.15,5.2,7.4)  # upper windows
    win(s,E,0.5,1.7,0.6,3.6,'door'); win(s,N,0.5,1.6,0.6,3.6,'door')  # centered porch entrances
    for seg in (FS(-11.0,11.0,-10.7),FW(-11.0,-10.7,10.7)):
        for i in range(5):
            t=0.14+i*0.18; win(s,seg,t,1.1,1.5,3.8,'arch'); win(s,seg,t,1.05,5.2,7.3,'arch')  # buff-brick arches
def refinement(s):
    band(s,-11.0,11.0,-10.7,10.7,0,1.35,'trim',0.08)  # daylight basement / rough brick plinth
    band(s,-11.0,11.0,-10.7,10.7,4.15,4.45,'trim',0.08)  # continuous concrete sill course
    band(s,-11.0,11.0,-10.7,10.7,7.75,8.15,'trim',0.12)  # Prairie metal cornice
    for v in (-8.6,-5.2,-1.8,1.8,5.2,8.6):
        s.box(10.9,11.25,v-0.3,v+0.3,4.45,7.75,mat='trim')  # truncated pilasters east
        s.box(v-0.3,v+0.3,10.6,10.95,4.45,7.75,mat='trim')  # north
    s.box(11.0,13.1,-2.6,2.6,3.9,4.15,mat='roof')  # Main St porch flat roof
    s.box(-2.6,2.6,10.7,12.8,3.9,4.15,mat='roof')  # Center St porch flat roof
    for v in (-2.3,2.3):
        s.box(12.55,13.05,v-0.28,v+0.28,0,3.9,mat='wall')  # brick porch piers grounded
        s.box(v-0.28,v+0.28,12.25,12.75,0,3.9,mat='wall')
    steps(s,FE(13.1,-2.6,2.6),0.5,w=2.2,top=0.6,n=3)
    steps(s,FN(-2.6,2.6,12.8),0.5,w=2.2,top=0.6,n=3)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8); s.B.c=tuple(T(0,0))
    massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,HEIGHT_NOTE,photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
def main():
    # white baseColorFactor on textured wall (texture carries WALL tint);
    # trim recoloured to second documented tone; roof/accent explicit.
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=3,wall_color_from_stage=3,wall_color=[1,1,1,1])
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    for m in d["materials"]:
        m["pbrMetallicRoughness"]["baseColorFactor"]={'wall':[1,1,1,1],'roof':ROOF,'trim':TRIM,'accent':ACCENT}[m["name"]]
    p.write_text(json.dumps(d,separators=(',',':'))); print(REF,res)
if __name__=="__main__":
    main()
