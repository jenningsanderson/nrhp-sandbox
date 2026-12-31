#!/usr/bin/env python3
"""Shelton L.D.S. Ward Chapel (79000783), SW of Ririe on Shelton Rd, Ririe, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-9). Gothic Revival rusticated sandstone chapel, central front (west) tower partly embedded in main gable roof, pyramidal cap on flared eave, round-arched central doorway, pointed side windows, small round tower window, nave four Gothic windows north/south, four shingled dormers each side above eave (1927), two stone east additions, raised basement. Photos NW/SW.
MATCH: Score37.6 dist2.4m, next candidates score0 at >340m; footprint 30.2x11.0m rectangle is nave+tower+east additions. Rejected distant unnamed blocks.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 179deg, model block 26.1x11.0m; merged/addition extents inset/demoted as noted.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features, no X/star/diamond muntins."""
import math, sys
from pathlib import Path
REF="79000783"; NAME='Shelton L.D.S. Ward Chapel'; GERS="289ce820-c75b-410f-aa67-41ce4c0fb4a0"
ANG=179; EAVE=5.4; TOTAL=12.9
MU0=-11; MU1=15.1; MV0=-5.5; MV1=5.5; W=MU1-MU0; D=MV1-MV0
WALL=[0.55, 0.48, 0.4, 1]; ROOF=[0.24, 0.22, 0.2, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
ANCHOR=(-111.8236380,43.6185205)
FOOTPRINTS=[{'gersId': '289ce820-c75b-410f-aa67-41ce4c0fb4a0', 'version': 4, 'outline': [[-111.823452, 43.61847], [-111.823451, 43.618568], [-111.823824, 43.618571], [-111.823825, 43.618473], [-111.823452, 43.61847]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000da740470b3f45bc050c763062acf4540f2b6d26bb3f45bc0132d793c2dcf45403c6a4c88b9f45bc084a0a3552dcf454024287e8cb9f45bc0c13a8e1f2acf4540da740470b3f45bc050c763062acf4540",-111.8236380,43.6185205)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def winS(u,w,h0,h1,kind='rect',v=None):
        v=MV0 if v is None else v; s.win(((MU0,v),(MU1,v)),(u-MU0)/W,w,h0,h1,kind,mat='accent')
    def winN(u,w,h0,h1,kind='rect',v=None):
        v=MV1 if v is None else v; s.win(((MU1,v),(MU0,v)),(MU1-u)/W,w,h0,h1,kind,mat='accent')
    def winE(v,w,h0,h1,kind='rect',u=None):
        u=MU1 if u is None else u; s.win(((u,MV0),(u,MV1)),(v-MV0)/D,w,h0,h1,kind,mat='accent')
    def winW(v,w,h0,h1,kind='rect',u=None):
        u=MU0 if u is None else u; s.win(((u,MV1),(u,MV0)),(MV1-v)/D,w,h0,h1,kind,mat='accent')
    s.walls(MU0,MU1,MV0,MV1,0,EAVE)
    # nave ridge 9.0 m, well below the 12.4 m tower cap
    s.roof_gable(MU0,MU1,MV0,MV1,EAVE,9.0,axis='u',over=0.45)
    # narrow tower (4.4 m wide vs 11 m nave) with steep pyramidal cap, per photo
    s.walls(-15.1,-10.7,-2.2,2.2,0,8.55)
    s.box(-15.5,-10.3,-2.6,2.6,8.25,8.7,mat='trim')
    s.pyramid(-12.9,0,2.45,2.55,8.7,TOTAL-0.35,mat='roof')
    s.cyl(-12.9,0,0.09,TOTAL-0.5,TOTAL,mat='trim',seg=8)
    winW(0,1.6,0.7,3.6,'arch',u=-15.1)
    winW(0,0.85,5.7,6.55,'disc',u=-15.1)
    for v in (-2.2,2.2):
        s.box(-15.35,-14.8,v-0.32,v+0.32,0,5.4,mat='wall')
        s.box(-15.3,-14.85,v-0.28,v+0.28,5.4,7.6,mat='wall')
    # small pointed tower side windows (photo SW view)
    winS(-13.6,0.55,5.6,7.2,'gothic',v=-2.2); winN(-13.6,0.55,5.6,7.2,'gothic',v=2.2)
    for u in (-6,-1,4,9):
        winS(u,1.1,1.6,4.2,'gothic'); winN(u,1.1,1.6,4.2,'gothic')
    winS(-9.5,1.0,1.6,4.0,'gothic'); winN(-9.5,1.0,1.6,4.0,'gothic')
    for v in (-3,0,3): winE(v,1.0,1.8,4.0,'gothic')
    # real dormers: shingled cheeks, gabled cap, large plain window proud of eave
    for u in (-6,-1,4,9):
        for sgn in (-1,1):
            vf=sgn*5.85; vb=sgn*3.1
            s.box(u-0.85,u+0.85,min(vf,vb),max(vf,vb),4.55,6.9,mat='wall')
            s.roof_gable(u-0.85,u+0.85,min(vf,vb),max(vf,vb),6.9,7.85,axis='v',over=0.14)
            if sgn<0: winS(u,1.05,5.1,6.7,v=vf)
            else: winN(u,1.05,5.1,6.7,v=vf)
            s.box(u-0.65,u+0.65,vf-0.09,vf+0.09,4.92,5.1,mat='trim')
    s.band(-15.1,-10.7,-2.2,2.2,7.7,8.05,mat='trim',off=0.14)
    s.chimney(12.5,0,8.3,10.4,0.75)
    s.steps(((-15.1,-2),(-15.1,2)),0.5,w=2.6,top=0.7,n=4)
    s.band(MU0,MU1,MV0,MV1,0,0.9,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/nave ridge 9.0m/tower total 12.9m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
