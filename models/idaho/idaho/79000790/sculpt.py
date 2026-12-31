#!/usr/bin/env python3
"""St. Gertrude's Convent and Chapel (79000790), W of Cottonwood, Cottonwood, Idaho.
Evidence read/viewed: Section 7 + exterior photo from southeast viewed: three-story Romanesque Revival blue porphyry stone convent and chapel on raised foundation, 50x127 ft basilican chapel with pair of 97 ft corner towers on east front, louvered belfry openings, domed Bavarian roofs, all openings round-arched, outset center bay with statue niche (statue not modelled), seven-bay chapel with buttresses, round-arched window + oval window per bay, gabled roof with parapet gables; 127x164 ft convent wing, nine bays, center entry with one-story portico, second-story balcony on Romanesque columns, round-arched openings, remodelled mansard/third story, brick south addition.
MATCH: Chosen GERS 7e7bc40f-64b3-40d1-989c-061e944f8e89 v4, score 90.0, dist 0.0 m, area 2095.2 m2, Overture 2026-12-16.0. Point-in-footprint score 90 but 2095 m2 merged outline (97 m long) is too-big/wrong-shape for the two documented blocks; chapel (south narrow wing) and convent (north block) modelled inside outline extents at documented proportions. Tower total capped at documented 97 ft = 29.6 m in SPEC total via towers; eave/total fields are main roof.
Anchor = footprint ring vertex-mean (-116.3912645625, 46.033458575), never the NRHP point (-116.39132191599998, 46.03344963400008).
Footprint problem: too-big. Gaps: Merged outline includes grounds/additions; statue omitted (niche only), crosses as plain finials; interior altar not modelled.
No procedural generator; hand-sculpted explicit dimensions below. Clean final
script: no arguments, no stage parameter; rounds/stage-1..3.gltf are the
massing / openings / refinement saves of this same build."""
import math, sys
from pathlib import Path
REF="79000790"; NAME="St. Gertrude's Convent and Chapel"; GERS="7e7bc40f-64b3-40d1-989c-061e944f8e89"
ANG=90; EAVE=11.0; TOTAL=29.6
WALL=[0.50, 0.46, 0.42, 1]; ROOF=[0.46, 0.48, 0.49, 1]; ACCENT=[0.13, 0.19, 0.26, 1]; TEXTURE="stone"
ANCHOR=(-116.3912645625, 46.033458575)
FOOTPRINTS=[
 {'gersId': '7e7bc40f-64b3-40d1-989c-061e944f8e89', 'version': 4, 'outline': [[-116.3912115, 46.0338089], [-116.3912138, 46.0338238], [-116.391662, 46.0337908], [-116.3916386, 46.0336379], [-116.3914848, 46.0336493], [-116.3914443, 46.0333841], [-116.3915291, 46.0333779], [-116.3915153, 46.0332876], [-116.3914225, 46.0332945], [-116.3913732, 46.0329723], [-116.3912751, 46.0329795], [-116.3912697, 46.0329445], [-116.3912087, 46.032949], [-116.3912532, 46.0332399], [-116.3912336, 46.0332414], [-116.3912181, 46.0332853], [-116.3911589, 46.0332897], [-116.3911674, 46.0333454], [-116.3911532, 46.0333856], [-116.391173, 46.033389], [-116.3911919, 46.0335126], [-116.3911479, 46.0335158], [-116.3911538, 46.0335545], [-116.3911989, 46.0335512], [-116.391204, 46.0335843], [-116.3911775, 46.0335863], [-116.3911893, 46.0336636], [-116.3911351, 46.0336676], [-116.3911419, 46.0337118], [-116.391044, 46.033719], [-116.391133, 46.0337341], [-116.3911427, 46.0337972], [-116.3912115, 46.0338089]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000210000006c94f59b09195dc028e89bd9530447409c2f9ba509195dc0c96999565404474080457efd10195dc0ed73c641530447407ab6589b10195dc0fc33283f4e044740643843160e195dc04384c99e4e04474029ad646c0d195dc06bda20ee45044740abfb11d00e195dc05f741eba450447408d5830960e195dc061aea0c442044740ca1af5100d195dc07e5182fe42044740faa12d420c195dc04216b36f380447404e8fb7a60a195dc01ff818ac380447409b5a11900a195dc0a20a7f8637044740491a379009195dc0ccb73eac37044740249ddc4a0a195dc00eb67d34410447402b46a7f809195dc0c7ef1241410447409c46a4b709195dc0027855b14204474084c256bf08195dc096653ed642044740ba90fde208195dc06c3c7da944044740736e6ea708195dc02414b6fa4504474001857afa08195dc0e8853b1746044740723dc04909195dc0818010244a0447408b99339108195dc01c73e83e4a04474031adf2a908195dc01b118c834b044740cc6e1c6709195dc0eb5edd674b0447401f84807c09195dc05c14877d4c044740965b5a0d09195dc0fd0b4e8e4c044740e382d83e09195dc06688be164f04474055b4835b08195dc0a8774c384f0447401926097808195dc0a13e13ab5004474002d369dd06195dc07d2079e750044740bad8b45208195dc047212466510447406d24647b08195dc023597677530447406c94f59b09195dc028e89bd953044740",-116.3912645625,46.033458575)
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
    _quad(s,seg,t,'trim',-w/2-0.09,w/2+0.09,h0-0.08,h1+0.08,0.055)
    _quad(s,seg,t,'accent',-w/2,w/2,h0,h1,0.075)
    if kind=='sash': _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,0.09)
    elif kind=='shop':
        n=max(1,int(w/1.15))
        for i in range(1,n): _quad(s,seg,t,'trim',-w/2+w*i/n-0.035,-w/2+w*i/n+0.035,h0,h1,0.09)
        _quad(s,seg,t,'trim',-w/2,w/2,h1-0.55,h1-0.47,0.09)
    elif kind=='door':
        _quad(s,seg,t,'trim',-w*0.30,w*0.30,h1-0.85,h1-0.18,0.09)
        if w>1.3: _quad(s,seg,t,'trim',-0.04,0.04,h0,h1,0.095)
def panel(s,seg,t,w,h0,h1,mat='trim',off=0.05): _quad(s,seg,t,mat,-w/2,w/2,h0,h1,off)
def band(s,u0,u1,v0,v1,h0,h1,mat='trim',off=0.06):
    for seg in (((u0,v0),(u1,v0)),((u1,v1),(u0,v1)),((u1,v1),(u1,v0)),((u0,v0),(u0,v1))):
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
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,sides='EW'+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.5,axis='v',over=0.12)
        seg=((u-w/2,v),(u+w/2,v)) if face=='S' else ((u+w/2,v),(u-w/2,v))
    else:
        u1=u+depth if face=='W' else u-depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,sides='NS'+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.5,axis='u',over=0.12)
        seg=((u,v+w/2),(u,v-w/2)) if face=='W' else ((u,v-w/2),(u,v+w/2))
    win(s,seg,0.5,w*0.6,h_base+0.2,h_base+h-0.15)
