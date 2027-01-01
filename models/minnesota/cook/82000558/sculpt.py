#!/usr/bin/env python3
"""Naniboujou Club Lodge (82000558), E of Grand Morals on US 61, Grand Marais.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1928-29 Naniboujou Lodge, 2-storey wood, east+west wings intersecting central main/dining section 30x80ft, 14 pairs French doors, polygonal towers at wing junctions, dormered gambrel roof, natural wood shingles all over, multipane windows, large sharply-pointed 2nd-floor windows above French doors (2-storey arcade), massive stone fireplace interior. Photos: architect conception aerial + lodge views viewed.
MATCH: name-sim 0.86 Naniboujou Lodge area1051m2 at 68.2m (NRHP point offset), identity by name; complex footprint simplified to central+wings+towers. GERS 15b05117-caed-4bbd-9d06-9f955640cb2a score 21.6 dist 68.2m area 1051m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=70.4m at 133deg, v=31.8m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000558"; NAME='Naniboujou Club Lodge'; GERS="15b05117-caed-4bbd-9d06-9f955640cb2a"
ANG=133; EAVE=6.4; TOTAL=10.2; W=70.38; D=31.80
WALL=[0.52, 0.4, 0.3, 1]; ROOF=[0.42, 0.34, 0.28, 1]; ACCENT=[0.3, 0.24, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-90.04949707,47.81682512)
FOOTPRINTS=[{'gersId': '15b05117-caed-4bbd-9d06-9f955640cb2a', 'version': 1, 'outline': [[-90.0497121, 47.8169739], [-90.0499146, 47.8169721], [-90.0499199, 47.8168793], [-90.0496021, 47.8168793], [-90.0496705, 47.816837], [-90.0494908, 47.8167037], [-90.0494345, 47.8167064], [-90.0494412, 47.8166758], [-90.049409, 47.8166713], [-90.0494157, 47.8165164], [-90.049291, 47.8164948], [-90.0492829, 47.8165272], [-90.0492708, 47.8167884], [-90.0493111, 47.8167929], [-90.0493795, 47.8168379], [-90.0493674, 47.8168469], [-90.0493647, 47.8168875], [-90.0494184, 47.8168875], [-90.0494345, 47.8168775], [-90.0495015, 47.8169271], [-90.0495029, 47.8169541], [-90.0495015, 47.8169676], [-90.0495391, 47.8169685], [-90.0495431, 47.8170279], [-90.049708, 47.817027], [-90.0497121, 47.8169739]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001a000000caeda87b2e8356c0c117cb9992e84740f2a501cd318356c04a9fb18a92e84740db7a3ce3318356c0c2233b808fe84740075449ae2c8356c0c2233b808fe84740dd442dcd2d8356c0d594641d8ee84740fcdc75db2a8356c0d70231bf89e84740d33252ef298356c08a37d7d589e84740cd446c0b2a8356c0a23726d588e8474032c85d84298356c0798a66af88e847402cda77a0298356c0e652019c83e847402d3f7095278356c052adcfe682e8474021f07673278356c0b1259af683e8474075a9b640278356c047e0b4858ce847401b75bee9278356c0718d74ab8ce84740f165a208298356c01151f1248ee84740441fe2d5288356c064ab70708ee84740eb048fca288356c06f8104c58fe8474085f4caab298356c06f8104c58fe84740d33252ef298356c04bab21718fe8474097e656082b8356c0aadb341191e84740a823360e2b8356c0a3eab2f391e8474097e656082b8356c020f2f16492e84740e4970ba62b8356c05cae7e6c92e84740848fd2b62b8356c0b435c75e94e847405f96766a2e8356c079793a5794e84740caeda87b2e8356c0c117cb9992e84740",-90.04949707,47.81682512)
T,_th=uv_transform(ANG)
A=-37.21; B=33.17; C=-12.77; E=19.03; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A+23,B-23,(C+E)/2-4.6,(C+E)/2+4.6,0,EAVE); s.roof_hip(A+23,B-23,(C+E)/2-4.6,(C+E)/2+4.6,EAVE,TOTAL,5.5); s.walls(A,A+24,C+2,(C+E)/2+2,0,5.8); s.roof_hip(A,A+24,C+2,(C+E)/2+2,5.8,9.0,4.5); s.walls(B-24,B,C+2,(C+E)/2+2,0,5.8); s.roof_hip(B-24,B,C+2,(C+E)/2+2,5.8,9.0,4.5); s.cyl(A+23,(C+E)/2+1,2.6,0,8.6,mat='wall',seg=8); s.cone(A+23,(C+E)/2+1,3.0,8.6,11.4,seg=8); s.cyl(B-23,(C+E)/2+1,2.6,0,8.6,mat='wall',seg=8); s.cone(B-23,(C+E)/2+1,3.0,8.6,11.4,seg=8)
    # Stage 2: openings/features
    CF=((A+23,(C+E)/2+4.6),(B-23,(C+E)/2+4.6)); [s.win(CF,t,1.5,0.25,3.1,'door') for t in (0.08,0.24,0.40,0.56,0.72,0.88)]; [s.win(CF,t,1.35,3.7,6.1,'gothic') for t in (0.08,0.24,0.40,0.56,0.72,0.88)]; [s.win(F,t,0.95,1.3,3.2) or s.win(F,t,0.95,4.0,5.6) for t in (0.08,0.15,0.85,0.92)]
    # Stage 3: materials/refinement
    [s.dormer(u,(C+E)/2+3.4,'N',7.4,w=1.1,h=1.3,depth=1.4) for u in (A+28,(A+B)/2,B-28)]; s.chimney((A+B)/2,(C+E)/2-2,8.5,11.2,1.4,mat='accent'); s.band(A+23,B-23,(C+E)/2-4.6,(C+E)/2+4.6,3.35,3.6,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 10.2m from nomination form + photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
