#!/usr/bin/env python3
"""Mountain View Auto Court (563 W. Twenty-fourth St., Ogden).
Evidence: Mountain View Auto Court, 7-building motel complex 1931-39 around central courtyard: Building C (1926 commercial, 1-story roughly square corner, plastered, clipped 45-degree corner entry, circle motifs, hoods over entrances, storefront windows); four 1-story motel-unit buildings, Mission Revival parapets with alternating gable/half-round motifs over doors/windows, gabled canopy roofs on brackets; 2-story office/house; garage. Photo p.1: Building C corner + courtyard wings behind. Complex: corner building + two courtyard motel wings modelled, remaining units/garage flagged not modelled.
MATCH: Point-in-footprint score 90, 349 m2 corner building; accepted as matched building of complex, wings added from adjacent traces c4922344/1cb85c80 south (documented courtyard), other buildings not modelled.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002063"; NAME='Mountain View Auto Court'; GERS="f3e790d0-1059-44bc-bf9c-9e2b87cf481d"
ANG=0; EAVE=4.6; TOTAL=5.1
WALL=[0.85, 0.78, 0.66, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="stucco"
ANCHOR=(-111.9915652,41.22280895)
FOOTPRINTS=[
 {'gersId': 'f3e790d0-1059-44bc-bf9c-9e2b87cf481d', 'version': 2, 'outline': [[-111.9914447, 41.2228867], [-111.9916826, 41.2228902], [-111.9916847, 41.2227312], [-111.9914488, 41.2227277], [-111.9914447, 41.2228867]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b99278d473ff5bc04f9b278d879c4440c9c04bba77ff5bc0a9cc83aa879c4440639c1ac377ff5bc040e6b974829c444024eaaae573ff5bc0e7b45d57829c4440b99278d473ff5bc04f9b278d879c4440",-111.9915652,41.22280895)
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
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,4.6)  # Building C, corner commercial
     # courtyard motel wings south of corner building (adjacent traces)
     block(s,U0+0.7,U1-0.7,V0-7.5,V0-1.2,3.9)
     block(s,U0+0.7,U1-0.7,V0-15,V0-9,3.9)
     for u in [U0+3+i*4.2 for i in range(4)]:
      s.pyramid(u,V0-1.2,1.15,0.55,3.9,4.75)  # Mission gable parapet motifs
      s.pyramid(u,V0-9,1.15,0.55,3.9,4.75)

def openings(s):
     rows(s,((U0+1.5,V1-0.7),(U1-1.5,V1-0.7)),5,1.9,1.0,3.4)
     rows(s,((U1-0.7,V0+1.5),(U1-0.7,V1-1.5)),4,1.7,1.0,3.4)
     s.win(((U1-2.2,V1-0.7),(U1-0.7,V1-2.2)),0.5,1.5,0.2,3.1,'door')  # clipped corner entry (approx)
     for v in (V0-4.3,V0-12):
      for u in [U0+3+i*4.2 for i in range(4)]:
       s.win(((u-0.8,v+3.1 if v==V0-4.3 else v+3.0),(u+0.8,v+3.1 if v==V0-4.3 else v+3.0)),0.32,1.0,0.2,2.5,'door')
       s.win(((u-0.8,v+3.1 if v==V0-4.3 else v+3.0),(u+0.8,v+3.1 if v==V0-4.3 else v+3.0)),0.78,1.1,1.1,2.6)
       s.box(u-1.05,u+1.05,(v+3.0),(v+4.0),2.75,2.95,mat='roof')  # gabled canopy (flat slab approx)

def refine(s):
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,4.25,4.65,mat='trim',off=0.12)
     for u in (U0+4,U1-4): s.win(((u-0.55,V1-0.6),(u+0.55,V1-0.6)),0.5,0.85,3.55,4.4,'disc')  # recessed circle motifs

def stage5(s):
    # Mountain View: clipped corner + storefronts (C), Mission motifs/canopies,
    # remaining courtyard buildings (positions approximate from Section 7)
    s.seg((U1-3.6,V1-0.7),(U1-0.7,V1-3.6),0,4.6,mat='wall',off=0.06)  # clipped 45-degree corner face
    s.win(((U1-3.6,V1-0.7),(U1-0.7,V1-3.6)),0.5,1.6,0.2,3.25,'door')
    s.prism([(U1-3.9,V1-0.45),(U1-0.45,V1-3.9),(U1-0.45,V1-0.45)],3.35,3.62,mat='roof',cap='roof')  # corner hood
    rows(s,((U0+1.6,V1-0.7),(U1-4.2,V1-0.7)),3,2.7,0.75,3.35)  # storefront windows, north
    rows(s,((U1-0.7,V0+1.6),(U1-0.7,V1-4.2)),3,2.4,0.75,3.35)  # storefront windows, east
    for u in (U0+2.2,CU-1.5,U1-4.6): s.box(u-0.30,u+0.30,V1-1.02,V1-0.40,0,3.6,mat='trim')
    s.seg((U0+1.1,V1-0.62),(U1-3.9,V1-0.62),3.55,3.95,mat='trim',off=0.10)  # storefront sign band
    for u in (U0+4,U1-5.2): s.win(((u-0.62,V1-0.58),(u+0.62,V1-0.58)),0.5,1.0,3.62,4.48,'disc')  # circle motifs, full scale
    s.win(((U1-0.58,CV-0.62),(U1-0.58,CV+0.62)),0.5,1.0,3.62,4.48,'disc')
    for (vf,front) in ((V0-1.2,1),(V0-9,1)):  # alternating gable / half-round parapet motifs + gabled canopies
        for i,u in enumerate([U0+3+i*4.2 for i in range(4)]):
            if i%2: s.cyl(u,vf,1.12,3.9,4.82,mat='wall',seg=14)  # half-round motif
            else: s.pyramid(u,vf,1.35,0.62,3.9,4.95,mat='wall')  # gable motif
            s.roof_gable(u-1.25,u+1.25,vf,vf+1.25,2.82,3.42,axis='v',over=0.14)  # gabled canopy on brackets
            for du in (-1.0,1.0): s.box(u+du-0.12,u+du+0.12,vf+0.55,vf+1.15,2.25,2.9,mat='trim')
    # remaining buildings: west motel wing (F), south motel wing, office/house (D), garage (G)
    block(s,U0-8.6,U0-2.2,V0-15,V1-1,3.9)  # Building F, western boundary, faces courtyard east
    for i in range(5):
        v=V0-12.5+i*5.4
        s.win(((U0-2.2,v-0.85),(U0-2.2,v+0.85)),0.30,1.0,0.2,2.5,'door')
        s.win(((U0-2.2,v-0.85),(U0-2.2,v+0.85)),0.76,1.15,1.1,2.6)
        if i%2: s.cyl(U0-2.2,v,1.05,3.9,4.75,mat='wall',seg=12)
        else: s.pyramid(U0-2.2,v,0.6,1.3,3.9,4.9,mat='wall')
        s.roof_gable(U0-2.2,U0-0.95,v-1.2,v+1.2,2.82,3.4,axis='u',over=0.12)
    block(s,U0+0.7,U1-0.7,V0-22.5,V0-16.5,3.9)  # fourth motel-unit building, south
    for i,u in enumerate([U0+3+i*4.2 for i in range(4)]):
        s.win(((u-0.85,V0-16.5),(u+0.85,V0-16.5)),0.30,1.0,0.2,2.5,'door')
        s.win(((u-0.85,V0-16.5),(u+0.85,V0-16.5)),0.76,1.15,1.1,2.6)
        if i%2: s.pyramid(u,V0-16.5,1.35,0.62,3.9,4.95,mat='wall')
        else: s.cyl(u,V0-16.5,1.12,3.9,4.82,mat='wall',seg=14)
        s.roof_gable(u-1.25,u+1.25,V0-16.5,V0-15.25,2.82,3.42,axis='v',over=0.14)
    block(s,U1-9.5,U1-0.7,V0-22.5,V0-16.8,7.2)  # Building D office/house, 2-story (SE, approx)
    block(s,U1-9.5,U1-3.5,V0-16.8,V0-13.8,3.9)  # one-story office wing
    for b in (1.3,4.6):
        rows(s,((U1-9.0,V0-16.8),(U1-1.2,V0-16.8)),4,1.25,b,b+1.9)
        rows(s,((U1-0.7,V0-21.8),(U1-0.7,V0-17.4)),3,1.15,b,b+1.9)
    s.pyramid(CU+5.5,V0-16.8,1.5,0.65,7.2,8.15,mat='roof')  # curvilinear tile parapet motif
    s.rail(((U1-9.2,V0-16.55),(U1-3.8,V0-16.55)),3.95,4.85,n=10)  # balcony deck railing over office
    s.win(((U1-6.5,V0-13.8),(U1-6.5,V0-13.8)),0.5,0.8,2.6,3.4,'disc')  # porthole window
    block(s,U0-8.6,U0-2.2,V0-22.5,V0-17.5,3.6)  # Building G garage/workshop, rear (approx)
    rows(s,((U0-2.2,V0-21.8),(U0-2.2,V0-18.2)),2,1.9,0.25,2.65)  # garage doors

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1-story: Building C eave 4.6/parapet 5.1, motel wings 3.9/motifs 4.75; flat roofs flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
