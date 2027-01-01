#!/usr/bin/env python3
"""Avon Apartments (961 Twenty-fifth St., Ogden).
Evidence: 1908 Avon, remodeled 1915: 3-story rusticated sandstone facade Romanesque/Prairie, flat roof, four projecting vestibule/stairway entrances, segmental-arched leaded windows main level, flat-arched fancy windows, four Prairie porches with stucco columns/fancy capitals + wide cantilevered flat eaves, sunken plaza stairs to subterranean level, stucco sides/back, rear frame porches, duplex+garages contributing (not modelled). Photo p.1: north front, four porch towers, exterior stairs.
MATCH: Point-in-footprint score 90, 433 m2/26x22 m; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm. Gaps/inference
labelled in README. Panelized walls, dark accent openings."""
import math, sys
from pathlib import Path
REF="87002158"; NAME='Avon Apartments'; GERS="9ebf7531-ddac-49cc-8045-13d2eafb3f6e"
ANG=0; EAVE=10.4; TOTAL=11.9
WALL=[0.68, 0.62, 0.54, 1]; ROOF=[0.28, 0.25, 0.24, 1]; ACCENT=[0.11,0.13,0.16,1]; TEXTURE="brick"
ANCHOR=(-111.95467299,41.22019906)
FOOTPRINTS=[
 {'gersId': '9ebf7531-ddac-49cc-8045-13d2eafb3f6e', 'version': 3, 'outline': [[-111.9547322, 41.2202625], [-111.9547315, 41.2202818], [-111.9547781, 41.2202827], [-111.9547788, 41.220263], [-111.9548119, 41.2202633], [-111.9548269, 41.2202635], [-111.9548274, 41.2202373], [-111.9548124, 41.2202372], [-111.9548142, 41.22014], [-111.9547833, 41.2201396], [-111.9547851, 41.220093], [-111.9547385, 41.220092], [-111.9547367, 41.2201391], [-111.95472, 41.2201389], [-111.9547212, 41.2200918], [-111.9546734, 41.2200911], [-111.9546723, 41.2201384], [-111.9546572, 41.2201383], [-111.9546595, 41.2200921], [-111.9546115, 41.2200907], [-111.9546091, 41.2201378], [-111.9545945, 41.2201376], [-111.9545961, 41.2200911], [-111.954551, 41.2200902], [-111.9545494, 41.2201371], [-111.9545432, 41.2201371], [-111.9545413, 41.2202401], [-111.9545316, 41.2202399], [-111.9545302, 41.2202796], [-111.9545445, 41.2202799], [-111.9545895, 41.2202808], [-111.9545902, 41.220261], [-111.9546028, 41.2202611], [-111.9546018, 41.2202811], [-111.9546498, 41.2202825], [-111.9546509, 41.2202616], [-111.9546693, 41.2202618], [-111.9546688, 41.2202814], [-111.9547166, 41.2202821], [-111.954717, 41.2202623], [-111.9547322, 41.2202625]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000290000000adc15551afd5bc08104c58f319c4440813d26521afd5bc0b773ab31329c4440f89b9a151bfd5bc0f22f3839329c4440813a8a181bfd5bc06ac2f693319c444039155fa31bfd5bc028017b96319c4440d43549e21bfd5bc052802898319c4440c81462e41bfd5bc0ff6d60bc309c44402df477a51bfd5bc06aae89bb309c444069b004ad1bfd5bc04e452a8c2d9c444016116a2b1bfd5bc0fb46cf882d9c444051cdf6321bfd5bc00d8ae6012c9c4440db6e826f1afd5bc03d0e83f92b9c44409fb2f5671afd5bc012899d842d9c44409335ea211afd5bc0e909f0822d9c444010b3f2261afd5bc0138fd5f72b9c44401dd7755e19fd5bc00152f6f12b9c44406ab9d85919fd5bc0014cbe7e2d9c44400539831a19fd5bc06c8ce77d2d9c444035d4282419fd5bc0d2cd59fa2b9c4440ac38d55a18fd5bc0ae539bee2b9c4440b23dc45018fd5bc084ceb5792d9c4440419c871318fd5bc05a4f08782d9c4440e8983d1a18fd5bc00152f6f12b9c44404dd7135d17fd5bc0c69569ea2b9c4440a7da5d5617fd5bc07291d6732d9c4440a1a75c3c17fd5bc07291d6732d9c44409b8b643417fd5bc04662ddd3309c4440e83fb50b17fd5bc01de32fd2309c4440d602d60517fd5bc0ecfc361f329c4440e884d04117fd5bc0ab3bbb21329c4440b8e68efe17fd5bc0e6f74729329c444041857e0118fd5bc0c9ca2f83319c4440e2aa573618fd5bc05e8a0684319c4440faec253218fd5bc0a536cc2b329c4440828879fb18fd5bc0c9b08a37329c444035a6160019fd5bc046483888319c4440b27f434d19fd5bc070c7e589319c4440bda02a4b19fd5bc06375502e329c4440b17ca7131afd5bc075b22f34329c4440dbfb54151afd5bc05885178e319c44400adc15551afd5bc08104c58f319c4440",-111.95467299,41.22019906)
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
     block(s,U0+0.7,U1-0.7,V0+0.7,V1-0.7,10.4)
     for i in range(4):
      u=U0+Wd*(0.125+i/4)
      s.walls(u-2.1,u+2.1,min(V1-0.7,V1-0.7+1*1.5),max(V1-0.7,V1-0.7+1*1.5),0,10.4)
def openings(s):
     rows(s,((U0+1.6,V1-0.7),(U1-1.6,V1-0.7)),8,1.4,1.5,3.4)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,1.5,3.3)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,1.5,3.3)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),4,1.15,1.5,3.3)
     rows(s,((U0+1.6,V1-0.7),(U1-1.6,V1-0.7)),8,1.4,4.8,6.699999999999999)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,4.8,6.6)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,4.8,6.6)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),4,1.15,4.8,6.6)
     rows(s,((U0+1.6,V1-0.7),(U1-1.6,V1-0.7)),8,1.4,8.1,10.0)
     rows(s,((U1-1.8,V0+0.7),(U0+1.8,V0+0.7)),5,1.15,8.1,9.9)
     rows(s,((U1-0.7,V0+1.8),(U1-0.7,V1-1.8)),4,1.15,8.1,9.9)
     rows(s,((U0+0.7,V1-1.8),(U0+0.7,V0+1.8)),4,1.15,8.1,9.9)
     s.win(((U0+1.6,V1-0.7),(U1-1.6,V1-0.7)),0.5,1.7,0.25,3.1,'door')
     for i in range(4):
      u=U0+Wd*(i+0.5)/4; s.steps(((u-1.4,V1+0.8),(u+1.4,V1+0.8)),0.5,w=2.2,top=0.9,n=4); s.column(u-1.7,V1+0.7,0,7.2,r=0.24,mat='trim'); s.column(u+1.7,V1+0.7,0,7.2,r=0.24,mat='trim'); s.box(u-2.5,u+2.5,V1-0.7,V1+1.1,7.2,7.55,mat='roof')
