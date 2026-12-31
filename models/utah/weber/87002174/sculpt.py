#!/usr/bin/env python3
"""Peery Apartments (2461 Adams Ave., Ogden).
Evidence: 1909-10 Peery: 3-story Prairie brick + basement flat roof sandstone foundation, variegated rectangle central protruding front extension flanked by sun porches, four rear wings/light wells, eaves project 3 ft front/sides, flat-arched double-hung/tri-part Chicago windows small-paned upper sash, porch slats/square columns, polychrome brick first floor + undulating band below cornice, PEERY tile panel (lettering not modelled). Photo p.1: west front sun-porch shafts, deep eaves.
MATCH: Top candidate 174 m2 class=carport rejected; reassigned to 467 m2/21x34 m class=apartments 3-floor trace 12 m east converging with 3-story Peery plan; identity_held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002174"; NAME='Peery Apartments'; GERS="e6d58185-43b1-4bb2-976f-dacd7e73d51c"
ANG=0; EAVE=11.4; TOTAL=12.9
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.96803232,41.22113257)
FOOTPRINTS=[
 {'gersId': 'e6d58185-43b1-4bb2-976f-dacd7e73d51c', 'version': 2, 'outline': [[-111.9679366, 41.2212804], [-111.9680085, 41.2212812], [-111.9680088, 41.221269], [-111.9681064, 41.2212701], [-111.9681065, 41.2212634], [-111.968143, 41.2212638], [-111.9681439, 41.2212173], [-111.9681077, 41.2212169], [-111.9681077, 41.221214], [-111.9680454, 41.2212134], [-111.9680459, 41.221185], [-111.9681147, 41.2211856], [-111.9681154, 41.221149], [-111.9680487, 41.2211483], [-111.9680493, 41.2211179], [-111.9681159, 41.2211185], [-111.9681165, 41.2210807], [-111.9680482, 41.2210801], [-111.9680486, 41.2210546], [-111.9681108, 41.2210552], [-111.9681109, 41.2210497], [-111.9681473, 41.22105], [-111.968148, 41.221004], [-111.9681121, 41.2210037], [-111.9681122, 41.2209997], [-111.9680135, 41.2209988], [-111.9680137, 41.2209849], [-111.9679465, 41.2209843], [-111.9679462, 41.2209981], [-111.9679208, 41.2209978], [-111.96792, 41.221047], [-111.9679422, 41.2210472], [-111.9679418, 41.2210686], [-111.9679256, 41.2210684], [-111.9679232, 41.2211929], [-111.9679377, 41.2211931], [-111.9679374, 41.2212111], [-111.9679146, 41.2212108], [-111.9679135, 41.221264], [-111.967937, 41.2212643], [-111.9679366, 41.2212804]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000290000007e665aacf2fd5bc0769f88ea529c44400070ecd9f3fd5bc01d9c3ef1529c4440608f2edbf3fd5bc02f4fe78a529c444017c38b74f5fd5bc0948a2194529c4440e222f774f5fd5bc0a066ed5b529c44407cb60e0ef6fd5bc0f464485f529c44409a14d511f6fd5bc09b6736d9509c44405fa0ff79f5fd5bc04869dbd5509c44405fa0ff79f5fd5bc06cb587bd509c4440c482b174f4fd5bc0ef377fb8509c4440b961ca76f4fd5bc0d1ae42ca4f9c4440b8d15b97f5fd5bc04e2c4bcf4f9c444041704b9af5fd5bc08445459c4e9c4440dcdb8882f4fd5bc0730866964e9c44409b1a0d85f4fd5bc0b58762974d9c4440354f649cf5fd5bc032056b9c4d9c4440f38de89ef5fd5bc06e23545f4c9c4440e8fc6f80f4fd5bc0f1a54b5a4c9c4440127c1d82f4fd5bc0b0d062844b9c4440e2390087f5fd5bc02d4e6b894b9c4440ac996b87f5fd5bc03325485b4b9c44407ccd1720f6fd5bc0f163cc5d4b9c4440056c0723f6fd5bc08124ecdb499c44402917748cf5fd5bc0c2e567d9499c4440f376df8cf5fd5bc081f6d9b7499c44408925e5eef3fd5bc0453a4db0499c44401ee5bbeff3fd5bc07534b33b499c4440c571e0d5f2fd5bc0f8b6aa36499c444066529ed4f2fd5bc034fd6daa499c44409047156af2fd5bc075bee9a7499c44403d49ba66f2fd5bc080f0a1444b9c4440c55ad7c3f2fd5bc0aa6f4f464b9c44409cdb29c2f2fd5bc01596d3f94b9c4440843d377ef2fd5bc0eb1626f84b9c44408a422674f2fd5bc0bfcd870c509c44403084f7b0f2fd5bc0e94c350e509c4440d164b5aff2fd5bc08f0134a5509c44408a141450f2fd5bc0d1c2afa2509c4440d7f6764bf2fd5bc01de4f560529c4440a8e507aef2fd5bc0dc227a63529c44407e665aacf2fd5bc0769f88ea529c4440",-111.96803232,41.22113257)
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
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,11.4)
     for i in range(2):
      v=V0+Dp*(0.25+i/2)
      s.walls(min(U0+0.7,U0+0.7+-1*1.5),max(U0+0.7,U0+0.7+-1*1.5),v-2.1,v+2.1,0,11.4)
def openings(s):
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),7,1.7,1.5,3.4)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,1.5,3.3)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,1.5,3.3)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,1.5,3.3)
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),7,1.7,4.8,6.699999999999999)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,4.8,6.6)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,4.8,6.6)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,4.8,6.6)
     rows(s,((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),7,1.7,8.1,10.0)
     rows(s,((U0+1.8,V1-0.7),(U1-1.8,V1-0.7)),5,1.15,8.1,9.9)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,8.1,9.9)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,8.1,9.9)
     s.win(((U0+0.7,V1-1.6),(U0+0.7,V0+1.6)),0.5,1.7,0.25,3.1,'door')
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,11.4,11.950000000000001,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,10.85,11.4,mat='trim',off=0.13)
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,0.15,0.85,mat='trim',off=0.06)  # dark brick base band
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,11.0,12.9,w=0.75)  # seated on flat roof
def stage5(s):
    # Peery: two sun-porch shafts + central extension, west front; 3-ft eaves
    for i in range(2):
        v=V0+Dp*(0.25+i/2)
        s.walls(U0-1.8,U0+0.7,v-2.6,v+2.6,0,11.4)
        s.box(U0-2.15,U0+0.7,v-3.0,v+3.0,11.4,11.8,mat='roof')
        for dv in (-2.35,-0.8,0.8,2.35): s.box(U0-2.02,U0-1.62,v+dv-0.20,v+dv+0.20,0,11.4,mat='trim')  # square columns/slats
        for b in (1.5,4.8,8.1): s.win(((U0-1.8,v-1.7),(U0-1.8,v+1.7)),0.5,2.9,b,b+1.9)  # tri-part Chicago windows
        for h in (3.65,6.95): s.box(U0-1.95,U0-1.6,v-2.6,v+2.6,h,h+0.32,mat='trim')
    s.walls(U0-1.25,U0+0.7,CV-3.1,CV+3.1,0,11.4)  # central protruding front extension
    s.win(((U0-1.25,CV-1.1),(U0-1.25,CV+1.1)),0.5,1.7,0.2,3.4,'door')
    for b in (4.8,8.1): s.win(((U0-1.25,CV-1.7),(U0-1.25,CV+1.7)),0.5,2.7,b,b+1.9)
    s.box(U0-0.28,U1+0.28,V0-0.28,V1+0.28,11.4,11.82,mat='roof')  # eaves project ~3 ft
    s.brackets(((U0-0.15,V0+1.5),(U0-0.15,V1-1.5)),11.35,n=14)
    s.seg((U0+0.62,V1-1.2),(U0+0.62,V0+1.2),3.85,4.25,mat='trim',off=0.10)  # polychrome first-floor band
    for i in range(16):  # undulating band below cornice, west
        v=V0+1.4+i*(Dp-2.8)/15; s.box(U0+0.42,U0+0.78,v-0.42,v+0.42,10.55+(0.22 if i%2 else 0),10.95+(0.22 if i%2 else 0),mat='accent')

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + raised basement eave 11.4, cornice 11.950000000000001, chimney 12.9; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
