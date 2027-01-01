#!/usr/bin/env python3
"""Kremer, Peter, House (80004260), Main and 4th Sts., Minnesota Lake.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1906 red-brick 2.5-storey Queen Anne, limestone foundation, stone lintels/sills/water table, irregular plan complex hip/gable roof, 3-storey circular tower conical roof+finial, full front porch pedimented portico square posts, front gable tripartite multipane window, rear enclosed entry. Photo SW perspective viewed.
MATCH: REJECT point-in Orange Door commercial 369m2 and Friendly Dutchman; chosen name-matched Kremer House Library & Museum 200m2 at 29.2m, identity by name, footprint deep incl rear addition. GERS 46b73ff0-9b9e-480e-91cf-e72956300642 score 24.2 dist 29.2m area 200m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=11.5m at 89deg, v=21.4m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004260"; NAME='Kremer, Peter, House'; GERS="46b73ff0-9b9e-480e-91cf-e72956300642"
ANG=89; EAVE=7.0; TOTAL=10.2; W=11.47; D=21.37
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.3, 0.28, 0.3, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-93.83289178,43.84275615)
FOOTPRINTS=[{'gersId': '46b73ff0-9b9e-480e-91cf-e72956300642', 'version': 2, 'outline': [[-93.8329425, 43.8428], [-93.8330165, 43.842801], [-93.8330183, 43.8427311], [-93.8329764, 43.8427305], [-93.832977, 43.8427052], [-93.8328005, 43.8427028], [-93.8328002, 43.8427137], [-93.8327526, 43.8427131], [-93.8327509, 43.8427796], [-93.8328624, 43.8427811], [-93.8328617, 43.8428073], [-93.8329423, 43.8428084], [-93.8329425, 43.8428]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000b43c0fee4e7557c0ce88d2dee0eb4540d1217024507557c09f0436e7e0eb45400ddefc2b507557c03be9d89cdeeb4540c0153f7c4f7557c0be6bd097deeb45407e54c37e4f7557c0a61595c3ddeb4540ebe5779a4c7557c0b21f73afddeb45408bc635994c7557c011b2e20adeeb45402daa8fd14b7557c09434da05deeb4540bb4d6eca4b7557c034deb133e0eb45405b84189e4d7557c0ed174740e0eb4540d2e5289b4d7557c03f2a0f1ce1eb45401f7d38ed4e7557c0a5654925e1eb4540b43c0fee4e7557c0ce88d2dee0eb4540",-93.83289178,43.84275615)
T,_th=uv_transform(ANG)
A=-5.77; B=5.70; C=-11.26; E=10.11; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,B,C+5,E,0,EAVE); s.roof_hip(A,B,C+5,E,EAVE,TOTAL,3.4); s.roof_gable((A+B)/2-3.4,(A+B)/2+3.4,E-6.5,E,EAVE,TOTAL+0.4,axis='v',over=0.3); s.cyl(B-1.7,E-1.7,1.85,0,9.2,mat='wall'); s.cone(B-1.7,E-1.7,2.15,9.2,12.3); s.walls(A+1,B-1,C,C+5,0,4.2); s.roof_hip(A+1,B-1,C,C+5,4.2,5.8,2.5); s.box(A,B,E,E+2.3,0,0.4,mat='trim'); s.roof_hip(A-0.2,B+0.2,E-0.2,E+2.5,3.5,4.5,2.4)
    # Stage 2: openings/features
    [s.win(F,t,0.95,1.2,3.2) for t in (0.18,0.82)]; [s.win(F,t,0.95,4.2,6.5) for t in (0.18,0.38,0.62)]; s.win(F,0.5,1.25,0.4,3.0,'door'); s.win(F,0.5,2.2,7.3,9.0); [s.win(Lf,t,0.9,1.2,3.2) or s.win(Lf,t,0.9,4.2,6.5) for t in (0.45,0.65,0.85)]; s.win(F,0.86,0.8,4.2,6.4,'arch'); s.win(F,0.86,0.8,1.3,3.3,'arch')
    # Stage 3: materials/refinement
    [s.column(u,E+2.15,0.4,3.5,0.11) for u in (A+0.5,(A+B)/2-1.7,(A+B)/2+1.7,B-0.5)]; s.pyramid((A+B)/2,E+1.2,2.1,1.5,3.9,5.0,mat='roof'); s.column(B-1.7,E-1.7,12.3,13.1,0.05,mat='trim'); s.band(A,B,C+5,E,0.8,1.05,mat='trim',off=0.06); s.chimney(A+2.4,C+8,8.6,10.8,0.8); s.steps(F,0.5,w=2.4,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.2m from nomination form + photo proportion; Overture height 5.569674015045166 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
