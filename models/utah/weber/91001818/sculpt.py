#!/usr/bin/env python3
"""Scowcroft, Heber, House (795 24th St., Ogden).
Evidence: Heber Scowcroft House: 2-story foursquare Neoclassical brick, raised concrete basement ashlar-scored, nearly square plan central passage, bilateral front symmetry, shallow hipped tile roof wide eaves, central front dormer, full-width hipped-roof front porch on four square masonry columns Corinthian capitals, dentil + paired brackets, west projecting bay with deck/masonry railing, double-hung + tripartite casements stone sills/heads/jambs, belt course at upper sills, SE greenhouse/porch restored. Photo p.1: north front porch, hip roof, dormer, chimney.
MATCH: Nearest 14.2 m score 25.8 (<34 assumptive), 139 m2/16x11 m 2 floors at SW corner 24th/Monroe converging nearly-square foursquare; identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="91001818"; NAME='Scowcroft, Heber, House'; GERS="ae181c34-932c-4dbe-af27-c20a2614d4fd"
ANG=0; EAVE=7.0; TOTAL=9.8
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.95969227,41.22148229)
FOOTPRINTS=[
 {'gersId': 'ae181c34-932c-4dbe-af27-c20a2614d4fd', 'version': 3, 'outline': [[-111.9596594, 41.2215157], [-111.9597247, 41.2215166], [-111.9597242, 41.2215149], [-111.9597383, 41.2215151], [-111.9597384, 41.2215129], [-111.9597614, 41.2215132], [-111.9597615, 41.2215058], [-111.9597757, 41.221506], [-111.9597774, 41.2214296], [-111.9596603, 41.2214281], [-111.9596601, 41.2214344], [-111.9596271, 41.221434], [-111.9596271, 41.2214365], [-111.9595914, 41.2214364], [-111.9595898, 41.2215085], [-111.9596595, 41.221509], [-111.9596594, 41.2215157]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000002393420f6bfd5bc078865fa05a9c444075ea25216cfd5bc0b442eca75a9c4440810b0d1f6cfd5bc0d289a9995a9c4440fecd305a6cfd5bc0fb08579b5a9c4440c92d9c5a6cfd5bc03192e2885a9c4440a53d14bb6cfd5bc0efd0668b5a9c44406f9d7fbb6cfd5bc0ea6f534d5a9c4440b6bf0ef76cfd5bc013ef004f5a9c4440271c30fe6cfd5bc0e52e1dce579c444040f108136bfd5bc02cf587c1579c4440ab3132126bfd5bc0cd1a61f6579c4440beb6c8876afd5bc07a1c06f3579c4440beb6c8876afd5bc003d2fe07589c444076210cf269fd5bc06e122807589c4440d02456eb69fd5bc09ca4f9635a9c4440edf2ad0f6bfd5bc084622b685a9c44402393420f6bfd5bc078865fa05a9c4440",-111.95969227,41.22148229)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def rows(s,seg,n,w,h0,h1,kind="rect"):
    for i in range(n): s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def block(s,u0,u1,v0,v1,h,mat="wall"):
    s.walls(u0,u1,v0,v1,0,h,mat=mat)
    s.box(u0,u1,v0,v1,h-0.28,h,mat="roof")  # flat roof, flat
def massing(s):
     s.box(U0+1.2,U1-1.2,V0+1,V1-2.6,0,1.0,mat='trim')  # raised basement
     s.walls(U0+1.2,U1-1.2,V0+1,V1-2.6,1.0,7.0)
     s.roof_hip(U0+1.2,U1-1.2,V0+1,V1-2.6,7.0,9.8,3.4,over=0.75)  # shallow hipped tile roof
     s.walls(U0-0.4,U0+1.4,CV-2.6,CV+2.6,1.0,4.2)  # west bay
     s.roof_hip(U0-0.4,U0+1.4,CV-2.6,CV+2.6,4.2,5.4,1.0,over=0.4)

def openings(s):
     s.win(((CU-0.9,V1-2.6),(CU+0.9,V1-2.6)),0.5,1.5,1.0,3.6,'door')
     for b in (1.9,4.9):
      rows(s,((U0+2,V1-2.6),(U1-2,V1-2.6)),4,1.35,b,b+1.9)
      rows(s,((U1-1.2,V0+2),(U1-1.2,V1-3.6)),2,1.0,b,b+1.9)  # side windows regularised (stage 5)
      rows(s,((U0+2,V0+1),(U1-2,V0+1)),4,1.25,b,b+1.9)
     # open full-width front porch, north
     s.box(U0+0.8,U1-0.8,V1-2.6,V1-0.2,0.85,1.05,mat='trim')
     s.roof_hip(U0+0.8,U1-0.8,V1-2.6,V1-0.2,4.35,5.35,1.6,over=0.45)
     for u in (U0+1.6,CU-2.2,CU+2.2,U1-1.6): s.box(u-0.28,u+0.28,V1-0.75,V1-0.2,1.05,4.35,mat='trim')  # square masonry columns
     s.dormer(CU,V1-3.4,'N',7.35,w=2.0,h=1.6,depth=1.7)  # central front dormer

def refine(s):
     s.band(U0+1.1,U1-1.1,V0+0.9,V1-2.7,4.75,5.0,mat='trim',off=0.1)  # upper sill belt course
     s.band(U0+1.1,U1-1.1,V0+0.9,V1-2.7,6.65,7.0,mat='trim',off=0.13)
     s.chimney(U1-3.2,CV-1,8.4,10.8,w=0.8)  # seated in hip slope, photo right

def stage5(s):
    # Scowcroft: full-width porch + central dormer at full scale, north front
    s.box(U0+0.55,U1-0.55,V1-2.6,V1+0.55,0.82,1.08,mat='trim')  # porch deck
    s.roof_hip(U0+0.55,U1-0.55,V1-2.6,V1+0.55,4.4,5.5,1.7,over=0.5)  # hipped porch roof
    for u in (U0+1.5,CU-2.4,CU+2.4,U1-1.5):
        s.box(u-0.38,u+0.38,V1-0.28,V1+0.48,1.08,4.4,mat='trim')  # square masonry columns
        s.box(u-0.55,u+0.55,V1-0.45,V1+0.62,3.95,4.4,mat='trim')  # Corinthian capitals
        s.box(u-0.52,u+0.52,V1-0.42,V1+0.58,1.08,1.45,mat='trim')
    s.rail(((U0+1.9,V1+0.42),(CU-1.15,V1+0.42)),1.1,2.05,n=12)  # porch railing
    s.rail(((CU+1.15,V1+0.42),(U1-1.9,V1+0.42)),1.1,2.05,n=12)
    s.steps(((CU-1.15,V1+0.75),(CU+1.15,V1+0.75)),0.5,w=2.5,top=1.05,n=5)
    s.dormer(CU,V1-2.35,'N',7.15,w=2.7,h=1.85,depth=1.9)  # central front dormer, full scale
    for u in (CU-4.6,CU+4.6):
        for b in (1.9,4.9): s.win(((u-1.35,V1-2.6),(u+1.35,V1-2.6)),0.5,2.45,b,b+1.9)  # tripartite casements
    s.band(U0+1.05,U1-1.05,V0+0.85,V1-2.75,4.68,5.05,mat='trim',off=0.14)  # belt course at upper sills
    s.brackets(((U0+1.7,V1-2.35),(U1-1.7,V1-2.35)),6.9,n=12)  # dentil/paired brackets
    rows(s,((U0-0.4,CV-2.2),(U0-0.4,CV+2.2)),2,1.15,1.9,3.8)  # west bay windows
    s.rail(((U0-0.55,CV-2.6),(U0-0.55,CV+2.6)),4.35,5.2,n=8)  # west bay deck railing

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0, hip ridge 9.8, chimney 10.8; Overture h3.84 ML rejected vs 2-story+basement.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
