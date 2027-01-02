#!/usr/bin/env python3
"""Citizens Bank Building (90000545), Town Sq., Burnsville.
Evidence: NPS Text/Photos PDFs are identical not-digitized placeholders (22151 bytes, cache-shared/cache-ncE); substitute nomination Section 7 text read via NC HPO/NARA/web extract, no photos viewed. 1925 three-story yellow-brick Renaissance Revival block, rectangular, faces Town Square north; two lower levels (single open banking space) with monumental fluted Corinthian pilasters, tall arches with brick voussoirs/granite console keystones/Corinthian imposts, two tiers tripartite windows in arches, granite balconnettes; granite entablature with sunbursts + paterae cornice; plain top story 1/1 sash single at end bays paired in middle bays, soldier course, corbelled granite cornice; primary facade middle three bays tall arches, end bays plain with brick rectangle/stone corner blocks, central entrance granite entablature/pediment; east side central arch flanked rectangular openings; rear/west plain. Front = north (+v), side = east (+u).
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 204.2m2, margin 58.5; identity strong. Note same footprint appears as rejected candidate for 79001767. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.0m at -4deg, v depth 12.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000545"; NAME='Citizens Bank Building'; GERS="1246e5a3-ff67-4e09-b809-09c499a17900"
ANG=-4; EAVE=11.0; TOTAL=11.7; W=18.0; D=12.8
WALL=[0.78, 0.66, 0.42, 1]; ROOF=[0.36, 0.36, 0.38, 1]; ACCENT=[0.62, 0.6, 0.56, 1]; TEXTURE="brick"
ANCHOR=(-82.29992332500001,35.916776850000005)
FOOTPRINTS=[
 {'gersId': '1246e5a3-ff67-4e09-b809-09c499a17900', 'version': 1, 'outline': [[-82.3000234, 35.9167288], [-82.2998314, 35.9167191], [-82.2998232, 35.9168249], [-82.3000153, 35.9168346], [-82.3000234, 35.9167288]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000039c25895339354c092a68b5e57f5414017540a70309354c02d0f2d0d57f5414041a5a54d309354c049d4b0845af541402d735f73339354c0ae6b0fd65af5414039c25895339354c092a68b5e57f54140",-82.29992332500001,35.916776850000005)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2+0.5,W2-0.5,-D2+0.5,D2-0.5,EAVE,TOTAL,3.2,over=0.08)  # low roof behind parapet/cornice
    # --- openings/features ---
    N=((-W2,D2),(W2,D2)); S=((W2,-D2),(-W2,-D2)); E=((W2,-D2),(W2,D2)); Wd=((-W2,D2),(-W2,-D2))
    def tripartite(seg,uc,lower=True):
        # two tiers of tripartite windows inside a tall arch (Section 7);
        # panes layered in front of the arch infill, balconnette between tiers
        a,b=s.T(*seg[0]),s.T(*seg[1])
        horiz=abs(seg[1][0]-seg[0][0])>abs(seg[1][1]-seg[0][1])
        for h0,h1 in ((1.3,3.5),(3.9,6.05)):
            for dx in (-0.68,0,0.68):
                if not lower and h0<3.6 and dx==0: continue  # entrance fills centre
                c=uc+dx; tt=(c-seg[0][0])/(seg[1][0]-seg[0][0]) if horiz else (c-seg[0][1])/(seg[1][1]-seg[0][1])
                s.B.poly(a,b,tt,0.62,[(-.5,h0-.06),(.5,h0-.06),(.5,h1+.06),(-.5,h1+.06)],'trim',0.105)
                s.B.poly(a,b,tt,0.5,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],'accent',0.12)
    for t in (0.3,0.5,0.7):
        s.win(N,t,2.15,1.15,6.9,'arch')  # tall arches, middle three bays
    for uc in (-3.6,3.6): tripartite(N,uc)
    tripartite(N,0,lower=False)  # central arch: entrance below, tripartite above
    s.win(N,0.5,1.9,0.25,3.4,'door')
    for t in (0.1,0.9): s.win(N,t,1.05,8.35,10.15)  # top story single end bays
    for t in (0.27,0.37,0.47,0.57,0.67,0.77): s.win(N,t,0.82,8.35,10.15)  # paired middle bays
    s.win(E,0.5,2.0,1.15,6.9,'arch'); tripartite(E,0)  # east central arch, same infill
    for t in (0.17,0.83): s.win(E,t,1.25,1.25,3.6)
    for t in (0.14,0.5,0.86): s.win(E,t,0.95,8.35,10.15)
    # rear (S) and west (Wd) walls documented plain: no openings modelled
    for u in (-8.65,-5.4,-1.8,1.8,5.4,8.65): s.box(u-0.34,u+0.34,D2-0.04,D2+0.3,0.65,7.35,mat='trim')  # Corinthian pilasters between bays, clear of arches/entrance
    # --- materials/refinement ---
    s.band(-W2,W2,-D2,D2,7.15,7.75,mat='trim',off=0.16)  # granite entablature
    s.band(-W2,W2,-D2,D2,10.55,11.0,mat='trim',off=0.15)  # corbelled granite cornice
    s.band(-W2,W2,-D2,D2,0.0,0.65,mat='trim',off=0.09)
    s.box(-2.0,2.0,D2,D2+0.75,3.45,3.95,mat='trim')  # entrance entablature/pediment simplified
    s.pyramid(0,D2+0.35,2.15,0.55,3.95,4.55,mat='trim')
    for u in (-3.6,0,3.6): s.box(u-1.05,u+1.05,D2+0.02,D2+0.3,3.55,3.9,mat='trim')  # granite balconnettes
    s.steps(((-2.2,D2+0.8),(2.2,D2+0.8)),0.5,w=3.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 11.0m, low roof 11.7m inferred from documented three stories (tall banking levels + top story); Overture height 20.0 implausible, not used.',photo_credit="NRHP nomination (NC HPO/NARA substitute text; NPS PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
