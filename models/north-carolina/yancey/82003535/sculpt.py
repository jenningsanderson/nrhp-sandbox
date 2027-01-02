#!/usr/bin/env python3
"""Nu-Wray Inn (82003535), Off US 19E, Burnsville.
Evidence: NPS Text/Photos PDFs are identical not-digitized placeholders (22151 bytes, cache-shared/cache-ncE); substitute nomination Section 7 text read via NC HPO/NARA/web extract, no photos viewed. Rambling frame inn, long 2.5-story L-shaped, principal ten-bay north facade facing Town Green, eight-bay rear ell extending south; monumental gable portico on pairs of massive brick piers centered on north facade; one-story shed porch with turned posts full width of facade, balustrade on lower porch roof, fanlight over entrance, shutters; projecting three-story gable-roof bay on one side of facade; Colonial Revival details ca.1915-17 over ca.1833/ca.1870 fabric. Front = north (+v); ell modeled on west-south per footprint.
MATCH: score 44.7, dist 14.7m, area 651.8m2, named 'Nu Wray', margin 24.7 over Chase-Coletta footprint; identity strong. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 33.4m at 2deg, v depth 30.1m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003535"; NAME='Nu-Wray Inn'; GERS="700995dc-a02b-4d89-bea5-155a31002545"
ANG=2; EAVE=8.0; TOTAL=11.2; W=33.4; D=30.1
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.34, 0.35, 0.37, 1]; ACCENT=[0.45, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-82.29943573333334,35.916677775000004)
FOOTPRINTS=[
 {'gersId': '700995dc-a02b-4d89-bea5-155a31002545', 'version': 1, 'outline': [[-82.299253, 35.9167172], [-82.2992428, 35.9168294], [-82.2995891, 35.9168502], [-82.2996132, 35.9165864], [-82.2994666, 35.9165776], [-82.299464, 35.9166068], [-82.2994278, 35.9166046], [-82.2994244, 35.9166424], [-82.2994654, 35.9166449], [-82.2994627, 35.9166752], [-82.2994124, 35.9166722], [-82.2994074, 35.9167264], [-82.299253, 35.9167172]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000b60e0ef6269354c021d73cfd56f5414010e445cb269354c0728170aa5af541403dafc2772c9354c0602aec585bf54140cbdcd7dc2c9354c0acfa01b452f54140a34ff5752a9354c0821f306a52f5414014950d6b2a9354c046a5225f53f54140d92038d3299354c07c2eae4c53f54140f767f5c4299354c04010c58954f5414026d2ec702a9354c0c9c5bd9e54f54140cdb799652a9354c0f286ea9c55f541401481a092299354c08113c08355f541408ccba77d299354c09eb0694a57f54140b60e0ef6269354c021d73cfd56f54140",-82.29943573333334,35.916677775000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-16.5,16.5,3.5,17.5,0,EAVE)  # main north block, ten-bay facade
    s.roof_gable(-16.5,16.5,3.5,17.5,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(-16.0,-2.8,-11.0,5.0,0,7.2)  # eight-bay rear ell to south (west side per footprint)
    s.roof_gable(-16.0,-2.8,-11.0,5.0,7.2,10.0,axis='v',over=0.4)
    s.box(9.5,14.5,15.5,18.6,0,9.2,mat='wall')  # projecting three-story gable bay
    s.roof_gable(9.5,14.5,15.5,18.6,9.2,11.0,axis='v',over=0.3)
    s.box(-16.5,16.5,17.5,19.6,3.15,3.5,mat='roof')  # one-story shed porch, full width
    s.roof_gable(-4.6,4.6,17.5,20.6,6.4,9.0,axis='v',over=0.35)  # monumental gable portico
    # --- openings/features ---
    N=((-16.5,17.5),(16.5,17.5)); S=((16.5,3.5),(-16.5,3.5))
    for i in range(10):
        t=(i+0.5)/10; s.win(N,t,1.15,1.05,3.0); s.win(N,t,1.15,4.35,6.55)
    s.win(N,0.5,1.8,0.3,3.25,'door')  # fanlight entrance simplified
    for i in range(8):
        t=(i+0.5)/8; s.win(S,t,1.1,1.05,3.0); s.win(S,t,1.1,4.35,6.55)
    Wd=((-16.0,5.0),(-16.0,-11.0)); Eell=((-2.8,-11.0),(-2.8,5.0))
    for seg in (Wd,Eell):
        for i in range(6):
            t=(i+0.5)/6; s.win(seg,t,1.05,1.0,2.9); s.win(seg,t,1.05,4.1,6.1)
    for u in (-15,-10,-5,5,10,15): s.column(u,19.35,0.4,3.15,0.13)  # turned porch posts
    for u in (-3.9,3.9):  # pairs of massive brick portico piers (front + rear)
        s.box(u-0.55,u+0.55,19.7,20.5,0,6.4,mat='accent')
        s.box(u-0.55,u+0.55,17.9,18.6,0,6.4,mat='accent')
    # portico entablature tying pier tops to the gable, with pediment face
    s.box(-4.75,4.75,20.35,20.75,5.85,6.45,mat='trim')  # front entablature beam
    s.box(-4.75,-4.35,17.5,20.6,5.85,6.45,mat='trim')  # side entablature beams
    s.box(4.35,4.75,17.5,20.6,5.85,6.45,mat='trim')
    s.B.g.triangle('wall',P(T(-4.6,20.62),6.45),P(T(4.6,20.62),6.45),P(T(0,20.62),9.0))  # pediment face
    # --- materials/refinement ---
    s.band(-16.5,16.5,3.5,17.5,0.0,0.55,mat='accent',off=0.08)
    s.rail(((-16.5,19.55),(16.5,19.55)),3.5,4.35,n=25)  # balustrade on lower porch roof
    s.rail(((-16.5,19.55),(-4.8,19.55)),0.4,1.3,n=10); s.rail(((4.8,19.55),(16.5,19.55)),0.4,1.3,n=10)
    # no dormers/chimneys: none documented in Section 7 text (judge stage-5 fix)
    s.steps(((-2.6,20.65),(2.6,20.65)),0.5,w=3.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0m, ridge 11.2m inferred from documented 2.5 stories + finished attic; Overture height 20.0 implausible, not used.',photo_credit="NRHP nomination (NC HPO/NARA substitute text; NPS PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
