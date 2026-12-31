#!/usr/bin/env python3
"""Windswept Acres-Powers House (85001325), NH 31, Goshen.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF. c.1800 1.5-story gable cape 7x2 bays, stone foundation concrete-faced, asbestos shingles, off-center 4-panel door plain surround 4-pane transom, 6/6 sash, two interior chimneys on front slope (larger left of center, smaller south), 12x18ft 2x3-bay south section, enclosed shed porch rear/east, breezeway north to 2-car garage. Photo: long west front in snow, large chimney, gable end south.
MATCH: Chosen 91f9b3d1 score30.0 polygon-overlap in 48-acre parcel (dist184.8m to parcel point) area109.8m2 12x9.3m long axis N-S matching 7-bay west front; assumptive identity_held. Rejected e8e4dc78 immediately north = garage via breezeway per nomination, 09db3472 218m2 north separate complex.
Frame: u at 83.7deg from east, v=u+90deg; anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001325"; NAME="Windswept Acres-Powers House"; GERS="91f9b3d1-3aa5-434f-9708-d61d1ff02c48"
ANG=83.7; EAVE=3.4; TOTAL=6.8
WALL=[0.56, 0.53, 0.49, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.24, 0.23, 0.22, 1]; TEXTURE="shingle"  # Stage 5: darkened asbestos-shingle walls to photo tone
ANCHOR=(-72.1201071,43.2586807)
FOOTPRINTS=[{'gersId': '91f9b3d1-3aa5-434f-9708-d61d1ff02c48', 'version': 2, 'outline': [[-72.1200581, 43.2586226], [-72.1200423, 43.2587299], [-72.1201561, 43.2587387], [-72.1201718, 43.2586315], [-72.1200581, 43.2586226]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ac472b08af0752c0d5809c8b1aa14540be28e6c5ae0752c0a97fb50f1ea145408efa35a3b00752c0d35a87591ea14540b1b90fe5b00752c0931b45d61aa14540ac472b08af0752c0d5809c8b1aa14540",-72.1201071,43.2586807)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6,6,-1,4.6,0,3.4); s.roof_gable(-6,6,-1,4.6,3.4,6.8,axis='u',over=.35)
    s.walls(-6,-3.5,-3.2,4.6,0,3.1)  # south section (12x18ft, southern end, protruding rearward)
    s.roof_shed_v(-6,-3.5,-3.2,-1.0,2.55,3.25,over=.1)  # stage6: south shed roof ends at main rear wall with fascia, no plane crossing rear porch roof
    s.walls(-3.5,6,-4.6,-1,0,2.35); s.roof_shed_v(-3.35,6,-4.6,-1,1.95,2.7,over=.12)  # stage6: rear enclosed-porch roof lowered/clear of south roof, junction flashing strip below
    F=((-6,4.6),(6,4.6))
    for u in (-4.8,-3.2,-1.6,0,3.2,4.8): s.win(F,(u+6)/12,.85,.9,2.55)
    s.win(F,7.6/12,1.0,0,2.45,'door'); s.win(F,7.6/12,1.0,2.5,2.85)
    for seg in (((-6,4.6),(-6,-3.2)),((6,-1),(6,4.6))):
        for t in (.3,.7): s.win(seg,t,.8,.9,2.5)
        s.win(seg,.5,.65,3.8,5.1)
    for t in (.2,.5,.8): s.win(((-3.5,-4.6),(6,-4.6)),t,.8,.9,2.2)
    for t in (.3,.7): s.win(((-6,-3.2),(-3.5,-3.2)),t,.75,.9,2.4)  # south-section rear windows, regular
    s.chimney(-1.2,2.6,5.6,7.6,1.0,mat='accent'); s.chimney(-4.4,2.6,5.6,7.2,.7,mat='accent')
    s.band(-6,6,-1,4.6,0,.55,mat='accent',off=.07)
    s.box(-6,-3.5,-3.32,-3.2,2.3,2.58,mat='trim')  # stage6: south shed fascia
    s.box(-3.35,6,-4.72,-4.6,1.72,1.98,mat='trim')  # rear porch fascia
    s.box(-3.58,-3.35,-4.6,-1.0,0,2.7,mat='trim')  # junction flashing post between south section and rear porch
    s.steps(F,7.6/12,w=1.6,top=.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1.5-story knee-wall cape eave/ridge from photo; no Overture height used except as noted.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
