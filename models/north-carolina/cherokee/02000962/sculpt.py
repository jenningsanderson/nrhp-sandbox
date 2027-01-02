#!/usr/bin/env python3
"""First Baptist Church (02000962), 101 Chestnut St., Andrews.
Evidence: 1923 Classical Revival brick church (now Valleytown Cultural Arts Center), 101 Chestnut St. NPS Text/Photos PDFs are identical not-digitized placeholders; substitute web/NARA-index extract only, no photos viewed. Portico/pediment, bay rhythm and front orientation are Classical Revival inference, flagged.
MATCH: score 39.6, dist 0.4m, area 531.6m2, margin 21.8; footprint is complex/merged-looking (15 pts) so main block inset within extents; identity moderate. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.7m at -63.8deg, v depth 31.0m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000962"; NAME='First Baptist Church'; GERS="824d0e09-ff99-4e68-86ca-1dbc3e27590e"
ANG=-63.80; EAVE=7.5; TOTAL=10.5; W=22.69; D=31.00
U0=-12.26; U1=10.42; V0=-15.27; V1=15.73; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.32, 0.33, 0.36, 1]; ACCENT=[0.16, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-83.82519902142857,35.20007198571428)
FOOTPRINTS=[{'gersId': '824d0e09-ff99-4e68-86ca-1dbc3e27590e', 'version': 4, 'outline': [[-83.8253195, 35.2000933], [-83.8253836, 35.2000677], [-83.825318, 35.199958], [-83.8252444, 35.1999874], [-83.8252257, 35.1999563], [-83.8251933, 35.1999692], [-83.8252088, 35.1999951], [-83.8250537, 35.2000571], [-83.8250753, 35.2000931], [-83.8250298, 35.2001113], [-83.8250824, 35.200199], [-83.825143, 35.2001748], [-83.8251635, 35.2002091], [-83.8253453, 35.2001364], [-83.8253195, 35.2000933]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000001250e108d2f454c009d341a89c994140e729bc15d3f454c0333e82d19b99414035b39602d2f454c06b49473998994140424de3cdd0f454c0584ee72f999941406654747fd0f454c08890042b9899414036188ff7cff454c0881a3b9798994140c5179238d0f454c01dee7e709999414067bc08aecdf454c093ea96789b994140318fa108cef454c0df5394a69c9941406d4eca49cdf454c0b087403f9d99414055206926cef454c090d8ee1ea09941407ee19524cff454c0debded539f9941409696917acff454c0496ea873a099414011da1775d2f454c09d5ece119e9941401250e108d2f454c009d341a89c994140",-83.82519902142857,35.20007198571428)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    S=((U1,V0),(U0,V0)); N=((U0,V1),(U1,V1)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))
    s.walls(U0+1,U1-1,V0+1,V1-1,0,EAVE)
    s.roof_gable(U0+1,U1-1,V0+1,V1-1,EAVE,TOTAL,axis='u')
    [s.win(S,t,1.3,1.6,5.6,'arch') for t in (0.18,0.35,0.65,0.82)]
    s.win(S,0.5,2.0,0.2,3.6,'door')
    [s.win(seg,t,1.3,1.6,5.6,'arch') for seg in (N,E,Wd) for t in (0.25,0.5,0.75)]
    s.box(CU-4.5,CU+4.5,V0-0.6,V0+1.0,6.7,7.5,mat='trim')  # portico entablature (inferred)
    [s.column(CU+x,V0-0.2,0.4,6.7,0.32) for x in (-4.0,-1.35,1.35,4.0)]
    s.pyramid(CU,V0+0.2,4.8,1.0,7.5,9.0,mat='trim')  # pediment approx
    s.band(U0+1,U1-1,V0+1,V1-1,6.9,7.5,mat='trim',off=0.1)
    s.band(U0+1,U1-1,V0+1,V1-1,0,0.9,mat='trim',off=0.08)
    s.steps(S,0.5,w=3.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.5m, ridge 10.5m inferred; Overture height 10.04m supports total.',photo_credit="NRHP nomination / NC HPO extract (see README evidence quality)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
