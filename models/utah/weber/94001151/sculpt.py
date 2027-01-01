#!/usr/bin/env python3
"""Lower 25th Street Historic District (Boundary Increase II) (2522 Wall Ave., Ogden).
Evidence: Royal Hotel, 2522 Wall Ave (Lower 25th St Boundary Increase II, 1994; Text PDF not digitized - secondary Ogden Landmarks/Visit Ogden + Photos p.1): 1914 hotel, 3-story brick masonry flat roof, narrow 3-bay west front to Wall Ave, long depth east, storefront ground floor with large display windows/entries, paired sash upper floors, cornice/parapet cap, plainer side walls small windows. Photo p.1 labelled Royal Hotel: west front + south side. Inference labelled: bay counts from photo, materials brick from secondary.
MATCH: Text undigitized; candidates are split traces of one long building: western 253 m2/27x11 m 3-floor trace at Wall frontage chosen over eastern 2-floor segment, score 29.5/10.5 m assumptive; identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="94001151"; NAME='Lower 25th Street Historic District (Boundary Increase II)'; GERS="9c51316c-0c8d-4295-9528-80be4c54ba38"
ANG=0; EAVE=11.4; TOTAL=12.0
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.97849335,41.22012918)
FOOTPRINTS=[
 {'gersId': '9c51316c-0c8d-4295-9528-80be4c54ba38', 'version': 1, 'outline': [[-111.9787022, 41.2201778], [-111.9787055, 41.2200913], [-111.9783897, 41.2200845], [-111.9783896, 41.2200879], [-111.9783867, 41.2201626], [-111.9783864, 41.220171], [-111.9787022, 41.2201778]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000007d618d0ea3fe5bc0122741c92e9c444095ba641ca3fe5bc02bd1a3f32b9c4440910fd5ef9dfe5bc0a2ed98ba2b9c4440c7af69ef9dfe5bc0675f1ed72b9c4440d9d53fe39dfe5bc0b366bf492e9c44407ab6fde19dfe5bc0894336902e9c44407d618d0ea3fe5bc0122741c92e9c4440",-111.97849335,41.22012918)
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
     block(s,U0+0.6,U1-0.6,V0+0.6,V1-0.6,11.4)

def openings(s):
     for b in (4.6,8.0):
      rows(s,((U0+0.6,V0+1.4),(U0+0.6,V1-1.4)),3,1.7,b,b+2.2)
      rows(s,((U0+2.5,V0+0.6),(U1-2.5,V0+0.6)),6,1.25,b,b+2.0)
      rows(s,((U1-2.5,V1-0.6),(U0+2.5,V1-0.6)),6,1.25,b,b+2.0)
     rows(s,((U0+0.6,V0+1.2),(U0+0.6,V1-1.2)),3,2.0,0.4,3.6)  # storefront display windows
     s.win(((U0+0.6,CV-0.9),(U0+0.6,CV+0.9)),0.5,1.5,0.25,3.4,'door')

def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,11.4,11.95,mat='roof')  # cornice cap, flat roof
     s.band(U0+0.5,U1-0.5,V0+0.5,V1-0.5,3.9,4.25,mat='trim',off=0.12)
     s.chimney(U1-5,CV,11.0,12.6,w=0.75)

def stage5(s):
    # Royal Hotel: eastern split-trace segment modelled, side windows, cornice
    block(s,U1-0.6,U1+16.5,V0+0.6,V1-0.6,11.4)  # eastern segment (extent inferred, labelled)
    s.box(U1-0.75,U1+16.85,V0+0.15,V1-0.15,11.4,11.95,mat='roof')  # cornice cap continued
    s.band(U1-0.7,U1+16.6,V0+0.5,V1-0.5,3.9,4.25,mat='trim',off=0.12)
    for b in (4.6,8.0):
        rows(s,((U1+1.5,V0+0.6),(U1+15.5,V0+0.6)),6,1.15,b,b+2.0)  # small side windows, south
        rows(s,((U1+15.5,V1-0.6),(U1+1.5,V1-0.6)),6,1.15,b,b+2.0)  # small side windows, north
        rows(s,((U1+16.5,V0+1.6),(U1+16.5,V1-1.6)),3,1.15,b,b+2.0)  # east end
        rows(s,((U0+2.5,V0+0.6),(U1-2.5,V0+0.6)),6,0.95,b+0.35,b+1.85)  # regularised south windows, west segment
    rows(s,((U1+1.5,V0+0.6),(U1+15.5,V0+0.6)),6,1.3,0.5,3.4)  # ground side windows, east segment
    for i in range(4):  # storefront piers + sign band, west front
        v=V0+1.1+i*(Dp-2.2)/3; s.box(U0+0.28,U0+0.88,v-0.32,v+0.32,0,3.9,mat='trim')
    s.seg((U0+0.52,V0+0.9),(U0+0.52,V1-0.9),3.9,4.35,mat='trim',off=0.11)
    s.brackets(((U0+0.35,V0+1.2),(U0+0.35,V1-1.2)),11.35,n=6)

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories eave 11.4, cornice 11.95; secondary source + photo, inference labelled.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
