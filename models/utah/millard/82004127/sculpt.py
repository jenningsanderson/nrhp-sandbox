#!/usr/bin/env python3
"""Millard Academy (Off US 6 50, Hinckley).
Evidence: 2.5-story brick Millard Academy, Craftsman/Romanesque: wide overhang bellcast gable main N-S rectangle, half-timbered gable sections N/S, brackets, rusticated stone basement, raised rough-brick bands/corbelling, round-arch entrance, symmetrical facade, rear 2.5-story hip extension + one-story side wings, multi-pane windows regular. NPS Text Sec.7 + Photos viewed.
MATCH: Score 35.0 margin over 21.7, 5.0m, 971.6m2 trace includes wings/rear; strong match. Gymnasium candidate 54611610 is separate record south, not used here (dup-GERS check).
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="82004127"; NAME='Millard Academy'; GERS="5e743fec-0d85-4499-90f2-abb37929c9c6"
ANG=0; EAVE=8.6; TOTAL=11.4
WALL=[0.58, 0.3, 0.22, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.66931453333332, 39.326489466666665)
FOOTPRINTS=[
 {'gersId': '5e743fec-0d85-4499-90f2-abb37929c9c6', 'version': 5, 'outline': [[-112.6692827, 39.3266038], [-112.6695137, 39.3266068], [-112.6695207, 39.3263148], [-112.6691457, 39.3263098], [-112.6691397, 39.3265498], [-112.6692847, 39.3265518], [-112.6692827, 39.3266038]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d4111b87d52a5cc0eadf3f27cea94340556efd4fd92a5cc05b536a40cea94340af9f596dd92a5cc0b319f1aec4a9434094707c48d32a5cc0a1aeff84c4a9434023fd512fd32a5cc0f7c14362cca94340a58d7e8fd52a5cc097b90a73cca94340d4111b87d52a5cc0eadf3f27cea94340",-112.66931453333332,39.326489466666665)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-17.8,15.1,-19.9,13.0  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a+6,b-6,c,d,0,1.6,mat='trim'); s.walls(a+6,b-6,c,d,1.6,8.6)
    s.roof_gable(a+6,b-6,c,d,8.6,11.4,axis='v',over=0.8)
    s.walls(b-6,b,c+8,d-8,0,4.2); s.roof_hip(b-6,b,c+8,d-8,4.2,6.0,2.4,over=0.5)
    s.walls(a,a+6,c+8,d-8,0,4.2); s.roof_hip(a,a+6,c+8,d-8,4.2,6.0,2.4,over=0.5)
    # identity: openings/features

    W(((a+6,c),(a+6,d)),[.5],2.0,0.8,4.6,'arch')
    for seg in [((a+6,c),(a+6,d)),((b-6,d),(b-6,c))]:
        W(seg,[.14,.3,.7,.86],1.25,2.2,5.0); W(seg,[.14,.3,.5,.7,.86],1.25,5.8,8.0)
    for seg in [((a+6,d),(b-6,d)),((b-6,c),(a+6,c))]:
        W(seg,[.25,.5,.75],1.2,2.2,5.0); W(seg,[.35,.5,.65],0.9,9.2,10.4)
    for seg in [((b,c+8),(b,d-8)),((a,d-8),(a,c+8))]: W(seg,[.3,.5,.7],1.1,1.4,3.8)
    # materials/refinement

    for h0,h1 in [(5.25,5.6),(8.15,8.6)]: s.band(a+6,b-6,c,d,h0,h1,mat='accent',off=0.16)
    s.brackets(((a+5.6,c),(a+5.6,d)),8.3,n=14); s.brackets(((b-5.6,c),(b-5.6,d)),8.3,n=14)
    s.seg((a+6,d+0.05),(b-6,d+0.05),8.6,11.0,'trim',0.02); s.seg((a+6,c-0.05),(b-6,c-0.05),8.6,11.0,'trim',0.02)
    s.chimney(0,d-4,10.4,12.0,0.95,mat='accent')
    s.steps(((a+6,c),(a+6,d)),0.5,w=2.6,top=0.9,n=5)
    # Stage 5: north facade hierarchy - half-timber gable, round-arch entry, dense multi-pane
    s.seg((a+6,d+0.12),(b-6,d+0.12),8.55,11.25,'accent',0.05)
    for t in [.2,.4,.6,.8]:
        u=a+6+(b-a-12)*t; s.box(u-0.14,u+0.14,d-0.05,d+0.22,8.6,10.6,mat='trim')
    s.box(a+5.4,b-5.4,d-0.3,d+0.35,8.25,8.7,mat='trim'); s.brackets(((a+5.8,d+0.3),(b-5.8,d+0.3)),8.25,n=14)
    W(((a+6,d),(b-6,d)),[.5],1.15,9.0,10.5,'arch')
    for seg in [((a+6,d),(b-6,d)),((b-6,c),(a+6,c))]:
        W(seg,[.12,.38,.62,.88],1.15,2.2,5.0); W(seg,[.12,.38,.62,.88],1.15,5.8,8.0)
    W(((a+6,c),(a+6,d)),[.5],2.2,0.7,4.8,'arch')
    s.band(a+6,b-6,c,d,0,1.65,mat='accent',off=0.18)
    s.steps(((a+6,d),(b-6,d)),0.5,w=2.8,top=0.9,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m, ridge 11.4 from photos; Overture height 7.5 approx eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