# face segments, exterior on the right of a->b: S v=v0, N v=v1, E u=u1, W u=u0
def FS(u0,u1,v): return ((u0,v),(u1,v))
def FN(u0,u1,v): return ((u1,v),(u0,v))
def FE(u,v0,v1): return ((u,v1),(u,v0))
def FW(u,v0,v1): return ((u,v0),(u,v1))


def massing(s):
    s.walls(-52,-20,-4,8,0,11.5)  # chapel, south wing
    s.roof_gable(-52,-20,-4,8,11.5,15.5,axis='u',over=0.3)
    s.walls(-20,26,-9,16,0,11.0)  # convent, north block
    frustum(s,-20,26,-9,16,11.0,14.0,3.6,mat='roof',over=0.35)  # remodelled mansard profile
    s.box(-16.4,22.4,-5.4,12.4,13.94,14.25,mat='roof')
    for v in (-3.2,7.2):  # twin front towers, grounded
        s.walls(-55,-49.5,v-2.6,v+2.6,0,23.5)
        s.box(-55.3,-49.2,v-2.9,v+2.9,23.5,24.2,mat='trim')
def openings(s):
    for i in range(7):  # seven chapel bays, east (-v) and west
        u=-48+i*4.3; t=(u+52)/32
        win(s,FS(-52,-20,-4),t,1.5,3.2,8.6,'arch'); win(s,FN(-52,-20,8),t,1.5,3.2,8.6,'arch')
        # oval window above each east bay: true ellipse outline
        seg=FS(-52,-20,-4); pts=[_pt(seg,t,0.5*math.cos(a),9.85+0.62*math.sin(a),0.08) for a in [i*math.pi/8 for i in range(16)]]
        for k in range(1,15): s.B.g.triangle('accent',pts[0],pts[k],pts[k+1])
    F=FW(-55,-6,10)  # tower front (south end)
    for t in (0.22,0.78):
        win(s,F,t,1.1,6,10,'arch'); win(s,F,t,1.1,13,17,'arch'); win(s,F,t,1.2,19.5,22.8,'arch')
    win(s,F,0.5,1.6,0.4,4.2,'door')
    win(s,F,0.5,1.25,11.8,16.6,'arch')  # recessed statue niche, empty (no figure)
    E=FS(-20,26,-9)  # convent east front, nine bays x three floors
    for i in range(9):
        t=(i+0.5)/9
        win(s,E,t,1.3,1.0,3.6,'arch'); win(s,E,t,1.3,4.8,7.6,'arch'); win(s,E,t,1.2,8.6,10.6,'sash')
    win(s,E,0.5,1.9,0.4,3.9,'door')
    W=FN(-20,26,16)
    for i in range(7):
        t=(i+0.5)/7; win(s,W,t,1.3,1.2,3.8,'arch'); win(s,W,t,1.3,5.0,7.8,'arch')
