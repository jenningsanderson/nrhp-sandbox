#!/usr/bin/env python3
"""All Saints' Episcopal Church, 516 N. Central Ave., Valley City.
Evidence: All Saints' Episcopal Church, 516 N Central Ave, Valley City. Section 7 + Photos 1-3: one-story fieldstone Gothic Revival, tan brick trim/quoins, paired pointed-arch windows, jerkin-headed chancel roof east, rose window west nave end, side porch entry west/south, steep wood-shingle gable, buttresses, flat-roofed parish hall addition. Footprint long E-W merged church+hall; church modelled east/central, hall west flat portion. Assumptive nearest 14.8m.
Match: assumptive nearest 14.8m merged footprint; church+hall plan converges. GERS 3b140b27-82fe-4598-af3c-5fb74e0f5635 v2, score 25.2, 14.8m from NRHP point, 266.0m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.00228170000001, 46.928215458333334), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='92001605'; NAME="All Saints' Episcopal Church"; GERS='3b140b27-82fe-4598-af3c-5fb74e0f5635'
ANG=0; EAVE=5.2; TOTAL=10.8
WALL=[0.54, 0.48, 0.42, 1]; ROOF=[0.38, 0.32, 0.26, 1]; ACCENT=[0.22, 0.3, 0.38, 1]; TEXTURE='stone'
ANCHOR=(-98.00228170000001,46.928215458333334)
FOOTPRINTS=[
 {"gersId": '3b140b27-82fe-4598-af3c-5fb74e0f5635', "version": 2, "outline": [[-98.0020041, 46.9281726], [-98.0020066, 46.9282514], [-98.0022873, 46.9282473], [-98.0022872, 46.9282425], [-98.0023368, 46.9282417], [-98.002337, 46.9282462], [-98.002441, 46.9282447], [-98.0024386, 46.9281671], [-98.0023345, 46.9281686], [-98.0023361, 46.9282171], [-98.0022864, 46.9282178], [-98.0022848, 46.9281685], [-98.0020041, 46.9281726]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000004efdcdd5208058c08b05195cce76474013584ae0208058c0adbb1ef1d07647408eaca179258058c0d70cbaced0764740c34c3679258058c0ef2076a6d0764740f2e43f49268058c04824c09fd076474087a4164a268058c071d17fc5d0764740daca4bfe278058c0b997eab8d0764740e0cf3af4278058c091dcf52dce764740c3499a3f268058c049168b3ace76474069465046268058c0420b64d1cf764740704edb75258058c0544843d7cf764740c951256f258058c0b456b439ce7647404efdcdd5208058c08b05195cce764740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-4,21,-4.8,3.6,0,5.2)
    s.roof_gable(-4,21,-4.8,3.6,5.2,9.4,axis="u",over=0.35)
    s.walls(16,21,-4.8,3.6,0,5.6)
    s.roof_hip(16,21,-4.8,3.6,5.6,8.8,2.5)
    s.walls(-12,-4,-5.3,3.4,0,4.4)
    s.box(-12,-4,-5.3,3.4,4.4,4.65,mat="roof")
    s.walls(-4,0,-7,-4.8,0,4.4)
    s.roof_gable(-4,0,-7,-4.8,4.4,6.8,axis="v",over=0.25)

def identity(s):
    row(s,((-4,-4.8),(21,-4.8)),[0.18,0.38,0.58,0.78,0.93],1.3,1.8,4.7,"gothic")
    row(s,((21,3.6),(-4,3.6)),[0.15,0.35,0.55,0.75,0.92],1.3,1.8,4.7,"gothic")
    s.win(((-4,3.6),(-4,-4.8)),0.5,1.7,5.4,7.8,"disc")
    s.win(((-4,-7),(0,-7)),0.5,1.6,0.3,3.2,"door")
    row(s,((-12,-5.3),(-4,-5.3)),[0.25,0.55,0.85],1.3,1.5,3.7,"gothic")
    s.win(((21,-4.8),(21,3.6)),0.5,1.6,1.8,5.2,"gothic")

def finish(s):
    for u in (0,5,10,15):
        s.box(u-0.38,u+0.38,-5.4,-4.7,0,4.2,mat="wall")
        s.box(u-0.38,u+0.38,3.5,4.2,0,4.2,mat="wall")
    s.box(20.7,21.1,-0.9,-0.3,8.8,10.2,mat="trim")
    s.chimney(-8,0,4.65,7.2,0.7,mat="wall")
    s.steps(((-4,-7),(0,-7)),0.5,w=2.0,top=0.45,n=3)

def refine(s):
    # Church/hall differentiation, quoins, rose window, buttress caps (merged trap unchanged)
    s.band(-12,-4,-5.3,3.4,4.15,4.55,mat="trim",off=0.13)
    s.win(((-12,-5.3),(-4,-5.3)),0.5,1.7,0.3,3.3,"door")
    row(s,((-4,3.4),(-12,3.4)),[0.25,0.55,0.85],1.25,1.5,3.7)
    s.win(((-4.15,3.6),(-4.15,-4.8)),0.5,2.15,5.15,7.85,"disc")
    for u,v in ((-4,-4.8),(-4,3.6),(21,-4.8),(21,3.6)):
        for i in range(5): s.box(u-0.38,u+0.38,v-0.38,v+0.38,0.35+i*1.0,0.9+i*1.0,mat="trim")
    for u in (0,5,10,15):
        s.box(u-0.5,u+0.5,-5.5,-4.65,3.85,4.45,mat="trim")
        s.box(u-0.5,u+0.5,3.45,4.3,3.85,4.45,mat="trim")
    s.band(-4,21,-4.8,3.6,0.1,0.8,mat="trim",off=0.11)
    s.box(20.62,21.18,-0.72,-0.48,9.35,10.85,mat="trim")
    s.box(20.72,21.08,-1.12,-0.08,10.15,10.42,mat="trim")

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 5.2m, ridge 9.4m, gable cross 10.8m from Photos; Overture height 4.80m mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
