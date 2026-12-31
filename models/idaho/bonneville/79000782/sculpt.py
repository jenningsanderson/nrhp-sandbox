#!/usr/bin/env python3
"""U.S. Post Office (79000782), 581 Park Ave., Idaho Falls, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-9). 1914-16 Federal Office Building/Post Office, 78x88ft, buff brick two storeys on stone foundation, five-bay Park Ave front, three central bays with 13ft arched openings between two-storey pilasters, stone entablature+balustrade, flat roof, four bays north/south sides. Photo front/south from Park Ave, entry detail.
MATCH: Score38.4 dist1.6m margin over next 14.1; footprint main block 24.5x27.7m matches documented 78x88ft (23.8x26.8m); east wing strip in footprint modelled lower. Rejected named law-office blocks.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 151deg, model block 24.4x27.7m; merged/addition extents inset/demoted as noted.
No procedural generator; explicit dimensions from evidence. Plain dark sash/arch openings, seated features, no X/star/diamond muntins."""
import math, sys
from pathlib import Path
REF="79000782"; NAME='U.S. Post Office'; GERS="23f1e777-c174-43b3-9641-9a3e8373dbc7"
ANG=151; EAVE=9.8; TOTAL=10.7
MU0=-20.4; MU1=4.0; MV0=-15.4; MV1=12.3; W=MU1-MU0; D=MV1-MV0
WALL=[0.62, 0.45, 0.3, 1]; ROOF=[0.28, 0.26, 0.24, 1]; ACCENT=[0.8, 0.74, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-112.0400076,43.4942703)
FOOTPRINTS=[{'gersId': '23f1e777-c174-43b3-9641-9a3e8373dbc7', 'version': 2, 'outline': [[-112.0401013, 43.4942373], [-112.0400899, 43.4942324], [-112.0401247, 43.4941927], [-112.0398609, 43.4940837], [-112.039778, 43.4941937], [-112.0396965, 43.4943038], [-112.039958, 43.4944089], [-112.0399955, 43.4943586], [-112.0400905, 43.4943955], [-112.040148, 43.4943198], [-112.0400672, 43.4942878], [-112.0400958, 43.4942506], [-112.0400926, 43.494249], [-112.0401013, 43.4942373]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e000000bc010b0591025cc04ffbf72a43bf454098593ad590025cc0d24fdd0143bf4540c290306791025cc00236d6b441bf4540e778bb148d025cc04b7e7a223ebf45406b4606b98b025cc0d2b139bd41bf4540015130638a025cc0eea4cf5845bf4540abcdffab8e025cc0f92c74ca48bf45402e1f49498f025cc088bf812447bf45405798bed790025cc011e50b5a48bf4540fdbfeac891025cc0f46107df45bf45401b69047690025cc0e9e797d244bf45403f6df9ed90025cc0a283899a43bf4540f1738de090025cc0558a1d8d43bf4540bc010b0591025cc04ffbf72a43bf4540",-112.0400076,43.4942703)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def winS(u,w,h0,h1,kind='rect',v=None):
        v=MV0 if v is None else v; s.win(((MU0,v),(MU1,v)),(u-MU0)/W,w,h0,h1,kind,mat='roof')
    def winN(u,w,h0,h1,kind='rect',v=None):
        v=MV1 if v is None else v; s.win(((MU1,v),(MU0,v)),(MU1-u)/W,w,h0,h1,kind,mat='roof')
    def winE(v,w,h0,h1,kind='rect',u=None):
        u=MU1 if u is None else u; s.win(((u,MV0),(u,MV1)),(v-MV0)/D,w,h0,h1,kind,mat='roof')
    def winW(v,w,h0,h1,kind='rect',u=None):
        u=MU0 if u is None else u; s.win(((u,MV1),(u,MV0)),(MV1-v)/D,w,h0,h1,kind,mat='roof')
    s.walls(MU0,MU1,MV0,MV1,0,EAVE)
    s.box(MU0,MU1,MV0,MV1,EAVE,TOTAL-0.4,mat='roof')
    s.walls(4.0,12.6,-9.0,0.7,0,4.6)
    s.box(4.0,12.6,-9.0,0.7,4.6,5.0,mat='roof')
    for v in (-11,-5.5,0,5.5,10):
        winW(v,2.2,1.2,5.2,'arch'); winW(v,1.6,6.2,8.8)
    winW(-2.8,2.0,0.8,4.6,'door')
    for u in (-16,-10,-4,1):
        winS(u,1.7,1.4,5.0,'arch'); winS(u,1.5,6.2,8.8); winN(u,1.7,1.4,5.0,'arch'); winN(u,1.5,6.2,8.8)
    for v in (-10,-3,4,10): winE(v,1.5,6.2,8.8)
    s.band(MU0,MU1,MV0,MV1,0,1.0,mat='trim',off=0.09)
    s.band(MU0,MU1,MV0,MV1,9.0,9.8,mat='trim',off=0.12)
    s.band(MU0,MU1,MV0,MV1,10.3,10.7,mat='trim',off=0.05)
    for v in (-13.5,-8.2,-2.8,2.8,8.2,12.0): s.box(MU0-0.35,MU0+0.15,v-0.35,v+0.35,1.0,9.0,mat='wall')
    s.steps(((MU0,-6),(MU0,0.5)),0.5,w=3.4,top=0.9,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.8m/total 10.7m from nomination stories/dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
