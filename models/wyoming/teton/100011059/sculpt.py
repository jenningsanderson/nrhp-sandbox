#!/usr/bin/env python3
"""John Clymer Residence, 7255 N Rachel Way, Teton Village
(100011059).
Evidence read/seen: NPS nomination Text/Photos are not digitized
(pdfhost returned a placeholder image 2026-12-31, not cached as a
PDF). Substitute sources read: NPS weekly list / Teton County
listing summary (1969 home and studio designed by John Clymer,
Mid-century modern and Swiss chalet mix popular in American ski
resorts) and rental listings for the same address (great room with
floor-to-ceiling stone fireplace, enormous windows, wood-panelled
ceilings, two wood-burning fireplaces, primary-bedroom private
balcony, stone floors). Exterior detail beyond chalet form, balcony,
large glazing and stone chimneys is inferred and labelled as such.
Match: top candidate 4a32a75f v3 (point-in-footprint, 247.3 m2,
height 4.88 m, irregular 23.0x20.3 m outline). footprintProblem:
none. Local frame u=east, v=north; origin = footprint ring
vertex-mean, never NRHP point. No arguments; writes candidate.gltf and
rounds/stage-5.gltf (rounds/stage-1..3 preserved). No generic
generator, no photo textures, no Mapillary. Stage 5 (judge mean 2.60): roof lowered/reconciled, balcony in
wood tones with structure, stone chimneys enlarged, siding/stone
contrast and studio-wing identity strengthened; exterior detail
remains inferred (no photo/nomination in cache). Held pending
re-judge."""
FOOTPRINTS=[{'gersId': '4a32a75f-fb9c-40c3-ab94-647ad40e0377', 'version': 3, 'outline': [[-110.8333418, 43.5858062], [-110.8332932, 43.5857491], [-110.8331524, 43.585812], [-110.8330928, 43.5858385], [-110.833149, 43.5859046], [-110.8332048, 43.5858797], [-110.8332496, 43.5859325], [-110.8333784, 43.585875], [-110.8333259, 43.5858133], [-110.8333418, 43.5858062]]}]
import sys
from pathlib import Path
REF="100011059"; NAME="John Clymer Residence"
GERS="4a32a75f-fb9c-40c3-ab94-647ad40e0377"
ANG=0; EAVE=3.7; TOTAL=6.1
WALL=[0.5, 0.38, 0.27, 1]; ROOF=[0.28, 0.24, 0.22, 1]; ACCENT=[0.15, 0.2, 0.25, 1]
TEXTURE="clapboard"
ANCHOR=(-110.8332431, 43.58584565555556)
WKB="0103000000010000000a000000f258d87855b55bc0a36593b2fbca4540ab7e00ad54b55bc0aa1496d3f9ca45405fa5715e52b55bc05bcd3ae3fbca45401ea2766451b55bc06d1e87c1fcca45407dec2e5052b55bc0b9c903ecfeca4540b2b7393a53b55bc0f571231bfeca4540ed5921f653b55bc0ee940ed6ffca4540574c5b1256b55bc0a245b6f3fdca45403ada273655b55bc0ea8722eefbca4540f258d87855b55bc0a36593b2fbca4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=(0.5,-0.5)
    def winx(y,x,w,h0,h1,kind="rect"):
        s.win(((x-w/2-0.7,y),(x+w/2+0.7,y)),0.5,w,h0,h1,kind)
    def winy(x,y,w,h0,h1,kind="rect"):
        s.win(((x,y-w/2-0.7),(x,y+w/2+0.7)),0.5,w,h0,h1,kind)
    # Stage 1 massing: exact irregular outline prism (home + studio),
    # steep Swiss-chalet gable with broad overhangs over the main
    # volume, lower gable over the east studio wing, south balcony.
    s.prism([(p[0],p[1]) for p in PTS],0,EAVE,mat="wall")
    s.roof_gable(-9.6,8.2,-7.6,7.4,EAVE,6.1,axis="u",over=0.55)  # stage-5: was 7.4/over 0.85, roof dominated; Overture 4.88 m treated as eave/mean-scale, not verified ridge
    s.roof_gable(6.8,12.0,-3.4,3.2,3.35,5.0,axis="u",over=0.45)
    s.box(-1.2,3.8,-9.35,-7.35,2.5,2.78,"wall")      # balcony deck, wood tone (stage-5)
    s.chimney(2.6,0.6,5.0,6.95,w=1.4,mat="trim")      # great-room stone stack, enlarged (stage-5)
    s.chimney(-5.6,1.8,4.6,6.55,w=1.15,mat="trim")    # second stone fireplace, enlarged
    # Stage 2 openings/features: enormous great-room glazing south,
    # studio windows east, entry, balcony door/rail, bedroom windows.
    # Glazing follows the diagonal south-east outline edge.
    for tt in (0.3,0.52,0.74):
        s.win(((-3.8,-10.4),(7.0,-3.9)),tt,2.1,0.45,3.4)
    s.win(((-3.8,-10.4),(7.0,-3.9)),0.1,1.15,0.15,2.55,"door")
    for y in (-1.8,1.2): winy(11.55,y,2.2,0.6,3.1)  # studio glazing enlarged
    winy(-8.35,-0.6,1.7,1.0,2.8)
    for x in (-4.5,0.5,5.0): winx(6.35,x,1.6,1.05,2.85)
    s.win(((-3.8,-10.4),(7.0,-3.9)),0.52,1.3,2.78,3.55,"door")
    for x in (-3.2,-1.2,1.2,3.6): s.column(x,-9.1,0,2.55,r=0.17,mat="wall")
    s.rail(((-1.15,-9.25),(3.75,-9.25)),2.78,3.75,n=10)
    s.steps(((-4.4,-9.9),(-2.4,-8.8)),0.5,w=1.9,top=0.3,n=2)
    # Stage 3 materials/refinement: horizontal wood-siding bands
    # (clapboard texture carries the brown colour), stone foundation
    # band, exposed rafter/purlin ends under the broad chalet eaves,
    # balcony brackets.
    s.seg((-6.5,6.35),(6.5,6.35),0,0.6,"accent",off=0.06)
    for k in range(1,7):
        hh=0.5*k+0.35
        s.seg((-6.5,6.35),(6.5,6.35),hh,hh+0.08,"accent",off=0.03)
        s.seg((-3.8,-10.4),(7.0,-3.9),hh,hh+0.08,"accent",off=0.03)
    for x in range(-9,9,2):
        s.box(x-0.11,x+0.11,-8.35,-7.45,EAVE-0.32,EAVE-0.1,"accent")
        s.box(x-0.11,x+0.11,7.25,8.15,EAVE-0.32,EAVE-0.1,"accent")
    for x in (-3.0,0.2,3.4):
        s.box(x-0.14,x+0.14,-9.25,-7.45,2.05,2.55,"accent")

    # Stage-5 materials: stone chimney coursing, taller stone
    # foundation, stronger siding bands incl. studio east face,
    # wood balcony top rail + heavier brackets.
    for (cx,cy,w,h0,h1) in ((2.6,0.6,1.4,5.0,6.95),(-5.6,1.8,1.15,4.6,6.55)):
        hh=h0+0.35
        while hh<h1-0.2:
            s.box(cx-w/2-0.05,cx+w/2+0.05,cy-w/2-0.05,cy+w/2+0.05,hh,hh+0.09,"accent"); hh+=0.42
    s.seg((-3.8,-10.4),(7.0,-3.9),0,0.85,"accent",off=0.07)
    s.seg((-6.5,6.35),(6.5,6.35),0,0.85,"accent",off=0.07)
    for k in range(1,8):
        hh=0.42*k+0.3
        s.seg((11.55,-3.2),(11.55,3.0),hh,hh+0.09,"accent",off=0.04)
        s.seg((-3.8,-10.4),(7.0,-3.9),hh,hh+0.09,"trim",off=0.025)
    s.box(-1.2,3.8,-9.38,-9.18,3.68,3.82,"wall")   # balcony top rail
    for x in (-0.9,0.4,1.7,3.0):
        s.box(x-0.07,x+0.07,-9.32,-9.2,2.78,3.72,"wall")
    for x in (-3.0,0.2,3.4):
        s.box(x-0.18,x+0.18,-9.3,-7.4,1.95,2.55,"wall")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "1969 Mid-century modern / Swiss chalet home and studio; eave 3.7 m, ridge 6.1 m stage-5 (was 7.4; Overture height 4.88 m unexplained/eave-scale, unverified); pending re-judge (stage-3 mean 2.60).", photo_credit="Substitute sources (NPS nomination not digitized)")
if __name__=="__main__":
    import shutil
    (HERE/"rounds").mkdir(exist_ok=True)
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"heldReason":"stage-5 pending re-judge"}))
    shutil.copyfile(HERE/"candidate.gltf",HERE/"rounds"/"stage-5.gltf")
