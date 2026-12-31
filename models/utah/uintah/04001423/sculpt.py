#!/usr/bin/env python3
"""Washington School--Vernal LDS Relief Society Hall (270 North 500 West, Vernal).
Evidence: Washington School / Vernal LDS Relief Society Hall (1895): rectangular temple-form soft-fired brick building, gable end west to street, sandstone foundation, wood-shingle roof later corrugated metal, four regularly placed arched openings north (windows) and south (three windows+door), no east openings, chimney on ridge between large room and two small west entrance rooms, arched drip moldings. Log outbuilding and non-contributing residence/workshop/sheds not modelled.
MATCH: REASSIGNED: top candidate 3d0a52d3 (279 m2, west across 500 West) rejected as across-street building; chosen cf9c3d86 (126 m2, 13.4x9.5 m, 17.9 m) east of street, long axis E-W with west gable, size-convergent with one-room school. Identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="04001423"; NAME='Washington School--Vernal LDS Relief Society Hall'; GERS="cf9c3d86-699d-4906-ae61-3bf6af33a47b"
ANG=0; EAVE=4.4; TOTAL=7.2
WALL=[0.62, 0.42, 0.3, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-109.53749920000001, 40.459516550000004)
FOOTPRINTS=[
 {'gersId': 'cf9c3d86-699d-4906-ae61-3bf6af33a47b', 'version': 1, 'outline': [[-109.5374201, 40.4595579], [-109.5375783, 40.4595599], [-109.5375783, 40.4594742], [-109.5374201, 40.4594742], [-109.5374201, 40.4595579]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a36d461765625bc0298f13cbd23a44408462d0ae67625bc0ca86dadbd23a44408462d0ae67625bc08a2df30cd03a4440a36d461765625bc08a2df30cd03a4440a36d461765625bc0298f13cbd23a4440",-109.53749920000001,40.459516550000004)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-6.6997,6.6997,-4.6814,4.7919,0,0.7,mat='trim')  # sandstone foundation
    s.walls(-6.4997,6.4997,-4.4814,4.5919,0.7,4.4)
    s.roof_gable(-6.4997,6.4997,-4.4814,4.5919,4.4,7.2,axis='u',over=0.45)  # ridge E-W, gable west
    # east end left blank (no openings, per nomination); storage lean-to removed in stage 5
    W((-6.4997,4.5919),(6.4997,4.5919),[0.16,0.39,0.61,0.84],1.15,1.25,3.85,'arch')  # four north arched windows, exact count
    W((6.4997,-4.4814),(-6.4997,-4.4814),[0.16,0.39,0.61],1.15,1.25,3.85,'arch')  # three south arched windows + door below
    W((6.4997,-4.4814),(-6.4997,-4.4814),[0.86],1.1,0.7,3.2,'door')  # south door
    W((-6.4997,4.5919),(-6.4997,-4.4814),[0.28,0.72],1.1,0.7,3.2,'door')  # two west entrance-room doors
    s.band(-6.4997,6.4997,-4.4814,4.5919,4.15,4.45,mat='trim',off=0.08)  # boxed cornice
    s.chimney(-3.4997,0,6.2,7.8,0.8,mat='wall')  # ridge chimney
    s.steps(((-6.4997,4.5919),(-6.4997,-4.4814)),0.28,w=1.6,top=0.7,n=3); s.steps(((-6.4997,4.5919),(-6.4997,-4.4814)),0.72,w=1.6,top=0.7,n=3)
    for u in (-4.42,-1.43,1.56,4.55): s.box(u-0.78,u+0.78,4.5,4.78,3.88,4.14,mat='trim')  # arched drip moldings, north
    for u in (4.42,1.43,-1.56): s.box(u-0.78,u+0.78,-4.66,-4.38,3.88,4.14,mat='trim')  # drip moldings, south
    s.box(-6.85,-6.42,-4.85,4.95,4.18,4.52,mat='trim'); s.box(-6.8,-6.45,-0.18,0.18,5.6,6.7,mat='trim')  # temple-form west gable cornice/king trim
    s.box(-6.7,6.7,-0.16,0.16,7.12,7.34,mat='roof')  # corrugated-metal ridge cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4/ridge 7.2 m from photo proportion (tall one-story temple form); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
