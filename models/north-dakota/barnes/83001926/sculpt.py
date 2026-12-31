#!/usr/bin/env python3
"""Rudolf Hotel, Central Ave. and 2nd St., Valley City.
Evidence: Rudolf Hotel (1907), Central Ave & 2nd St, Valley City. Section 7 + Photos 1-3: three-story Classical Revival brick, 100ft frontage west on Central + 100ft south on Second, red pressed brick street facades, yellow brick alley elevations, brick corbels/stone ledge between floors, Doric pilasters two stories with stone capitals, wide painted metal cornice/dentils, parapet recessed panels/stone coping, paired upper windows, ground retail/hotel entrance west centre. Footprint 32.6x45.8m (frontages exceed 100ft due merged rear), assumptive nearest 7.3m; u east, front west/south.
Match: assumptive nearest 7.3m (score 32.7); corner plan/frontages converge. GERS ccf67a97-fa6d-4dc1-955e-8e00813f01b6 v2, score 32.7, 7.3m from NRHP point, 1418.9m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.0026729, 46.922603699999996), never the NRHP point. Frame u at 2deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='83001926'; NAME='Rudolf Hotel'; GERS='ccf67a97-fa6d-4dc1-955e-8e00813f01b6'
ANG=2; EAVE=12.8; TOTAL=13.8
WALL=[0.55, 0.34, 0.28, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.18, 0.24, 0.3, 1]; TEXTURE='brick'
ANCHOR=(-98.0026729,46.922603699999996)
FOOTPRINTS=[
 {"gersId": 'ccf67a97-fa6d-4dc1-955e-8e00813f01b6', "version": 2, "outline": [[-98.0024752, 46.922811], [-98.002887, 46.9228033], [-98.0028706, 46.9223964], [-98.0024588, 46.9224041], [-98.0024752, 46.922811]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000045c3bd8d288058c0cdb1bcab1e76474059a5f44c2f8058c00812256b1e764740ac472b082f8058c05cf9d115117647409865f448288058c0219969561176474045c3bd8d288058c0cdb1bcab1e764740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-15.8,15.8,-22.6,22.6,0,12.8)
    s.box(-15.8,15.8,-22.6,22.6,12.8,13.05,mat="roof")

def identity(s):
    for seg in [((-15.8,-22.6),(-15.8,22.6)),((-15.8,-22.6),(15.8,-22.6))]:
        row(s,seg,[0.1,0.22,0.34,0.46,0.58,0.7,0.82,0.93],1.5,5.6,8.6)
        row(s,seg,[0.1,0.22,0.34,0.46,0.58,0.7,0.82,0.93],1.5,9.4,12.2)
        row(s,seg,[0.14,0.3,0.7,0.86],2.8,0.8,4.4)
    s.win(((-15.8,-22.6),(-15.8,22.6)),0.5,2.4,0.4,4.4,"door")
    for seg in [((15.8,-22.6),(15.8,22.6)),((15.8,22.6),(-15.8,22.6))]:
        row(s,seg,[0.15,0.35,0.55,0.75,0.92],1.4,5.6,8.6)
        row(s,seg,[0.15,0.35,0.55,0.75,0.92],1.4,9.4,12.2)

def finish(s):
    s.band(-15.8,15.8,-22.6,22.6,12.25,12.85,mat="trim",off=0.16)
    s.band(-15.8,15.8,-22.6,22.6,4.85,5.25,mat="trim",off=0.1)
    for v in range(-20,21,5): s.box(-16.05,-15.65,v-0.4,v+0.4,5.2,12.3,mat="wall")
    for u in range(-14,15,5): s.box(u-0.4,u+0.4,-22.85,-22.45,5.2,12.3,mat="wall")
    s.box(-16.3,-15.9,-2.2,2.2,8.6,10.4,mat="accent")

def refine(s):
    # Doric pilasters, dentilled cornice, ground retail/hotel entry, red/yellow brick split
    s.seg((15.8,-22.6),(15.8,22.6),0,12.8,mat="trim",off=0.04)
    s.seg((15.8,22.6),(-15.8,22.6),0,12.8,mat="trim",off=0.04)
    for v in range(-20,21,5):
        s.box(-16.18,-15.72,v-0.48,v+0.48,5.15,12.35,mat="trim")
        s.box(-16.28,-15.68,v-0.68,v+0.68,11.75,12.35,mat="trim")
        s.box(-16.28,-15.68,v-0.68,v+0.68,5.15,5.75,mat="trim")
    for u in range(-14,15,5):
        s.box(u-0.48,u+0.48,-22.98,-22.52,5.15,12.35,mat="trim")
        s.box(u-0.68,u+0.68,-23.08,-22.48,11.75,12.35,mat="trim")
        s.box(u-0.68,u+0.68,-23.08,-22.48,5.15,5.75,mat="trim")
    s.band(-15.8,15.8,-22.6,22.6,12.3,13.15,mat="trim",off=0.3)
    s.brackets(((-16.05,-22.4),(-16.05,22.4)),12.3,n=29)
    s.brackets(((-15.6,-22.85),(15.6,-22.85)),12.3,n=21)
    s.band(-15.8,15.8,-22.6,22.6,8.75,9.15,mat="trim",off=0.13)
    for v in (-16,-10.5,10.5,16):
        s.box(-16.05,-15.8,v-1.9,v+1.9,0.55,4.55,mat="accent")
        s.box(-16.12,-15.86,v-2.05,v+2.05,4.55,4.95,mat="trim")
    s.box(-16.55,-15.85,-2.5,2.5,0.3,4.85,mat="trim")
    s.box(-16.68,-16.45,-1.55,1.55,0.35,4.45,mat="accent")
    s.box(-17.15,-15.8,-3.1,3.1,4.85,5.18,mat="roof")
    for u in (-10.5,0,10.5):
        s.box(u-1.9,u+1.9,-22.85,-22.6,0.55,4.55,mat="accent")
        s.box(u-2.05,u+2.05,-22.92,-22.66,4.55,4.95,mat="trim")

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/cornice 12.8m three stories, parapet 13.8m; Overture height 10.85m mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
