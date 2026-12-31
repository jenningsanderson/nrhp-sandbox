#!/usr/bin/env python3
"""Pike House (85001318), NH 10, Goshen. Evidence read/viewed: NPS nomination Text Section 7 + Photos PDF p.1. c.1812 1.5-story plank cape, aluminum siding (white in photo), granite foundation, gable; main 45x26ft 5x2 bays, central door rectangular sidelights, picture windows replacing paired sash each side, brick chimney off-centre rear slope + modern exposed rear chimney, small porch cement floor/steps; ell+connected garage 39x22ft from north elevation; cottage/playhouse separate. Photo: white main right, garage/ell left, light roof, porch at door.
MATCH: Chosen e4170f4a 189.7m2 dist28.4 score11.6, 25-50m with convergence assumptive identity_held: area almost exactly nomination main+ell/garage (45x26+39x22ft=189m2), complex length ~23.6m vs combined 25.6m, east-side Route 10 second house S of Brook Rd; rejected fa0d8e7e 192.9m2 40.6m (Burford main+ell cluster, west side). Anchor=footprint ring vertex-mean, never NRHP point [-72.14739330299994, 43.30038519500005].
Frame: u at 125.1deg, explicit blocks in build(); front/openings per evidence. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001318"; NAME="Pike House"; GERS="e4170f4a-8ded-4583-9e8b-3093b67e304a"
ANG=125.1; EAVE=3.3; TOTAL=6.7
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.58, 0.56, 0.52, 1]; ACCENT=[0.3, 0.29, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-72.1477515625, 43.3006399125)
FOOTPRINTS=[{"gersId": "e4170f4a-8ded-4583-9e8b-3093b67e304a", "version": 2, "outline": [[-72.1477757, 43.3007529], [-72.1478401, 43.3007197], [-72.1477623, 43.3006455], [-72.1478347, 43.3006162], [-72.1477355, 43.3005128], [-72.147655, 43.3005577], [-72.1477301, 43.3006377], [-72.1476791, 43.3006768], [-72.1477757, 43.3007529]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000002fa93528750952c0add62e127fa6454064a25236760952c0a861aefb7da645403b8501f0740952c044183f8d7ba64540b26dac1f760952c0ebd275977aa64540533d997f740952c0c303143477a64540d105f52d730952c0ce07baac78a64540a108f368740952c0ebb8d04b7ba6454060330a93730952c03d55cf937ca645402fa93528750952c0add62e127fa64540",-72.1477515625,43.3006399125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing: footprint-rooted blocks, gable roofs per nomination/photo
    s.walls(-12.0,1.7,-4.0,4.0,0,3.3)
    s.roof_gable(-12.0,1.7,-4.0,4.0,3.3,6.7,axis="u",over=0.32)
    s.walls(1.7,11.3,-3.4,3.3,0,3.0)
    s.roof_gable(1.7,11.3,-3.4,3.3,3.0,5.9,axis="u",over=0.32)
    # Stage 2 openings/features per Section 7/photo bay rhythm
    s.win(((-12.0,-4.0),(1.7,-4.0)),0.5,1.15,0.25,2.6,'door')
    s.win(((-12.0,-4.0),(1.7,-4.0)),0.24,1.9,1.0,2.6)
    s.win(((-12.0,-4.0),(1.7,-4.0)),0.76,1.9,1.0,2.6)
    s.win(((1.7,-3.4),(11.3,-3.4)),0.35,2.7,0.1,2.5,'door')
    s.win(((1.7,-3.4),(11.3,-3.4)),0.75,1.0,0.2,2.5,'door')
    s.win(((1.7,-3.4),(11.3,-3.4)),0.92,0.8,1.05,2.5)
    s.win(((-12.0,4.0),(-12.0,-4.0)),0.5,0.85,1.0,2.6)
    s.win(((-12.0,4.0),(-12.0,-4.0)),0.5,0.7,3.9,5.0)
    s.win(((11.3,-3.4),(11.3,3.3)),0.5,0.85,1.0,2.5)
    s.win(((11.3,3.6),(-12.0,3.6)),0.2,0.85,1.0,2.55)
    s.win(((11.3,3.6),(-12.0,3.6)),0.45,0.85,1.0,2.55)
    s.win(((11.3,3.6),(-12.0,3.6)),0.7,0.85,1.0,2.55)
    s.win(((11.3,3.6),(-12.0,3.6)),0.9,0.85,1.0,2.55)
    # Stage 3 materials/refinement: chimneys, foundation/eave bands, porch/steps
    s.chimney(-7.2,1.6,3.3,7.4,w=0.85,mat='accent')
    # Stage 5: modern exposed rear chimney at chimney scale (was tower-like 0.9x0.55x5.2 box)
    s.box(-3.25,-2.65,4.0,4.35,0,4.6,mat='accent'); s.box(-3.35,-2.55,3.98,4.45,4.6,4.75,mat='trim')
    s.band(-12.0,1.7,-4.0,4.0,0,0.55,mat='trim',off=0.07)
    s.band(1.7,11.3,-3.4,3.3,0,0.5,mat='trim',off=0.07)
    # Stage 6: porch reduced to documented evidence only - small cement floor/steps, no roof/brackets/columns (stage-5 gabled porch was invented-looking); ell/garage inline orientation caveat stands
    s.box(-6.5,-3.8,-5.15,-4.0,0,0.25,mat='trim')  # cement porch floor
    s.box(-6.5,-6.32,-5.15,-4.0,0,0.55,mat='trim'); s.box(-3.98,-3.8,-5.15,-4.0,0,0.55,mat='trim')  # low cement cheek walls
    s.win(((-12.0,-4.0),(1.7,-4.0)),0.442,0.35,0.7,2.5); s.win(((-12.0,-4.0),(1.7,-4.0)),0.558,0.35,0.7,2.5)  # rectangular sidelights
    s.steps(((-12.0,-4.0),(1.7,-4.0)),0.5,w=1.9,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 6.7m from 1.5-story (Giffin 1-story) form, nomination dimensions and photo roof pitch; Overture height not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
