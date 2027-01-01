#!/usr/bin/env python3
"""Decatur County Courthouse, 9th St. Leon (81000233).
Nomination/inventory + Photos viewed (west and south elevations): 1908 Renaissance Revival courthouse, brick with stone trim, Corinthian-type pilasters, very wide cornice with dentils and egg-and-dart moulding on first/second floors, prominent clock tower, modified Gibbs surrounds on second/third-story windows, raised stone basement, grouped windows, central pedimented south facade and west entrance pavilion in photo, square tower with arched belfry openings, clock faces, domed cupola and finial spike.
Match: Kept top candidate f40fdcd4: named Decatur County Courthouse in Overture, point-in-footprint, detailed 25.1x27.1 m cruciform/pavilion outline, 608 m2, height 11.1 m. footprint_problem: none.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'f40fdcd4-eeb0-4d76-bc4b-c413d87eac93', 'version': 2, 'outline': [[-93.7465048, 40.7406187], [-93.7465051, 40.7405686], [-93.7464147, 40.7405683], [-93.7462924, 40.7405678], [-93.7462922, 40.7406064], [-93.7462481, 40.7406062], [-93.7462475, 40.7406947], [-93.7462471, 40.7407604], [-93.7462821, 40.7407605], [-93.7462817, 40.7408118], [-93.7464066, 40.7408123], [-93.7465008, 40.7408127], [-93.7465011, 40.7407648], [-93.7465439, 40.740765], [-93.7465443, 40.7407054], [-93.7465448, 40.7406188], [-93.7465048, 40.7406187]]},
]
import math, sys
from pathlib import Path
REF="81000233"; NAME="Decatur County Courthouse"; GERS="f40fdcd4-eeb0-4d76-bc4b-c413d87eac93"
ANG=0; EAVE=13.2; TOTAL=25.0
WALL=[0.4, 0.2, 0.15, 1]; ROOF=[0.3, 0.32, 0.34, 1]; ACCENT=[0.32, 0.38, 0.42, 1]; TEXTURE="brick"
ANCHOR=(-93.74639733, 40.74069015)
WKB="01030000000100000011000000a69311bcc66f57c02ca7f397cc5e444005b353bdc66f57c0e6b8aef3ca5e44403c702942c56f57c0277a2af1ca5e444037d03241c36f57c03fbcf8ecca5e4440a2105c40c36f57c0a99ac530cc5e4440f00c6487c26f57c0801b182fcc5e444031cedf84c26f57c007697c15cf5e4440084f3283c26f57c000169e3cd15e4440c645ff15c36f57c095d5743dd15e44409cc65114c36f57c0d6becaebd25e444030213020c56f57c0be7cfcefd25e4440069c4aabc66f57c0117b57f3d25e444065bb8cacc66f57c095038761d15e4440d0e11060c76f57c0bf823463d15e4440f960be61c76f57c03d7c3e6fcf5e4440ed3fd763c76f57c0c166ca98cc5e4440a69311bcc66f57c02ca7f397cc5e4440"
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

    # u=east, v=north; footprint polygon is the massing plan
    s.prism(PTS,0,13.2,mat="wall")                           # detailed Overture outline, 3 stories + raised basement
    s.roof_hip(-9.2,9.8,-13.5,13.5,13.2,15.1,inset=4.2,over=0.5)  # main hip roof
    s.box(-12.4,-8.8,-7.9,8.3,12.7,13.35,mat="roof")         # west pavilion roof slab
    s.box(8.9,12.7,-9.3,7.8,12.7,13.35,mat="roof")           # east pavilion roof slab
    s.box(-2.5,2.5,-2.5,2.5,14.2,20.6,mat="wall")            # square clock tower
    s.box(-2.85,2.85,-2.85,2.85,20.6,21.15,mat="trim")       # tower cornice
    s.cyl(0,0,2.05,21.15,22.5,mat="wall",seg=12)             # belfry drum read
    s.cone(0,0,2.35,22.5,24.6,mat="roof",seg=12)             # domed cupola (conical read)
    # ---- openings / features
    S=((-9.1,-13.5),(8.8,-13.5)); N=((9.8,13.5),(-8.7,13.5))
    W=((-12.4,8.3),(-12.4,-7.9)); E=((12.7,-9.3),(12.7,7.8))
    for seg in (S,N):
        for t in (0.14,0.32,0.5,0.68,0.86):
            win(seg,t,1.25,1.0,3.1)                        # raised basement windows
            win(seg,t,1.35,4.4,7.4)                        # first-floor grouped windows
            win(seg,t,1.35,8.6,11.8)                       # upper Gibbs-surround windows
    for seg in (W,E):
        for t in (0.18,0.5,0.82):
            win(seg,t,1.35,4.4,7.4); win(seg,t,1.35,8.6,11.8)
    win(W,0.5,1.7,0.4,3.6,kind="door")                     # west entrance
    win(S,0.5,1.7,0.4,3.6,kind="door")                     # south entrance
    s.steps(W,0.5,w=2.6,top=0.7,n=3); s.steps(S,0.5,w=2.6,top=0.7,n=3)
    TF=((-2.5,-2.5),(2.5,-2.5)); TB=((2.5,2.5),(-2.5,2.5))
    TE=((2.5,-2.5),(2.5,2.5)); TW=((-2.5,2.5),(-2.5,-2.5))
    for seg in (TF,TB,TE,TW):
        win(seg,0.5,1.15,16.0,18.6)                        # arched belfry openings (rectangular read)
        win(seg,0.5,1.55,19.0,20.45,kind="disc")           # clock faces
    # south central pediment
    s.prism([(-4.2,-13.9),(4.2,-13.9),(0,-13.9)],12.2,12.25,mat="trim")
    s.box(-4.4,4.4,-14.0,-13.45,12.15,12.55,mat="trim")
    # ---- materials / refinement
    s.band(-9.2,9.8,-13.5,13.5,3.35,3.65,mat="trim",off=0.12)  # raised-basement stone course
    s.band(-9.2,9.8,-13.5,13.5,7.65,8.25,mat="trim",off=0.16) # wide intermediate cornice
    s.band(-9.2,9.8,-13.5,13.5,12.35,13.2,mat="trim",off=0.22) # very wide main cornice
    s.brackets(S,12.35,n=16); s.brackets(N,12.35,n=16)       # dentils
    for u in (-7.5,-4.5,-1.5,1.5,4.5,7.5):                   # Corinthian pilasters, south
        s.box(u-0.28,u+0.28,-13.78,-13.5,3.55,12.35,mat="trim")
    for v in (-6,-3,0,3,6):                                  # pilasters, west
        s.box(-12.68,-12.4,v-0.28,v+0.28,3.55,12.35,mat="trim")
    s.cyl(0,0,0.06,24.6,25.4,mat="trim",seg=6)               # cupola finial spike (not a statue)
    s.chimney(-7.5,7.5,14.2,16.6,w=0.9,mat="wall")
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="NRHP nomination Text/Photos PDF")
    print(write_model(spec,build(),HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 3, "status": "held-pending-judge", "footprint_problem": "none"}))