def refine(s):
     s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,10.4,10.950000000000001,mat='roof')  # deep overhanging cornice, flat roof flat
     s.band(U0+0.6,U1-0.6,V0+0.6,V1-0.6,9.85,10.4,mat='trim',off=0.13)
     s.chimney(CU+Wd*0.28,CV+Dp*0.2,10.0,11.9,w=0.75)  # seated on flat roof
def stage5(s):
    # Avon: four Prairie porch/vestibule towers at full scale, north front
    for i in range(4):
        u=U0+Wd*(i+0.5)/4
        s.walls(u-2.5,u+2.5,V1-0.7,V1+1.7,0,10.4)
        for du in (-2.15,2.15):
            s.column(u+du,V1+1.55,0,10.4,r=0.34,mat='trim')  # stucco porch columns
            s.box(u+du-0.48,u+du+0.48,V1+1.08,V1+2.02,6.75,7.15,mat='trim')  # fancy capitals
        for h in (3.55,6.95,10.4): s.box(u-3.0,u+3.0,V1-0.7,V1+2.25,h,h+0.38,mat='roof')  # cantilevered flat eaves
        s.win(((u-1.1,V1+1.7),(u+1.1,V1+1.7)),0.5,1.6,0.2,3.2,'door')
        s.steps(((u-1.6,V1+2.0),(u+1.6,V1+2.0)),0.5,w=2.8,top=1.0,n=5)  # sunken-plaza exterior stairs
        s.rail(((u-2.7,V1+2.1),(u-2.7,V1+0.4)),0.2,1.15,n=5); s.rail(((u+2.7,V1+0.4),(u+2.7,V1+2.1)),0.2,1.15,n=5)
        s.win(((u-1.5,V1+1.7),(u+1.5,V1+1.7)),0.5,2.3,4.7,6.7,'arch')  # leaded segmental window
        s.win(((u-1.5,V1+1.7),(u+1.5,V1+1.7)),0.5,2.3,8.0,9.95)

def build():
    if not getattr(Builder,'_ut16_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut16_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    massing(s); openings(s); refine(s); stage5(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'3 stories + raised basement eave 10.4, cornice 10.950000000000001, chimney 11.9; flat roof flat.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
