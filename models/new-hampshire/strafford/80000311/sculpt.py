#!/usr/bin/env python3
"""Milton Town House (80000311), NH 16 and Town House Rd., Milton.
Evidence read/viewed: NPS nomination Section 7 (Text PDF) + Photos PDF viewed.
1803 meetinghouse cut down to one story 1855; clapboard gable roof 52x42 ft, 16 windows 12/12 shuttered (6 north, 4 west, 3 east, 3 south interspersed with 2 entrances), small toilet addition east (3 windows, 1 door), iron hitching railing north/west, chimney center north wall rising near ridge. Photos PDF viewed (pound caption page; building form from Section 7).
MATCH: REJECTED all tranche candidates (nearest 205 m, score 0). Reassigned in same Overture release to f5eb95f8 ML footprint at published location 43.440468,-70.984958 in triangular junction of Town House Rd/NH125, plan ~13.8x11.7 m vs nomination 15.8x12.8 m. identity_held: reassignment beyond tranche candidates.
Anchor = footprint ring vertex-mean (-70.9847507,43.4403874), never NRHP point.
Frame: u at -17.2 deg from east, dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="80000311"; NAME="Milton Town House"; GERS="f5eb95f8-5c19-4813-a3c4-4d67e1869e35"
ANG=-17.2; EAVE=3.6; TOTAL=6.4
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.2, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-70.9847507,43.4403874)
FOOTPRINTS=[{'gersId': 'f5eb95f8-5c19-4813-a3c4-4d67e1869e35', 'version': 4, 'outline': [[-70.9848399, 43.4404098], [-70.9848715, 43.440336], [-70.9847077, 43.440299], [-70.9846871, 43.4403469], [-70.9847043, 43.4403508], [-70.9846928, 43.4403774], [-70.9847026, 43.4403796], [-70.9846912, 43.4404063], [-70.984767, 43.4404234], [-70.9847534, 43.4404553], [-70.9847827, 43.440462], [-70.9848081, 43.4404026], [-70.9848399, 43.4404098]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000f092ee9d07bf51c040eb2b595fb84540ccd0782208bf51c030a017ee5cb84540a4e7717305bf51c013bbb6b75bb84540c2d20a1d05bf51c08f3287495db84540c22e2f6505bf51c03b623e6a5db84540d426f33405bf51c0e27261495eb8454051d20d5e05bf51c0ace9d55b5eb845402d2a3d2e05bf51c0e7b9cf3b5fb8454086cb2a6c06bf51c052b241cb5fb84540fde71f3306bf51c0c96cdad660b84540a98a04ae06bf51c0bc900e0f61b845407f958d1807bf51c06409c61c5fb84540f092ee9d07bf51c040eb2b595fb84540",-70.9847507,43.4403874)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.6,6.2,-8.3,3.4,0,EAVE)
    s.roof_gable(-7.6,6.2,-8.3,3.4,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(6.2,7.4,-6.5,-2.5,0,2.7)
    s.roof_shed_u(6.2,7.4,-6.5,-2.5,3.1,2.7,over=0.15)
    N=((-7.6,3.4),(6.2,3.4)); S=((6.2,-8.3),(-7.6,-8.3)); W=((-7.6,-8.3),(-7.6,3.4)); E=((6.2,3.4),(6.2,-8.3))
    for t in (0.12,0.28,0.44,0.6,0.76,0.92): s.win(N,t,0.95,1.0,2.9)
    for t in (0.18,0.5,0.82): s.win(S,t,0.95,1.0,2.9)
    for t in (0.34,0.68): s.win(S,t,1.05,0.3,2.5,'door')
    for t in (0.16,0.38,0.62,0.86): s.win(W,t,0.95,1.0,2.9)
    for t in (0.2,0.5,0.85): s.win(E,t,0.95,1.0,2.9)
    s.band(-7.6,6.2,-8.3,3.4,0,0.45,mat='accent',off=0.05)
    s.chimney(-0.7,2.6,3.2,TOTAL+0.9,w=0.8)
    s.rail(((-7.9,3.8),(6.4,3.8)),0,0.95,n=16); s.rail(((-7.9,-8.3),(-7.9,3.8)),0,0.95,n=12)
    s.steps(S,0.34,w=1.7,top=0.3,n=2); s.steps(S,0.68,w=1.7,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from nomination form, stated dimensions and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