def refinement(s):
    for v in (-3.2,7.2):  # domed Bavarian caps: frustum + drum + shallow cone, seated
        # Domed Bavarian cap: stepped drum tiers, never a pointed cone.
        frustum(s,-55,-49.5,v-2.6,v+2.6,24.2,25.6,0.85,mat='roof',over=0.35)
        for r,h0,h1 in ((1.95,25.45,26.35),(1.72,26.3,27.15),(1.38,27.1,27.95),(0.95,27.9,28.65),(0.48,28.6,29.15)):
            s.cyl(-52.25,v,r,h0,h1,mat='roof',seg=18)
        s.cyl(-52.25,v,0.07,29.05,29.8,mat='trim',seg=6)  # plain finial
    for i in range(8):  # chapel buttresses between bays
        u=-50+i*4.3; s.box(u-0.35,u+0.35,-4.7,-3.9,0,9.5,mat='wall')
    # parapet gables: proud gable triangles at both chapel ends
    _shape(s,FW(-52.15,-4,8),0.5,'wall',[(-6.1,11.4),(6.1,11.4),(0,15.85)],0.10)
    _shape(s,FE(-19.85,-4,8),0.5,'wall',[(-6.1,11.4),(6.1,11.4),(0,15.85)],0.10)
    band(s,-20,26,-9,16,7.9,8.25,'trim',0.09); band(s,-52,-20,-4,8,10.9,11.5,'trim',0.09)
    band(s,-52,-20,-4,8,4.6,4.9,'trim',0.08)  # pale stone string course, chapel
    # Light remodelled third story above stone convent walls (photo):
    panel(s,FS(-20,26,-9),0.5,45.6,8.25,11.0,'trim',0.035)
    panel(s,FN(-20,26,16),0.5,45.6,8.25,11.0,'trim',0.035)
    band(s,-20,26,-9,16,0,0.9,'wall',0.10)  # raised stone foundation
    # convent portico + balcony + entry stairs, cheek walls grounding the balcony
    s.box(0.5,5.5,-12.2,-9,0,0.8,mat='trim')
    s.box(0.25,0.75,-14.2,-9,0,0.85,mat='wall'); s.box(5.25,5.75,-14.2,-9,0,0.85,mat='wall')
    for u in (0.9,3.0,5.1): s.column(u,-11.9,0.8,4.4,0.22)
    s.box(0.3,5.7,-12.4,-8.9,4.4,4.75,mat='trim')
    s.rail(((0.4,-12.2),(5.6,-12.2)),4.75,5.6,n=11)
    steps(s,FS(-20,26,-12.2),0.565,w=3.4,top=0.8,n=4)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0 m/total 29.6 m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF / Idaho SHPO")
def main():
    # stage=3 + wall_color_from_stage: wall baseColorFactor reads as the
    # documented wall colour, not the beige plain texture.
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
