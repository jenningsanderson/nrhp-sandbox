#!/usr/bin/env python3
"""Upton Apartments (2300--2314 Jefferson Ave., Ogden).
Evidence: 1925 Upton: large 3.5-story eclectic/Period Revival multi-color brick, rectangular broad side to Jefferson, three evenly spaced projecting vestibule/stairways, geometric light/dark brick panels, ceramic tile + cast stone columns/entablatures at entrances, paned casements, Roman-arched French doors in stairwells over entries, garages behind (not modelled). Photo p.1: west broad facade, three entries, diamond panels.
MATCH: Nearest 4.9 m score 35.1 margin 10.8, 423 m2/14x41 m broad-side 3 floors; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002176"; NAME='Upton Apartments'; GERS="bf53a55c-be98-4ebb-9435-bbf8086cf3c1"
ANG=0; EAVE=11.6; TOTAL=13.1
WALL=[0.72, 0.52, 0.4, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.96454501,41.22446419)
FOOTPRINTS=[
 {'gersId': 'bf53a55c-be98-4ebb-9435-bbf8086cf3c1', 'version': 2, 'outline': [[-111.9644681, 41.2246465], [-111.9645773, 41.2246475], [-111.9645783, 41.2246111], [-111.9645869, 41.2246112], [-111.9645871, 41.2245987], [-111.9645959, 41.2245988], [-111.9645964, 41.2245708], [-111.9645873, 41.2245707], [-111.9645875, 41.2245579], [-111.9645796, 41.2245579], [-111.9645806, 41.2244916], [-111.9645898, 41.2244917], [-111.96459, 41.2244791], [-111.9645983, 41.2244792], [-111.9645987, 41.2244516], [-111.9645908, 41.2244515], [-111.964591, 41.2244383], [-111.9645813, 41.2244382], [-111.9645823, 41.2243714], [-111.9645928, 41.2243715], [-111.964593, 41.224359], [-111.9646024, 41.2243591], [-111.9646029, 41.2243306], [-111.9645931, 41.2243305], [-111.9645933, 41.2243173], [-111.9645834, 41.2243172], [-111.964584, 41.2242821], [-111.9644757, 41.2242812], [-111.9644752, 41.2243154], [-111.9644536, 41.2243152], [-111.9644527, 41.224371], [-111.9644726, 41.2243711], [-111.9644715, 41.2244355], [-111.9644511, 41.2244353], [-111.9644503, 41.2244905], [-111.9644697, 41.2244907], [-111.9644687, 41.2245552], [-111.9644498, 41.224555], [-111.9644489, 41.2246101], [-111.9644687, 41.2246103], [-111.9644681, 41.2246465]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002900000042e268d8b9fd5bc097546d37c19c4440b27d6da2bbfd5bc068d0d03fc19c44409a3b9fa6bbfd5bc0c768780ec09c44409a69b1cabbfd5bc05c284f0fc09c44402f2988cbbbfd5bc0b09c73a6bf9c4440c41671f0bbfd5bc0455c4aa7bf9c4440b8f589f2bbfd5bc07bd168bcbe9c4440c4e85eccbbfd5bc0e61192bbbe9c444058a835cdbbfd5bc07b473250be9c4440e11813acbbfd5bc07b473250be9c4440cad644b0bbfd5bc0051d0824bc9c44408843dbd6bbfd5bc09adcde24bc9c44401d03b2d7bbfd5bc059912cbbbb9c4440be1182fabbfd5bc0ed5003bcbb9c4440e7902ffcbbfd5bc077c47cd4ba9c444070010ddbbbfd5bc0e204a6d3ba9c444005c1e3dbbbfd5bc0243ceb64ba9c4440537534b3bbfd5bc08f7c1464ba9c44403b3366b7bbfd5bc03194b833b89c4440417d70e3bbfd5bc0c5538f34b89c4440d53c47e4bbfd5bc019c8b3cbb79c44402969b40bbcfd5bc0ae878accb79c44401d48cd0dbcfd5bc0fc3e77ddb69c4440a09cb2e4bbfd5bc0677fa0dcb69c4440355c89e5bbfd5bc0a9b6e56db69c4440ed5003bcbbfd5bc014f70e6db69c4440ac8f87bebbfd5bc0034a9e46b59c4440595249f8b9fd5bc0c78d113fb59c4440657330f6b9fd5bc09d7ef55db69c44409ba0979bb9fd5bc073ff475cb69c44407d42d197b9fd5bc0dd955d30b89c4440d6b848ebb9fd5bc072553431b89c4440249babe6b9fd5bc0dc476e4dba9c4440d7451b91b9fd5bc0b3c8c04bba9c44408347c08db9fd5bc0a0e1cd1abc9c4440e8de1edfb9fd5bc0c9607b1cbc9c44400021eddab9fd5bc0c8128c39be9c44408f68a78bb9fd5bc09f93de37be9c4440710ae187b9fd5bc0f7ec1406c09c44400021eddab9fd5bc0216cc207c09c444042e268d8b9fd5bc097546d37c19c4440",-111.96454501,41.22446419)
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
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,11.6)
     for i in range(3):
      v=V0+Dp*(0.16666666666666666+i/3)
      s.walls(min(U0+0.7,U0+0.7+-1*1.5),max(U0+0.7,U0+0.7+-1*1.5),v-2.1,v+2.1,0,11.6)
def openings(s):
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),9,1.6,1.5,3.4)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),4,1.15,1.5,3.3)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),4,1.15,1.5,3.3)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),3,1.15,1.5,3.3)
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),9,1.6,4.8,6.699999999999999)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),4,1.15,4.8,6.6)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),4,1.15,4.8,6.6)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),3,1.15,4.8,6.6)
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),9,1.6,8.1,10.0)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),4,1.15,8.1,9.9)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),4,1.15,8.1,9.9)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),3,1.15,8.1,9.9)
     s.win(((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),0.5,1.7,0.25,3.1,'door')
     for i in range(3):
      v=V0+Dp*(i+0.5)/3; s.win(((U0-0.8,v-1),(U0-0.8,v+1)),0.5,1.3,5.0,7.8,'arch')
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,11.6,12.15,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,11.049999999999999,11.6,mat='trim',off=0.13)
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,11.2,13.1,w=0.75)  # seated on flat roof
     for i in range(6): s.box(U0+0.35,U0+0.85,V0+Dp*(i+0.5)/6-0.55,V0+Dp*(i+0.5)/6+0.55,9.3,10.4,mat='accent')  # geometric brick panels
def stage5(s):
    # Upton: three vestibules west + geometric diamond brick panels
    for i in range(3):
        v=V0+Dp*(i+0.5)/3
        s.walls(U0-1.7,U0+0.7,v-2.5,v+2.5,0,11.6)
        s.box(U0-2.0,U0+0.7,v-2.85,v+2.85,11.6,12.05,mat='roof')
        for dv in (-2.15,2.15): s.column(U0-1.55,v+dv,0,3.6,r=0.30,mat='trim')  # cast-stone entry columns
        s.box(U0-1.95,U0+0.4,v-2.7,v+2.7,3.6,4.05,mat='trim')  # ceramic/cast-stone entablature
        s.win(((U0-1.7,v-1.1),(U0-1.7,v+1.1)),0.5,1.6,0.2,3.4,'door')
        s.steps(((U0-1.9,v-1.4),(U0-1.9,v+1.4)),0.5,w=2.4,top=0.45,n=3)
        s.win(((U0-1.86,v-1.0),(U0-1.86,v+1.0)),0.5,1.3,5.05,7.7,'arch')  # Roman-arched French door
        s.win(((U0-1.7,v-1.4),(U0-1.7,v+1.4)),0.5,2.2,8.5,10.4)
    for i in range(6):  # stepped diamond panels between/above bays, west face
        v=V0+Dp*(i+0.5)/6
        for (hw,h0,h1) in ((0.32,9.15,9.55),(0.78,9.55,10.05),(0.32,10.05,10.45)):
            s.box(U0+0.28,U0+0.78,v-hw,v+hw,h0,h1,mat='accent')
        s.box(U0+0.30,U0+0.72,v-0.20,v+0.20,9.62,9.98,mat='trim')

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + raised basement eave 11.6, cornice 12.15, chimney 13.1; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
