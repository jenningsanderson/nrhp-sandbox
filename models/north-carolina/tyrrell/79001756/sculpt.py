#!/usr/bin/env python3
"""Tyrrell County Courthouse (79001756), Main and Broad Sts., Columbia.
Evidence: NPS Text/Photos in cache-shared are not-digitized placeholders (76-byte text). Substitute NC HPO/NARA thematic nomination text read via web extract, no photos viewed: 1903 B.F. Smith two-story Italianate/Romanesque brick courthouse, hipped roof, gabled parapeted wall dormers centered on each elevation interrupting dentil/modillion cornice, first-floor segmental-arch windows with decorative brick labels, second-floor tall round-arch 2/2 sash with labels/sills joined by corbeled belt courses, three-bay front with round-arch doors and tinted-glass fanlights/transoms, chimney stacks flanking side frontispieces with corbeled panels, modern one-story flat-roof front porch on paired/grouped classical columns on brick piers. Front taken as north short elevation (+v, Main St) - flagged inference; side bay count inferred.
MATCH: score 52.1, dist 12.9m, area 265.2m2, named exactly 'Tyrrell County Courthouse' (name-sim 1.00), margin 32.3 over next (19.8, Wheless & Whelees PLLC, rejected as named law office). Identity strong, not identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.6m at 8.4deg, v depth 19.4m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001756"; NAME='Tyrrell County Courthouse'; GERS="df1e8969-9415-4424-a6c1-c1f5ab6ac0ed"
ANG=8.4; EAVE=7.8; TOTAL=10.6; W=13.6; D=19.4
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.32, 0.33, 0.36, 1]; ACCENT=[0.16, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-76.25194315,35.917562525)
FOOTPRINTS=[
 {'gersId': 'df1e8969-9415-4424-a6c1-c1f5ab6ac0ed', 'version': 1, 'outline': [[-76.2520335, 35.9176403], [-76.2520016, 35.9174668], [-76.2518528, 35.9174848], [-76.2518847, 35.9176582], [-76.2520335, 35.9176403]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c5ff1d51211053c0eefec23c75f541408aa251cb201053c03895568d6ff54140fcd9345b1e1053c0de49552470f54140383701e11e1053c0fff3ead275f54140c5ff1d51211053c0eefec23c75f54140",-76.25194315,35.917562525)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def massing(s):
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.2,over=0.35)
    # parapeted gable wall-dormers centered on each elevation (documented)
    s.box(-1.5,1.5,D2-0.6,D2+0.25,EAVE-0.4,EAVE+1.7,mat='wall'); s.roof_gable(-1.5,1.5,D2-0.6,D2+0.25,EAVE+1.7,EAVE+2.6,axis='v',over=0.15)
    s.box(-1.5,1.5,-D2-0.25,-D2+0.6,EAVE-0.4,EAVE+1.7,mat='wall'); s.roof_gable(-1.5,1.5,-D2-0.25,-D2+0.6,EAVE+1.7,EAVE+2.6,axis='v',over=0.15)
    s.box(W2-0.6,W2+0.25,-1.5,1.5,EAVE-0.4,EAVE+1.7,mat='wall'); s.roof_gable(W2-0.6,W2+0.25,-1.5,1.5,EAVE+1.7,EAVE+2.6,axis='u',over=0.15)
    s.box(-W2-0.25,-W2+0.6,-1.5,1.5,EAVE-0.4,EAVE+1.7,mat='wall'); s.roof_gable(-W2-0.25,-W2+0.6,-1.5,1.5,EAVE+1.7,EAVE+2.6,axis='u',over=0.15)
    s.box(-4.6,4.6,D2,D2+2.2,3.55,3.85,mat='roof')  # modern flat-roof front porch
    s.box(-4.6,4.6,D2,D2+2.2,0,0.45,mat='trim')
def openings(s):
    N=((-W2,D2),(W2,D2)); S=((W2,-D2),(-W2,-D2)); E=((W2,-D2),(W2,D2)); Wd=((-W2,D2),(-W2,-D2))
    for seg in (N,S):
        for i in range(3):
            t=(i+0.5)/3; s.win(seg,t,1.25,1.15,3.15,'arch'); s.win(seg,t,1.25,4.55,7.15,'arch')
    s.win(N,0.5,1.9,0.45,3.3,'door'); s.win(N,0.5,1.7,4.35,7.25,'arch')
    for seg in (E,Wd):
        for i in range(5):
            t=(i+0.5)/5; s.win(seg,t,1.2,1.15,3.15,'arch'); s.win(seg,t,1.2,4.55,7.15,'arch')
    # louvered vents in gable dormers
    s.win(((-1.5,D2+0.26),(1.5,D2+0.26)),0.5,0.9,EAVE+0.25,EAVE+1.45,'arch')
    s.win(((1.5,-D2-0.26),(-1.5,-D2-0.26)),0.5,0.9,EAVE+0.25,EAVE+1.45,'arch')
    s.win(((W2+0.26,-1.5),(W2+0.26,1.5)),0.5,0.9,EAVE+0.25,EAVE+1.45,'arch')
    s.win(((-W2-0.26,1.5),(-W2-0.26,-1.5)),0.5,0.9,EAVE+0.25,EAVE+1.45,'arch')
def refine(s):
    s.band(-W2,W2,-D2,D2,7.35,7.8,mat='trim',off=0.14)  # dentil/modillion cornice
    s.band(-W2,W2,-D2,D2,4.35,4.6,mat='trim',off=0.08)   # corbeled belt at 2nd sills
    s.band(-W2,W2,-D2,D2,0,0.55,mat='trim',off=0.08)
    for u in (-4.2,-1.4,1.4,4.2):  # paired porch columns on brick piers
        s.box(u-0.32,u+0.32,D2+1.75,D2+2.15,0.45,1.25,mat='wall'); s.column(u,D2+1.95,1.25,3.55,0.17)
    s.steps((( -2.0,D2+2.2),(2.0,D2+2.2)),0.5,w=3.2,top=0.45,n=3)
    for v in (-6.5,6.5):  # chimney stacks flanking side frontispieces
        s.chimney(W2-0.55,v,6.8,11.0,0.95); s.chimney(-W2+0.55,v,6.8,11.0,0.95)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.8m, hip ridge 10.6m inferred from documented two stories + hip roof; no Overture height.',photo_credit="NRHP nomination substitute text (see README); NPS PDFs placeholder/not digitized except where noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
