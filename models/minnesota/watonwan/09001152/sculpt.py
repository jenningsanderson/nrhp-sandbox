#!/usr/bin/env python3
"""Grand Opera House (09001152), 502 First Ave. S., St. James.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1891-92 two-story Queen Anne brick opera house, 100x50 ft, reddish-brown brick/Kasota stone trim, Mansard pressed-metal roof, 6 gabled dormers (2 north,4 west), north facade 4 large arched 2nd-story openings (2 central elliptical/Chicago), west facade 7 openings, ground-floor storefronts incl. canted-corner bank entrance at NW corner with round arches, stone-arched auditorium portal on west, pressed-metal cornice. Photos: north facade viewed.
MATCH: Assumptive nearest <=25m: chosen merged GERS score 19.8, dist 20.2m, area 2458.1m2, margin 2.0 over 98.2m2 neighbour (rejected: far too small for 100x50ft). Footprint is a merged downtown block (too-big/one-of-several); opera house modelled as its documented 15.2x30.5m NW-corner sub-rectangle, sharing east wall with adjoining commercial building per nomination. identity_held: sub-rectangle placement inferred from corner-lot/dimensions/shared-wall convergence.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 26deg, bounds u[-37.8,-22.6] v[0.6,31.1] (15.2x30.5m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09001152"; NAME='Grand Opera House'; GERS="0d655ff8-5d47-477c-ada7-b6de451a72f4"
ANG=26; EAVE=8.6; TOTAL=11.4; W=15.2; D=30.5
U0,U1,V0,V1=-37.80,-22.60,0.60,31.10
POLY=[]
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.35, 0.38, 0.42, 1]; ACCENT=[0.85, 0.78, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-94.62958795,43.98109115)
FOOTPRINTS=[{'gersId': '0d655ff8-5d47-477c-ada7-b6de451a72f4', 'version': 2, 'outline': [[-94.6294964, 43.9814419], [-94.6301825, 43.9811943], [-94.6299486, 43.9808586], [-94.6296112, 43.9809803], [-94.6296266, 43.9810023], [-94.6295025, 43.9810471], [-94.6295219, 43.9810748], [-94.6293798, 43.9811261], [-94.6293464, 43.9810781], [-94.6292636, 43.981108], [-94.6294964, 43.9814419]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000c8bc44ab49a857c049b65fe39ffd4540bd00fbe854a857c0c4c25ac697fd45404ecaee1351a857c00b804cc68cfd4540804cc68c4ba857c0984231c390fd454044ec5dcd4ba857c080e6bd7b91fd45400490dac449a857c0f62a8df392fd4540692739164aa857c00277eadb93fd4540d57036c247a857c04260408a95fd4540be761f3647a857c0312999f793fd45400ca4d5da45a857c007ec6af294fd4540c8bc44ab49a857c049b65fe39ffd4540",-94.62958795,43.98109115)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1 massing: sub-rectangle of merged footprint, Mansard approximated by steep hip
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,2.2,over=0.25)
    s.box(U0+1.6,U1-1.6,V0+1.6,V1-1.6,TOTAL-0.55,TOTAL,mat='roof')
    # STAGE2 openings: north front (+v) 4 arched, west front (u=U0) 7 arched
    NF=((U0,V1),(U1,V1)); WF=((U0,V1),(U0,V0)); SF=((U1,V0),(U0,V0))
    for t,w in ((0.16,1.5),(0.40,2.3),(0.64,2.3),(0.87,1.5)): s.win(NF,t,w,4.6,7.9,'arch')
    for i in range(7): s.win(WF,(i+0.5)/7,2.1 if i in (1,6) else 1.5,4.6,7.9,'arch')
    s.win(NF,0.28,4.6,0.3,3.6); s.win(NF,0.72,3.4,0.3,3.6,'arch')
    s.win(WF,0.18,2.6,0.3,3.6,'arch'); s.win(WF,0.45,4.2,0.3,3.6); s.win(WF,0.82,2.2,0.2,3.4,'arch')
    s.win(SF,0.3,1.1,0.2,2.6,'door'); s.win(SF,0.65,1.0,4.8,6.8)
    # STAGE3 refinement: cornice, dormers 2N+4W, canted bank corner column, awning
    s.band(U0,U1,V0,V1,8.25,8.6,mat='trim',off=0.09)
    s.band(U0,U1,V0,V1,3.85,4.15,mat='trim',off=0.06)
    for t in (0.35,0.68): s.dormer(U0+(U1-U0)*t,V1-0.7,'N',9.0,w=1.5,h=1.7,depth=1.6)
    for i in range(4): s.dormer(U0+0.7,V0+(V1-V0)*(0.18+0.21*i),'W',9.0,w=1.5,h=1.7,depth=1.6)
    s.column(U0+0.25,V1-0.25,0,3.9,0.28,mat='trim')
    s.box(U0+0.6,U0+7.2,V1,V1+0.9,3.45,3.62,mat='accent')
    s.steps(WF,0.82,w=2.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 11.4m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
