#!/usr/bin/env python3
"""All Saints Catholic Church, 420 N. Fremont, Stuart (00001478). Evidence: Section 7 + Photos viewed (historic + post-1995-arson). 1908-10 Italian Renaissance/Byzantine, Greek-cross plan, hand-carved Bedford limestone walls 42 ft, peaks 55 ft, central copper dome 43 ft dia/90 ft (fire-destroyed, modelled as open drum), two circular east front towers 15 ft dia/64 ft with copper domes (north survives, south open), curved apse walls with copper semi-domes, stylized corner columns, raised arch over 3 large stained-glass windows N+S, ceramic tile roof, north/winter chapel 25x34 ft with 45 ft square bell tower, 60 ft chimney, 1908 cornerstone. Model is nomination-era post-fire state in photos, not pre-fire reconstruction.
Match/footprint: see README (footprintProblem recorded there, never unchecked).
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[{'gersId': '3693c913-a352-40db-a6da-67080d02aa51', 'version': 2, 'outline': [[-94.317513, 41.507174], [-94.317602, 41.507173], [-94.317598, 41.506917], [-94.317315, 41.506919], [-94.317316, 41.506973], [-94.317213, 41.506974], [-94.317214, 41.507076], [-94.317311, 41.507075], [-94.317311, 41.507128], [-94.317513, 41.507127], [-94.317513, 41.507174]]}]
import math, sys
from pathlib import Path
REF='00001478'; NAME='All Saints Catholic Church'; GERS='3693c913-a352-40db-a6da-67080d02aa51'
EAVE=12.8; TOTAL=19.5
WALL=[0.8, 0.76, 0.68, 1]; ROOF=[0.45, 0.3, 0.22, 1]; ACCENT=[0.2, 0.35, 0.45, 1]; TEXTURE='stone'
ANCHOR=(-94.3173906, 41.5070536)
WKB='0103000000010000000b00000083c30b22529457c0d5b0df13ebc044403ac95697539457c005357c0bebc044409ad18f86539457c0aa6400a8e2c04440efe192e34e9457c04b5cc7b8e2c04440d89fc4e74e9457c03e7ac37de4c044406d37c1374d9457c00ef62686e4c0444056f5f23b4d9457c0124bcadde7c044404feacbd24e9457c042cf66d5e7c044404feacbd24e9457c06571ff91e9c0444083c30b22529457c094f59b89e9c0444083c30b22529457c0d5b0df13ebc04440'
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(0)
def _sculptor(): return UVSculptor(PTS,T,_th,gable_panel_step=1.2)
def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim",0.11)
    _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,"accent",0.085)
    _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
    if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
def A(s,seg,t,w,h0,h1,mat="accent"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.8
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.14)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045)
    _strips(s,seg,t,w,h0,spring,mat,0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.8
        _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1)
    _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)

def _ring(s,cx,cy,r,h0,h1,mat="wall",seg=24):
    pts=[(cx+r*math.cos(2*math.pi*i/seg),cy+r*math.sin(2*math.pi*i/seg)) for i in range(seg)]
    s.prism(pts,h0,h1,mat=mat)
def _dome(s,cx,cy,r,h0,h1,mat="accent",seg=20):
    # stacked-ring dome (copper), no flat cap disc
    rings=[(r,h0),(r*0.92,h0+(h1-h0)*0.45),(r*0.62,h0+(h1-h0)*0.8),(r*0.25,h1)]
    for (r1,hh1),(r2,hh2) in zip(rings,rings[1:]):
        for i in range(seg):
            a1=2*math.pi*i/seg; a2=2*math.pi*(i+1)/seg
            s.B.roof_quad(mat,([cx+r1*math.cos(a1),cy+r1*math.sin(a1)],hh1),([cx+r1*math.cos(a2),cy+r1*math.sin(a2)],hh1),([cx+r2*math.cos(a2),cy+r2*math.sin(a2)],hh2),([cx+r2*math.cos(a1),cy+r2*math.sin(a1)],hh2))
    _ring(s,cx,cy,r*0.25,h1,h1+0.18,mat=mat,seg=seg)
def massing(s):
    s.walls(-17.3,6.6,-15.0,13.3,0,12.8)                  # limestone Greek-cross body
    s.walls(6.2,14.8,-8.9,2.5,0,7.0)                      # winter chapel wing (footprint east)
    s.roof_gable(6.2,14.8,-8.9,2.5,7.0,9.6,axis="u",over=0.3)
    # surviving tile roofs stop at open fire-lost drum, never cross it (stage 5)
    s.roof_gable(-17.3,-11.8,-6.5,6.5,12.8,15.9,axis="u",over=0.25)  # main arm west of drum
    s.roof_gable(1.8,6.6,-6.5,6.5,12.8,15.9,axis="u",over=0.25)      # main arm east of drum
    s.roof_gable(-10.5,0.5,-15.0,-7.0,12.8,15.5,axis="v",over=0.25)  # transept south of drum
    s.roof_gable(-10.5,0.5,7.0,13.3,12.8,15.5,axis="v",over=0.25)    # transept north of drum
    _ring(s,-5.0,0.0,6.6,13.8,16.9,mat="wall",seg=28)     # central drum, dome fire-lost (open)
    _ring(s,-5.0,0.0,6.85,16.9,17.25,mat="accent",seg=28)   # copper eave ring
    _ring(s,6.6,10.8,2.3,0,16.5,seg=18)                   # north front tower
    _dome(s,6.6,10.8,2.55,16.5,19.5,seg=18)               # surviving copper dome
    _ring(s,6.6,4.6,2.3,0,16.5,seg=18)                    # south front tower, dome lost
    _ring(s,6.6,4.6,2.45,16.5,17.0,mat="accent",seg=18)
    _ring(s,-16.5,0.0,5.2,0,11.0,seg=20)                  # curved main apse wall
    _dome(s,-16.5,0.0,5.45,11.0,13.6,seg=20)
    _ring(s,-5.0,-14.2,4.6,0,10.0,seg=18); _dome(s,-5.0,-14.2,4.85,10.0,12.4,seg=18)
    _ring(s,-5.0,12.6,4.6,0,10.0,seg=18); _dome(s,-5.0,12.6,4.85,10.0,12.4,seg=18)
    s.walls(11.6,14.9,-0.7,2.7,0,12.6)                    # 45-ft square bell tower over chapel, enlarged to read (stage 5)
    s.band(11.6,14.9,-0.7,2.7,12.25,12.65,mat="trim",off=0.16)
    for (u,v) in ((11.6,-0.7),(14.9,-0.7),(14.9,2.7),(11.6,2.7)):
        s.column(u,v,7.0,12.6,r=0.24,mat="trim")
    s.pyramid(13.25,1.0,2.0,2.0,12.6,14.9,mat="roof")
    s.chimney(9.5,-8.6,0,18.3,w=1.0,mat="wall")           # 60 ft chapel chimney
def openings(s):
    E=((6.6,2.5),(6.6,13.3)); S=((-17.3,-15.0),(6.6,-15.0)); N=((6.6,13.3),(-17.3,13.3))
    A(s,E,0.5,3.0,7.2,11.8)                               # rose/arch front window field, enlarged (stage 5)
    s.B.disc(s.T(6.6,2.5),s.T(6.6,13.3),0.5,3.0,10.35,"accent",0.1,ring=True,seg=20)
    _strips(s,E,0.5,0.12,8.95,11.75,"trim",0.14,n=1); _strips(s,E,0.5,2.8,10.29,10.41,"trim",0.14,n=8)  # rose spokes
    for t in (0.32,0.5,0.68): A(s,E,t,1.5,0.4,4.6)        # triple arched entries
    for seg in (S,N):  # 3 large stained-glass under raised arch, on exposed wall east of curved apse (stage 5; apse hid stage-3 triplet)
        for t in (0.695,0.775,0.855): A(s,seg,t,1.55,4.1,11.25)
        A(s,seg,0.775,6.1,11.35,12.55,mat="trim")         # raised arch band over triplet
        A(s,seg,0.16,1.55,4.1,11.25)                      # matching large window west of apse
        for t in (0.05,0.27): A(s,seg,t,1.1,3.0,7.5)
    CE=((14.8,-8.9),(14.8,2.5)); CS=((6.2,-8.9),(14.8,-8.9))
    for t in (0.25,0.5,0.75): A(s,CE,t,1.2,2.0,5.8)       # chapel marbleized windows
    A(s,CS,0.5,1.2,2.0,5.8); D(s,CS,0.82,1.2,0.3,3.2)
    for seg in (((11.6,2.7),(14.9,2.7)),((14.9,-0.7),(14.9,2.7)),((14.9,-0.7),(11.6,-0.7))):
        A(s,seg,0.5,1.7,9.6,12.35,mat="roof")             # belfry arches, enlarged (stage 5)
    for cy in (10.8,4.6):                                 # tower windows 96x42.5 in
        A(s,((8.9,cy-1.2),(8.9,cy+1.2)),0.5,1.08,8.0,10.44)
def refinement(s):
    s.band(-17.3,6.6,-15.0,13.3,0,1.0,mat="trim",off=0.09)
    s.band(-17.3,6.6,-15.0,13.3,12.3,12.8,mat="trim",off=0.12)  # copper eave
    for (u,v) in ((-17.3,-15.0),(-17.3,13.3),(6.6,13.3),(6.6,-15.0),(-11,-15),(-11,13.3),(1,-15),(1,13.3)):
        s.column(u,v,0,12.8,r=0.42,mat="trim")            # stylized corner columns
    for seg in (((-17.3,-15.0),(6.6,-15.0)),((6.6,13.3),(-17.3,13.3))):
        for i in range(6): s.seg(seg[0],seg[1],1.8+i*1.9,1.88+i*1.9,"trim",0.03)  # stone coursing
    _strips(s,((5.2,13.3),(8.0,13.3)),0.5,0.9,0.8,1.7,"trim",0.1,n=1)  # 1908 cornerstone block
    s.steps(((6.6,2.5),(6.6,13.3)),0.5,w=5.0,top=0.5,n=3)

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'All Saints Catholic Church: eave 12.8 m, total 19.5 m; held pending re-judge (stage 5); footprint_problem none.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":'none'}))
