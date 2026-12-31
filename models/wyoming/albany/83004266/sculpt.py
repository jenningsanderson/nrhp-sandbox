#!/usr/bin/env python3
"""St. Paulus Kirche, 602 Garfield, Laramie (83004266).
Evidence: nomination Section 7 + Photos 1-8 viewed. 1.5-storey rectangular
brick church (1890), square bell tower set into the gable end on the NW
corner; lancet windows/doors with raised brick lancet heads ending in a
cross, finished-stone sills, evenly spaced 3 on each side; double door at
tower base with lancet transom/paired lancet tracery; circular stained
glass on three tower sides in circular brick arch ending in a cross;
gable-end circular window over traditional grouping of three equal lancet
windows; tower stepped/graded belt course with large lancet louvres above;
tall witches-cap tower roof topped by simple cross, gablets on four sides
joined to flared hipped corners. One-storey gabled brick addition on east
end 1922, radiating brick arch basement door, paired lancet windows east.
Match: top candidate ac159899 named 'Saint Paul's United Church of
Christ', 194.0 m2 rectangle ~19.1x10.2 m, 5.7 m from NRHP point. Footprint
is a plain rectangle merging nave+tower+1922 addition (no tower/addition
breaks) - footprintProblem noted in README; internal breaks from photos.
u east along long axis, north (Garfield) facade v=+5.1, tower NW u<-6.
Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'ac159899-2530-47b5-9feb-873e6f03ff7b', 'version': 1, 'outline': [[-105.5893683, 41.3096885], [-105.589596, 41.3096999], [-105.5896082, 41.3096098], [-105.5893795, 41.3095969], [-105.5893683, 41.3096885]]},
]
import math, sys
from pathlib import Path
REF="83004266"; NAME="St. Paulus Kirche"
GERS="ac159899-2530-47b5-9feb-873e6f03ff7b"
ANG=0; EAVE=5.8; TOTAL=16.2
WALL=[0.55,0.30,0.22,1]; ROOF=[0.23,0.20,0.19,1]
ACCENT=[0.16,0.20,0.28,1]; TEXTURE="brick"
ANCHOR=(-105.589488,41.30964878)
WKB="010300000001000000050000002573d135b8655ac041b96ddfa3a744408e76dcf0bb655ac088090f3fa4a74440051d0824bc655ac0b3c23e4ba1a74440b45bcb64b8655ac0b43808dfa0a744402573d135b8655ac041b96ddfa3a74440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,0.75])  # fine panels: openings stay legible in painter renders
PTS=footprint_from_wkb(WKB,*ANCHOR)
_T,_th=uv_transform(ANG)
def T(u,v): return _T(u,v)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2)
    s.B.c=s.T(0,0)
    # Stage 1 massing: nave block west/centre, lower 1922 east addition,
    # square NW tower rising through nave eave, witches-cap spire.
    s.walls(-9.5,5.0,-5.1,5.1,0,EAVE)
    s.roof_gable(-9.5,5.0,-5.1,5.1,EAVE,9.3,axis="u",over=0.35)
    s.walls(5.0,9.5,-4.7,5.1,0,3.7)
    s.roof_gable(5.0,9.5,-4.7,5.1,3.7,6.0,axis="u",over=0.3)
    s.walls(-9.5,-6.0,1.6,5.1,0,11.0)          # NW bell tower
    # witches cap: flared hipped skirt (frustum) + steep pyramid (stage 5:
    # flare/gablets strengthened per judge fix 3)
    _cb=[(-10.0,1.1),(-5.5,1.1),(-5.5,5.6),(-10.0,5.6)]
    _ct=[(-9.7,1.4),(-5.8,1.4),(-5.8,5.3),(-9.7,5.3)]
    for i in range(4):
        j=(i+1)%4
        s.B.g.quad("roof",P(s.T(*_cb[i]),10.85),P(s.T(*_cb[j]),10.85),P(s.T(*_ct[j]),11.65),P(s.T(*_ct[i]),11.65))
    s.pyramid(-7.75,3.35,1.95,1.95,11.65,15.4)
    # gablets on four sides of cap base: pale-trimmed dark triangles
    for (cu,cv,du,dv) in ((-7.75,5.62,1,0),(-7.75,1.08,1,0),(-10.02,3.35,0,1),(-5.48,3.35,0,1)):
        s.B.g.triangle("trim",P(s.T(cu-du*1.05,cv-dv*1.05),10.85),P(s.T(cu+du*1.05,cv+dv*1.05),10.85),P(s.T(cu,cv),12.45))
        ou,ov=(0,0.06) if dv==0 else (0.06,0)
        if cv<3.35 and dv==0: ov=-0.06
        if cu<-7.75 and du==0: ou=-0.06
        s.B.g.triangle("roof",P(s.T(cu-du*0.88+ou,cv-dv*0.88+ov),10.95),P(s.T(cu+du*0.88+ou,cv+dv*0.88+ov),10.95),P(s.T(cu+ou,cv+ov),12.28))
    # STAGE5-BEGIN openings/features rebuilt clean (judge fixes 1-2):
    # exactly three nave lancets per side (extra south tower lancet removed),
    # full lancet/disc geometry on every documented face, readable tower
    # double door + lancet transom + steps, raised brick heads ending in
    # crosses. Openings are hand-placed protruding plates/triangles tiled
    # without overlapping backing fans (the stage-3 pinched triangles).
    # face = (side, fixed coord); c = centre along face (u for N/S, v for E/W)
    def pt(face,along,out,h):
        side,fixed=face
        u,v={'N':(along,fixed+out),'S':(along,fixed-out),
             'E':(fixed+out,along),'W':(fixed-out,along)}[side]
        return P(s.T(u,v),h)
    def plate(face,c,w,h0,h1,mat,out=0.22):
        side,fixed=face
        if side=='N': s.box(c-w/2,c+w/2,fixed,fixed+out,h0,h1,mat)
        elif side=='S': s.box(c-w/2,c+w/2,fixed-out,fixed,h0,h1,mat)
        elif side=='E': s.box(fixed,fixed+out,c-w/2,c+w/2,h0,h1,mat)
        else: s.box(fixed-out,fixed,c-w/2,c+w/2,h0,h1,mat)
    def poly(face,pts,mat,out=0.22):
        q=[pt(face,a,out,h) for a,h in pts]
        if len(q)==3: s.B.g.triangle(mat,q[0],q[1],q[2])
        else: s.B.g.quad(mat,q[0],q[1],q[2],q[3])
    def cross(face,c,h,mat="trim",out=0.28,scale=1.0):
        plate(face,c,0.09*scale,h,h+0.34*scale,mat,out)
        plate(face,c,0.32*scale,h+0.15*scale,h+0.24*scale,mat,out)
    def lancet(face,c,w,h0,h1,mat="accent",slats=False):
        spring=h1-w*0.55
        for sgn in (-1,1):  # glass leaves either side of centre mullion
            plate(face,c+sgn*(w/4+0.02),(w-0.08)/2,h0,spring,mat,0.22)
            poly(face,[(c+sgn*w/2,spring),(c+sgn*0.04,spring),(c,h1)],mat,0.22)
            plate(face,c+sgn*(w/2+0.09),0.18,h0,spring,"wall",0.27)  # raised brick jamb
        plate(face,c,0.08,h0,spring,"trim",0.23)                      # mullion
        poly(face,[(c-0.04,spring),(c+0.04,spring),(c,h1)],"trim",0.23)
        plate(face,c,w, spring-0.05,spring+0.05,"trim",0.24)          # transom bar
        # raised brick lancet head: sloped bands outside the glass outline
        poly(face,[(c-w/2-0.20,spring-0.06),(c-w/2-0.02,spring),(c-0.02,h1+0.02),(c-0.16,h1+0.18 )],"trim",0.28)
        poly(face,[(c+w/2+0.02,spring),(c+w/2+0.20,spring-0.06),(c+0.16,h1+0.18),(c+0.02,h1+0.02)],"trim",0.28)
        cross(face,c,h1+0.12,scale=0.8)                                         # head ends in a cross
        plate(face,c,w+0.40,h0-0.15,h0,"trim",0.31)                   # finished-stone sill
        if slats:  # bell louvre slats
            for i in range(5):
                hh=h0+0.25+i*(spring-h0-0.4)/4
                plate(face,c,w-0.12,hh,hh+0.09,"trim",0.25)
    def disc(face,c,d,hc):
        r=d/2; seg=20
        for i in range(seg):  # stained-glass disc, single-material fan
            a0,a1=2*math.pi*i/seg,2*math.pi*(i+1)/seg
            poly(face,[(c,hc),(c+r*math.cos(a0),hc+r*math.sin(a0)),
                       (c+r*math.cos(a1),hc+r*math.sin(a1))],"accent",0.22)
            poly(face,[(c+r*math.cos(a0),hc+r*math.sin(a0)),(c+r*math.cos(a1),hc+r*math.sin(a1)),
                       (c+(r+0.18)*math.cos(a1),hc+(r+0.18)*math.sin(a1)),
                       (c+(r+0.18)*math.cos(a0),hc+(r+0.18)*math.sin(a0))],"wall",0.28)
        plate(face,c,0.09,hc-r,hc+r,"trim",0.26)                      # cross tracery (Photo 7)
        plate(face,c,d,hc-0.045,hc+0.045,"trim",0.26)
        cross(face,c,hc+r+0.16)                                       # circular arch ends in a cross
    N=('N',5.1); S=('S',-5.1); W=('W',-9.5); E=('E',9.5); TE=('E',-6.0)
    for u in (-3.6,-0.4,2.8): lancet(N,u,1.05,1.9,5.0)   # nave north: exactly 3
    for u in (-3.6,-0.4,2.8): lancet(S,u,1.05,1.9,5.0)   # nave south: exactly 3
    for v in (-3.4,-2.2,-1.0): lancet(W,v,0.85,1.9,4.9)  # west triple lancet
    disc(W,-2.2,1.15,6.65)                                # west gable circular window
    lancet(N,7.3,0.9,1.2,3.1)                             # 1922 addition, north
    for v in (1.5,0.3): lancet(E,v,0.85,1.2,3.1)          # addition paired lancets, east
    # addition basement door, south: radiating brick arch (semicircle head)
    plate(S,7.3,0.95,0.5,1.9,"roof",0.20)
    for i in range(8):
        a0,a1=math.pi*i/8,math.pi*(i+1)/8
        poly(S,[(7.3,1.9),(7.3+0.475*math.cos(a0),1.9+0.475*math.sin(a0)),
                (7.3+0.475*math.cos(a1),1.9+0.475*math.sin(a1))],"roof",0.20)
        poly(S,[(7.3+0.475*math.cos(a0),1.9+0.475*math.sin(a0)),(7.3+0.475*math.cos(a1),1.9+0.475*math.sin(a1)),
                (7.3+0.66*math.cos(a1),1.9+0.66*math.sin(a1)),(7.3+0.66*math.cos(a0),1.9+0.66*math.sin(a0))],"wall",0.26)
    # tower double door (north) with lancet transom, steps and rails (Photo 6)
    for sgn in (-1,1):
        plate(N,-7.75+sgn*0.37,0.70,0.95,3.0,"roof",0.20)          # door leaf
        plate(N,-7.75+sgn*0.37,0.44,2.15,2.80,"accent",0.23)       # glazed upper panel
        plate(N,-7.75+sgn*0.37,0.44,1.15,1.85,"wall",0.22)         # raised lower panel
        plate(N,-7.75+sgn*0.83,0.18,0.95,3.0,"wall",0.27)          # brick jamb
    plate(N,-7.75,0.09,0.95,3.0,"trim",0.24)                       # centre stile
    lancet(N,-7.75,1.44,3.02,3.98)                                 # lancet transom, paired tracery
    for i in range(6):                                             # stone steps
        s.box(-9.0,-6.5,5.1+i*0.32,5.42+i*0.32,0,0.95-i*0.158,"trim")
    for uu in (-8.95,-6.55):                                       # handrails
        for vv,hh in ((5.35,1.95),(6.25,1.45),(7.05,1.0)):
            s.box(uu-0.035,uu+0.035,vv-0.035,vv+0.035,0,hh,"accent")
        s.B.g.quad("accent",P(s.T(uu,5.3),2.02),P(s.T(uu,7.1),1.07),P(s.T(uu,7.1),0.95),P(s.T(uu,5.3),1.90))
    # tower circular stained glass + large lancet louvres, N/W/E faces
    for face,c in ((N,-7.75),(W,3.35),(TE,3.35)):
        disc(face,c,1.05,7.25)
        lancet(face,c,1.0,8.60,10.60,mat="roof",slats=True)
    # STAGE5-END
    # STAGE3-BEGIN materials/refinement (foundation slimmed, judge fix 3)
    s.band(-9.5,9.5,-5.1,5.1,0,0.55,mat="trim",off=0.06)
    s.band(-9.55,-5.95,1.55,5.15,8.02,8.22,mat="trim",off=0.10)
    s.band(-9.55,-5.95,1.55,5.15,10.72,10.92,mat="trim",off=0.12)
    s.chimney(3.9,0,8.2,10.0,w=0.65,mat="wall")
    s.chimney(8.6,0.2,5.0,6.7,w=0.55,mat="wall")
    s.box(-7.82,-7.68,3.28,3.42,15.35,16.2,"accent")
    s.box(-8.05,-7.45,3.28,3.42,15.78,15.92,"accent")
    # STAGE3-END
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Nave eave 5.8 m ridge 9.3 m; 1922 east addition eave 3.7 m ridge 6.0 m; NW tower 11.0 m, witches cap 15.4 m, cross 16.2 m (photo-proportioned, no Overture height).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
      extras={"held":True,"heldReason":"HELD stage-3 judge mean 3.40; stage-5 fix round pending-rejudge; named match ac159899 19.1x10.2m rectangle merging nave+tower+1922 addition (footprintProblem: wrong-shape, no internal breaks, modelled from photos); anchor unverified","reviewStatus":"pending-rejudge"}))
