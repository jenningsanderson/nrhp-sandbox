#!/usr/bin/env python3
"""Adair County Courthouse (84002927), Division St., Stilwell.
Evidence: Section 7 + photo viewed (front, 1983): 1929 three-story approx-rectangular buff brick courthouse with basement, carved stone detailing (curlicues/rosettes/high-relief Indian chief faces in headdress on door frames + parapet), square glass brick upper 3/4 of windows, frieze inscribed Adair County Courthouse with carved Indian heads above, modern metal-framed glass doors/windows, front central portion projects ~2ft, transitional/Art Deco. Photo: tall 2-story upper windows 7 bays + smaller basement/ground windows, raised entry steps.
MATCH: named OSM candidate score 53.4 dist 11.6m name-sim 1.00 chosen over nearer ML fragment (39.6, 0.4m, 241m2, rejected too small/fragment); 28.6x22.0m, margin 13.8. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -6deg, u -12.9..15.7m, v -7.5..14.5m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002927"; NAME='Adair County Courthouse'; GERS="7a3e4c02-3651-4807-909e-277477cfda87"
ANG=-6; EAVE=10.6; TOTAL=11.6
U0=-12.91; U1=15.73; V0=-7.55; V1=14.51
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-94.62918156,35.81424867)
FOOTPRINTS=[{'gersId': '7a3e4c02-3651-4807-909e-277477cfda87', 'version': 1, 'outline': [[-94.6293022, 35.8142024], [-94.6290543, 35.8141691], [-94.6290458, 35.8142108], [-94.6290223, 35.8142077], [-94.6289933, 35.8143498], [-94.6292969, 35.8143906], [-94.6293246, 35.8142548], [-94.6292924, 35.8142504], [-94.6293022, 35.8142024]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004113bc7c46a857c09029c4c837e84140207af76c42a857c0f6f46cb136e84140eaab504942a857c066063b0f38e841401abdbfe641a857c060d339f537e84140cd391d6d41a857c088403f9d3ce84140593e816646a857c0bd9580f33de841405fe4afda46a857c0364e548039e84140c467a15346a857c0a1606b5b39e841404113bc7c46a857c09029c4c837e84140",-94.62918156,35.81424867)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0+0.2,U1-0.2,V0+0.2,V1-0.2,EAVE-0.2,EAVE+0.05,mat='roof')
    s.box(-6,9,V1-0.1,V1+0.65,0,EAVE,mat='wall')  # projecting central front
    for i in range(7):
        t=(i+0.5)/7; s.win((( -6,V1+0.65),(9,V1+0.65)),t,1.35,4.6,9.6)  # tall glass-brick upper windows
    for t in (0.08,0.92): s.win(F,t,1.2,4.6,9.6); s.win(F,t,1.2,1.4,3.6)
    s.win(((-6,V1+0.65),(9,V1+0.65)),0.5,1.8,0.9,3.9,'door')
    for t in (0.18,0.34,0.66,0.82): s.win(((-6,V1+0.65),(9,V1+0.65)),t,1.2,1.4,3.6)
    for seg in (Lf,Rt,Bk):
        for t in (0.2,0.4,0.6,0.8): s.win(seg,t,1.25,4.6,9.4); s.win(seg,t,1.25,1.4,3.6)
    s.band(U0,U1,V0,V1,9.85,10.6,mat='trim',off=0.14)  # inscribed frieze + carved heads band (detail not modelled)
    s.band(U0,U1,V0,V1,4.15,4.5,mat='trim',off=0.09)
    s.box(-7,10,V1+0.55,V1+0.8,10.6,11.3,mat='trim')  # parapet
    s.steps(((-6,V1+0.65),(9,V1+0.65)),0.5,w=3.6,top=0.9,n=4)
    #STAGE5 fix: glass-brick upper lights, carved rosettes/chief panels, frieze
    for i in range(7):  # pale glass-brick upper 3/4 of tall front windows
        t=(i+0.5)/7; s.win(((-6,V1+0.78),(9,V1+0.78)),t,1.2,6.1,9.6,mat='trim')
    for i in range(9):  # rosettes along frieze
        u=U0+2+i*(U1-U0-4)/8; s.win(((u-0.5,V1+0.32),(u+0.5,V1+0.32)),0.5,0.72,10.02,10.55,'disc')
    for du in (-2.6,2.6):  # carved chief-face panels flanking door (abstracted)
        u=1.5+du; s.box(u-0.65,u+0.65,V1+0.62,V1+0.95,2.2,4.3,mat='trim')
        s.win(((u-0.45,V1+0.98),(u+0.45,V1+0.98)),0.5,0.68,3.15,3.95,'disc')
    s.box(-5.4,8.4,V1+0.72,V1+0.95,10.62,11.28,mat='wall')  # inscribed frieze panel, lettering not modelled
    for seg in (Lf,Rt):
        for t in (0.2,0.4,0.6,0.8): s.win(seg,t,1.1,6.1,9.4,mat='trim')  # glass-brick sides

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.6m/total 11.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok2-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
