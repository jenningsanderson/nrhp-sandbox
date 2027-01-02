#!/usr/bin/env python3
"""Walker's Inn (75001247), S of Andrews on SR 1505 off SR 1393 and NC 19, Andrews.
Evidence: Walker's Inn c.1840-44: two-story five-bay house, three right bays log, two left frame, board-and-batten siding, logs partially exposed front under double porch, irregular front windows. NPS PDFs placeholders; substitute web extract (Wikipedia/inn history), no nomination photos viewed. Front taken as south (-v) inference.
MATCH: BORDERLINE identity_held: score 33.9 (just below 34), dist 6.1m, area 173.4m2, margin 23.4 over next; nearest plausible house footprint at junction; sculpted flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.5m at -11.6deg, v depth 13.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75001247"; NAME="Walker's Inn"; GERS="5b81a549-6e91-43a9-aed5-3e8b77f198a1"
ANG=-11.63; EAVE=6.0; TOTAL=8.3; W=12.52; D=13.81
U0=-6.26; U1=6.26; V0=-6.90; V1=6.90; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.36, 0.37, 0.39, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="wood"
ANCHOR=(-83.8046158,35.193086050000005)
FOOTPRINTS=[{'gersId': '5b81a549-6e91-43a9-aed5-3e8b77f198a1', 'version': 4, 'outline': [[-83.8045331, 35.1931358], [-83.804668, 35.1931583], [-83.8046985, 35.1930363], [-83.8045636, 35.1930138], [-83.8045331, 35.1931358]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002b4366787df354c0e95784acb8984140d10836ae7ff354c0b9b94269b9984140fa28232e80f354c06eb8d969b5984140546353f87df354c09e561badb49841402b4366787df354c0e95784acb8984140",-83.8046158,35.193086050000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    S=((U1,V0),(U0,V0)); N=((U0,V1),(U1,V1)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u')
    [s.win(S,t,1.0,1.2,3.1) for t in (0.12,0.32,0.68,0.88)]
    [s.win(S,t,1.0,3.9,5.6) for t in (0.16,0.38,0.58,0.82)]
    s.win(S,0.5,1.2,0.2,2.8,'door')
    [s.win(seg,t,1.0,1.3,3.0) for seg in (N,E,Wd) for t in (0.3,0.7)]
    [s.win(seg,t,1.0,3.9,5.6) for seg in (N,E,Wd) for t in (0.3,0.7)]
    s.box(U0,U1,V0-1.8,V0,2.9,3.15,mat='roof')  # double porch lower roof
    s.box(U0,U1,V0-1.8,V0,5.75,6.0,mat='roof')
    [s.column(U0+W*t,V0-1.6,0.2,2.9,0.11) for t in (0.05,0.28,0.5,0.72,0.95)]
    [s.column(U0+W*t,V0-1.6,3.15,5.75,0.11) for t in (0.05,0.28,0.5,0.72,0.95)]
    s.box(CU,U1,V0-0.06,V0+0.02,0.3,2.8,mat='accent')  # exposed log right bays (dark band approx)
    s.chimney(U0+0.6,CV,TOTAL-1.2,TOTAL+0.7,0.9)
    s.chimney(U1-0.6,CV,TOTAL-1.2,TOTAL+0.7,0.9)
    s.steps(S,0.5,w=2.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m, ridge 8.3m inferred two stories; Overture height 3.80m rejected as eave-only/underestimate.',photo_credit="NRHP nomination / NC HPO extract (see README evidence quality)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
