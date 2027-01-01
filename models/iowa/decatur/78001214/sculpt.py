#!/usr/bin/env python3
"""Stearns, C. S., House, Main St. Garden Grove (78001214).
Nomination Section 7 + Photos viewed (front/north and east): c.1885 2.5-story frame Queen Anne on rock-faced stone foundation, 44x54 ft, high hip roof with gabled projections and jerkin-head dormers, very large semicircular north bay with bell-shaped roof and rock-faced stone first story, clapboard/scalloped shingle/patterned slate textures, curved strapwork in large east/west gable ends, north porch broken into two segments by bay, denticular cornice, short Ionic columns on high stone pedestals, small second-story NE recessed porch, 1/1 sash, diamond-light dormer/gable windows, two tall brick chimneys, roof cresting/finials, buff paint with light-brown trim; carriage house SE separate.
Match: Kept top candidate 7ba408e3: point-in-footprint, irregular 20.1x20.6 m / 294 m2 merging house+bay+porch vs 44x54 ft (13.4x16.5 m) main house; candidate to south is the carriage house. footprint_problem: wrong-shape.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '7ba408e3-4253-4633-901b-9380f342210c', 'version': 4, 'outline': [[-93.6029055, 40.8266528], [-93.6028492, 40.8266525], [-93.6028488, 40.8266931], [-93.6030862, 40.8266945], [-93.6030876, 40.8265552], [-93.6030286, 40.8265549], [-93.6030291, 40.8265082], [-93.6029392, 40.8265077], [-93.6029386, 40.8265637], [-93.6029065, 40.8265635], [-93.6029055, 40.8266528]]},
]
import math, sys
from pathlib import Path
REF="78001214"; NAME="Stearns, C. S., House"; GERS="7ba408e3-4253-4633-901b-9380f342210c"
ANG=0; EAVE=8.4; TOTAL=12.2
WALL=[0.76, 0.66, 0.48, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.38, 0.2, 0.15, 1]; TEXTURE="clapboard"  # stage-5 brick-red accent (chimney brick, sash dark)
ANCHOR=(-93.60296193, 40.82659461)
WKB="0103000000010000000b0000000745f300966657c0cb924ac2cf694440dd9acf14956657c00d54c6bfcf694440b41b2213956657c0182a5a14d1694440d06adcf6986657c03ca41820d1694440e1a7bbfc986657c05c2b908fcc6944405fe34405986657c09dec0b8dcc69444053c25d07986657c01b704c05cb6944407d5e4c8e966657c033b21a01cb694440bf1fc88b966657c0c7c7ddd6cc694440ef022505966657c09d4830d5cc6944400745f300966657c0cb924ac2cf694440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)
    def win(seg,t,w,h0,h1,kind="rect"):
        # regular rectangular quad-panel openings (no fan-triangulated polys)
        a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
        cx=a[0]+(b[0]-a[0])*t; cy=a[1]+(b[1]-a[1])*t
        dx=(b[0]-a[0])/L; dy=(b[1]-a[1])/L
        def panel(ww,hh0,hh1,mat,off,shift=0):
            s.seg((cx+dx*(shift-ww/2),cy+dy*(shift-ww/2)),(cx+dx*(shift+ww/2),cy+dy*(shift+ww/2)),hh0,hh1,mat,off)
        if kind=="disc":  # square clock panel with hands (round face simplified)
            mid=(h0+h1)/2
            panel(w+0.3,mid-w/2-0.15,mid+w/2+0.15,"trim",0.055); panel(w,mid-w/2,mid+w/2,"accent",0.075)
            panel(0.08,mid,mid+w*0.38,"trim",0.095); panel(w*0.34,mid-0.04,mid+0.04,"trim",0.095,shift=w*0.17); return
        panel(w+0.18,h0-0.06,h1+0.06,"trim",0.055); panel(w,h0,h1,"accent",0.075)
        if kind=="door":
            panel(w*0.62,h1-0.85,h1-0.18,"trim",0.09); panel(w,h1+0.05,h1+0.38,"accent",0.075)
        else:
            panel(0.07,h0,h1,"trim",0.09); panel(w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,"trim",0.09)

    # u=east, v=north (front); main block inside merged footprint
    s.walls(-6.7,6.7,-7.6,5.2,0,8.4)                         # main block approx 44 ft wide
    s.roof_hip(-6.7,6.7,-7.6,5.2,8.4,11.6,inset=3.6,over=0.55)  # high hip
    s.box(-2.8,2.8,-3.2,0.8,11.25,11.7,mat="roof")           # roof deck
    s.cyl(0,5.2,3.15,0,3.7,mat="trim",seg=16)                # stage-5 rock-faced STONE first storey of north bay
    s.cyl(0,5.2,3.15,3.7,7.9,mat="wall",seg=16)              # frame upper bay
    for _h in (1.15,2.3): s.cyl(0,5.2,3.22,_h,_h+0.22,mat="roof",seg=16)  # stone coursing bands
    s.cone(0,5.2,3.6,7.85,9.35,mat="roof",seg=16)            # stage-5 bell bay roof: flared lower cone
    s.cone(0,5.2,2.0,8.65,10.05,mat="roof",seg=16)           # bell upper cone
    s.cyl(0,5.2,0.06,10.0,10.55,mat="trim",seg=6)            # bay finial
    # ---- openings / features
    N=((6.7,5.2),(-6.7,5.2)); S=((-6.7,-7.6),(6.7,-7.6)); E=((6.7,-7.6),(6.7,5.2)); W=((-6.7,5.2),(-6.7,-7.6))
    for seg,ts in [(N,[0.10,0.90]),(S,[0.2,0.5,0.8]),(E,[0.25,0.55,0.82]),(W,[0.25,0.55,0.82])]:
        for t in ts:
            win(seg,t,1.05,1.15,3.55); win(seg,t,1.05,4.9,7.5)
    for u in (-1.9,0,1.9):
        win(((u-0.55,8.05),(u+0.55,8.05)),0.5,0.95,1.15,3.55)
        win(((u-0.55,8.05),(u+0.55,8.05)),0.5,0.95,4.9,7.5)
    # north porch in two segments broken by bay
    for u0,u1 in [(-6.7,-2.9),(2.9,6.7)]:
        s.box(u0,u1,5.2,7.9,0,0.55,mat="trim")
        s.roof_hip(u0,u1,5.2,7.9,3.85,4.75,inset=1.1,over=0.35)
        for u in [u0+0.35,(u0+u1)/2,u1-0.35]:
            s.box(u-0.32,u+0.32,7.35,7.85,0,1.15,mat="trim") # high stone pedestals
            s.column(u,7.6,1.15,3.85,r=0.15)                 # short Ionic columns
    win(N,0.86,1.15,0.55,3.1,kind="door")                  # NE main entrance
    # large east/west gable projections with strapwork read
    s.dormer(6.35,-1.2,"E",8.05,w=2.6,h=1.9,depth=1.4)
    s.dormer(-6.35,-1.2,"W",8.05,w=2.6,h=1.9,depth=1.4)
    s.dormer(0,4.8,"N",8.55,w=1.5,h=1.5,depth=1.4)           # jerkin-head dormer read
    s.dormer(0,-7.2,"S",8.55,w=1.5,h=1.5,depth=1.4)
    s.chimney(-3.6,-3.8,10.2,12.6,w=0.95,mat="accent")  # stage-5 brick         # two tall brick chimneys
    s.chimney(3.9,1.8,10.2,12.6,w=0.95,mat="accent")
    # ---- materials / refinement
    s.band(-6.7,6.7,-7.6,5.2,0,0.85,mat="roof",off=0.11)  # stage-5 stone foundation grey-brown     # rock-faced stone foundation
    s.band(-3.15,3.15,5.2,8.35,3.7,3.95,mat="trim",off=0.05)  # stone/frame break at bay first story
    s.band(-6.7,6.7,-7.6,5.2,3.95,4.25,mat="trim",off=0.08)  # story band / shingle-clapboard break
    s.band(-6.7,6.7,-7.6,5.2,7.95,8.4,mat="trim",off=0.14)   # denticular cornice
    s.brackets(N,7.95,n=14); s.brackets(S,7.95,n=14)
    for u in (-2.4,0,2.4): s.cyl(u,-1.2,0.05,11.7,12.2,mat="trim",seg=6)  # roof cresting finials
    # stage-5: east/west strapwork in the gable triangles over dormer windows
    # (dormer faces at u=+-6.35, window top 9.8, gable ridge ~11.4)
    for sgn in (1,-1):
        u=sgn*6.40
        s.box(min(u,u+sgn*0.1),max(u,u+sgn*0.1),-2.3,-0.1,9.95,10.13,mat="trim")    # strapwork horizontal
        s.box(min(u,u+sgn*0.1),max(u,u+sgn*0.1),-1.31,-1.09,10.13,10.5,mat="trim")  # strapwork vertical below diamond
        for i in range(4):  # curved/diagonal strapwork, stepped, narrowing to ridge
            v=-2.2+i*0.3; h=10.13+i*0.26
            s.box(min(u,u+sgn*0.1),max(u,u+sgn*0.1),v,v+0.26,h,h+0.18,mat="trim")
            v2=-0.2-i*0.3
            s.box(min(u,u+sgn*0.1),max(u,u+sgn*0.1),v2-0.26,v2,h,h+0.18,mat="trim")
        for i,ww in enumerate((0.2,0.46,0.2)):  # diamond light in gable
            s.box(min(u,u+sgn*0.12),max(u,u+sgn*0.12),-1.2-ww/2,-1.2+ww/2,10.52+i*0.23,10.75+i*0.23,mat="accent")
    # stage-5 diamond lights in N/S dormer gables (faces v=4.8 / -7.2, proud panels)
    for v in (4.86,-7.26):
        for i,ww in enumerate((0.18,0.42,0.18)):
            s.box(-ww/2,ww/2,v-0.06,v+0.06,10.08+i*0.21,10.29+i*0.21,mat="accent")
    s.band(-6.7,6.7,-7.6,5.2,6.15,6.5,mat="roof",off=0.07)   # stage-5 scalloped-shingle band break, upper storey
    s.band(-6.7,6.7,-7.6,5.2,3.55,3.8,mat="roof",off=0.07)   # shingle/clapboard break below story band
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Text/Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprint_problem": "wrong-shape"}))
