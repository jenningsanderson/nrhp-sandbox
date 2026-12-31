#!/usr/bin/env python3
"""Converse, Ralph, House (10000153), 6617 N. Central Ave., Phoenix.
Evidence: 1935 Pueblo Revival single-story adobe estate 7262sqft, elongated irregular U plan, multi-level flat roof behind horizontal parapet, blunted corners, battered stucco-adobe walls, 115ft front courtyard wall with wooden gate, entrance roof steps down on wood posts/vigas, carved doors, wood casements, canales, five-car carport extending southern section around rear courtyard/pool, verandas with low clay-tile roofs on stucco columns, guesthouse contributor (separate candidate, not modelled). Text read; photos in text.
MATCH: nearest score26.0 dist14.0m area991.9m2 merged house+courtyard walls/carport; modelled U ranges within, shrunk toward documented 675m2. identity_held assumptive/merged. Next 401.3m2 likely guesthouse/partial. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular; modelled ranges in metres
relative to anchor, explicit in build(). Accent is dark glass only.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="10000153"; NAME='Converse, Ralph, House'; GERS="41e5722b-8262-47d8-9877-64eb5681cde7"
ANG=0; EAVE=3.8; TOTAL=4.3
WALL=[0.84, 0.76, 0.64, 1]; ROOF=[0.6, 0.38, 0.28, 1]; ACCENT=[0.08, 0.11, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-112.07305921,33.53348845)
FOOTPRINTS=[{'gersId': '41e5722b-8262-47d8-9877-64eb5681cde7', 'version': 2, 'outline': [[-112.0731251, 33.5335612], [-112.072811, 33.5335518], [-112.072807, 33.5336443], [-112.0728528, 33.5336457], [-112.0728512, 33.5336838], [-112.0729961, 33.5336882], [-112.0729979, 33.533648], [-112.0731628, 33.533653], [-112.0731652, 33.5335957], [-112.073252, 33.5335983], [-112.073259, 33.5334376], [-112.0732213, 33.5334364], [-112.0732247, 33.5333562], [-112.0732439, 33.5333568], [-112.0732461, 33.5333073], [-112.0731249, 33.5333037], [-112.0731211, 33.5333912], [-112.0730428, 33.5333888], [-112.0730453, 33.5333308], [-112.0728231, 33.5333242], [-112.0728199, 33.533399], [-112.0730179, 33.533405], [-112.0730151, 33.5334698], [-112.0731289, 33.5334732], [-112.0731251, 33.5335612]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000190000001241e614ae045cc00f35c0bb4bc4404080f277efa8045cc068dce56c4bc44040dffab0dea8045cc03119d8744ec44040035bca9ea9045cc0559396804ec440405c5e1498a9045cc0d7b331c04fc44040138fd5f7ab045cc06ca11ae54fc440404f4b62ffab045cc0b4c9e1934ec440402a5206b3ae045cc0c634d3bd4ec44040244d17bdae045cc0a36428dd4cc4404076172829b0045cc0c1d9f7f24cc44040cf488446b0045cc0763aebae47c44040b83764a8af045cc07c3fdaa447c440409af0a6b6af045cc0360f160445c440406ac82e07b0045cc0b38c1e0945c44040d0036910b0045cc0e91be26943c440407d810f14ae045cc0fb2aaf4b43c4404071491f04ae045cc0b2fcaf2946c44040544db5bbac045cc0be068e1546c4404019a831c6ac045cc08af9032f44c440402c393822a9045cc02b95a6f743c44040df3fcc14a9045cc00c5c1e6b46c4404072214553ac045cc0ee42739d46c440404fa78647ac045cc0ab3308bd48c440401e79d624ae045cc070a58dd948c440401241e614ae045cc00f35c0bb4bc44040",-112.07305921,33.53348845)
T,_th=uv_transform(ANG)

def pw(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized (~1.7m) walls on this modelled range only
    for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))):
        n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
        for i in range(n):
            s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),
                  (a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat)
def capflat(s,u0,u1,v0,v1,h,mat='trim'):
    n=max(1,round((u1-u0)/1.7))
    for i in range(n): s.box(u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n,v0,v1,h-0.12,h,mat)
def flat(s,u0,u1,v0,v1,h,par=0.45):
    pw(s,u0,u1,v0,v1,h,h+par); capflat(s,u0+0.3,u1-0.3,v0+0.3,v1-0.3,h+0.1)
    s.band(u0,u1,v0,v1,h+par-0.12,h+par,mat='trim',off=0.05)
def gable(s,u0,u1,v0,v1,eave,ridge,axis='u',over=0.35):
    # panelized gable slopes (~1.7m along ridge), wall gable ends
    if axis=='u':
        vm=(v0+v1)/2; n=max(1,round((u1-u0)/1.7))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            s.B.roof_quad('roof',(s.T(a,v0-over),eave),(s.T(b,v0-over),eave),(s.T(b,vm),ridge),(s.T(a,vm),ridge))
            s.B.roof_quad('roof',(s.T(b,v1+over),eave),(s.T(a,v1+over),eave),(s.T(a,vm),ridge),(s.T(b,vm),ridge))
        for u in (u0,u1):
            s.B.g.triangle('wall',P(s.T(u,v0),eave),P(s.T(u,v1),eave),P(s.T(u,vm),ridge))
    else:
        um=(u0+u1)/2; n=max(1,round((v1-v0)/1.7))
        for i in range(n):
            a=v0+(v1-v0)*i/n; b=v0+(v1-v0)*(i+1)/n
            s.B.roof_quad('roof',(s.T(u1+over,a),eave),(s.T(u1+over,b),eave),(s.T(um,b),ridge),(s.T(um,a),ridge))
            s.B.roof_quad('roof',(s.T(u0-over,b),eave),(s.T(u0-over,a),eave),(s.T(um,a),ridge),(s.T(um,b),ridge))
        for v in (v0,v1):
            s.B.g.triangle('wall',P(s.T(u0,v),eave),P(s.T(u1,v),eave),P(s.T(um,v),ridge))
def hip(s,u0,u1,v0,v1,eave,ridge,inset,over=0.35):
    s.roof_hip(u0,u1,v0,v1,eave,ridge,inset,over=over)
def wa(s,u,v,axis,w,h0,h1,kind='rect'):
    seg=((u-6,v),(u+6,v)) if axis=='x' else ((u,v-6),(u,v+6))
    s.win(seg,0.5,w,h0,h1,kind)
def col(s,u,v,h0,h1,r=0.12): s.column(u,v,h0,h1,r,mat='trim')
def dorm(s,u,v,face,h_base): s.dormer(u,v,face,h_base,w=1.3,h=1.25,depth=1.5)
def prismp(s,pts,h0,h1,mat='wall',cap=None):
    for i in range(len(pts)):
        a=pts[i]; b=pts[(i+1)%len(pts)]
        n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
        for k in range(n):
            s.seg((a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n),
                  (a[0]+(b[0]-a[0])*(k+1)/n,a[1]+(b[1]-a[1])*(k+1)/n),h0,h1,mat)
    if cap:
        cu=sum(p[0] for p in pts)/len(pts); cv=sum(p[1] for p in pts)/len(pts)
        for i in range(len(pts)):
            a=pts[i]; b=pts[(i+1)%len(pts)]
            n=max(1,round(math.hypot(b[0]-a[0],b[1]-a[1])/1.7))
            for k in range(n):
                p=(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n)
                q=(a[0]+(b[0]-a[0])*(k+1)/n,a[1]+(b[1]-a[1])*(k+1)/n)
                s.B.g.triangle(cap,P(s.T(cu,cv),h1),P(s.T(*p),h1),P(s.T(*q),h1))
def wing(s,cx,cy,dx,dy,length,width,h0,h1=None,mat='wall'):
    if h1 is None: h1=h0; h0=0
    px,py=-dy,dx; ex,ey=cx+dx*length,cy+dy*length; w=width/2
    pts=[(cx-px*w,cy-py*w),(ex-px*w,ey-py*w),(ex+px*w,ey+py*w),(cx+px*w,cy+py*w)]
    prismp(s,pts,h0,h1,mat,cap='trim' if mat=='wall' else None)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(2,0)  # modelled centre: opening outward offsets
    # Stage 1: footprint lock + massing/roof (every modelled range roofed)
    pw(s,-10,23,7,22,0,3.8); flat(s,-10,23,7,22,3.8,0.5)
    pw(s,-19,-6,-20,12,0,3.8); flat(s,-19,-6,-20,12,3.8,0.5)
    pw(s,2,10,-18,-9,0,3.5); flat(s,2,10,-18,-9,3.5,0.45)  # southern section only; carport east is open (stage-5)
    pw(s,-6,4,-11,7,0,3.4); flat(s,-6,4,-11,7,3.4,0.45)
    # Stage 2: openings/features on modelled wall planes
    wa(s,-12,12,'x',1.6,0.15,2.8,'door')
    for x in (-16,-13): wa(s,x,-20,'x',1.2,1.1,2.7)
    for y in (-14,-6,2,8): wa(s,-19,y,'y',1.2,1.1,2.7)
    for x in (-4,2,8,14,20): wa(s,x,22,'x',1.3,1.1,2.8)
    for x in (4,8): wa(s,x,-18,'x',1.3,1.1,2.7)
    s.B.c=T(-1,-2)
    for y in (-6,0,5): wa(s,4,y,'y',1.8,0.3,2.8,'door')
    s.B.c=T(12,-13)
    for x in (4,8): wa(s,x,-9,'x',1.6,0.3,2.7,'door')
    s.B.c=T(2,0)
    # Stage 3: materials/refinement (candidate judged)
    # stage-5: five-car carport as open post structure -- flat roof slab on
    # stucco columns, parapet edge beams, no walls
    s.box(10,23,-18,-9,3.15,3.5,mat='trim')
    s.box(10,23,-18.15,-17.8,3.5,3.85,mat='wall'); s.box(10,23,-9.2,-8.85,3.5,3.85,mat='wall')
    s.box(22.8,23.15,-18,-9,3.5,3.85,mat='wall')
    for x in (11,14.5,18,21.5):
        col(s,x,-17.4,0,3.15,0.18); col(s,x,-9.6,0,3.15,0.18)
    # stage-5: complete 115 ft x 6 ft front courtyard wall with wooden gate,
    # gate posts, ventana slats, small end gates, and return wall to the house
    s.box(-19.3,-18.7,-20,-2,0,1.85,mat='wall'); s.box(-19.3,-18.7,1,14,0,1.85,mat='wall')
    s.box(-19.45,-18.55,-2.35,-1.85,0,2.05,mat='wall'); s.box(-19.45,-18.55,0.85,1.35,0,2.05,mat='wall')
    s.box(-19.22,-18.78,-2,1,0.1,1.7,mat='roof')  # wooden gate (wood tone)
    for y in (-1.5,-0.75,0,0.75): s.box(-19.3,-18.7,y-0.07,y+0.07,0.1,1.7,mat='trim')
    for y in (7.4,8.0,8.6): s.box(-19.38,-18.62,y-0.09,y+0.09,0.9,1.6,mat='trim')  # ventana slats
    s.box(-19.38,-18.62,11.8,12.9,0.1,1.65,mat='roof'); s.box(-19.38,-18.62,-18.9,-17.8,0.1,1.65,mat='roof')
    s.box(-19,-10,13.7,14.3,0,1.85,mat='wall')
    # stage-5: battered wall base expressed as proud base band on main ranges
    for (a,b,c,d) in ((-10,23,7,22),(-19,-6,-20,12),(2,10,-18,-9)):
        s.band(a,b,c,d,0,0.7,mat='wall',off=0.18)
    s.box(4,10,-9,7,2.9,3.15,mat='roof')
    for y in range(-8,8,4): col(s,9.6,y,0,2.9,0.16)
    for x in range(-18,22,4): s.box(x-0.11,x+0.11,21.9,22.55,3.35,3.6,mat='trim')
    for (x,y) in ((-19,-16),(23,14),(12,-18)):
     s.box(x-0.35,x+0.35,y-0.14,y+0.14,3.15,3.4,mat='trim')
    s.box(-14,-10,11.7,12.6,2.9,3.2,mat='trim')
    for x in (-13.6,-10.4): col(s,x,12.35,0,2.9,0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.8m/total 4.3m from nomination stories/dimensions and photo proportion; Overture height checked, not adopted where it conflicts.",
 photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
