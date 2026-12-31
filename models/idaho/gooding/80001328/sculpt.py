#!/usr/bin/env python3
"""Citizens State Bank (80001328), 3rd Ave. and Main St., Gooding, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1916 one-story brick Classical bank, two bays: plate-glass window with three transoms in right bay, inset entry with sandstone pediment in other bay, banded brick pilasters, brick cornice with stone cap, raised foundation with two casement basement windows. Photos viewed from east and northeast (SW corner 3rd/Main).
MATCH: Chosen b4f1edf5 v4 score29.0 dist11.0m area1266m2, nearest <=25m assumptive flagged; outline is a merged commercial block far larger than the bank, so bank modelled at photo scale inside it and placement within merged footprint is approximate. Rejected 1c65c87a (940m2 north block), 1e8a9cab/f67877c5 (east fragments).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 7.6m (25ft) at 90deg, v depth 14.6m (48ft banking room, full width).
STAGE-5 RE-ROOT (match-bug correction): corrected top candidate 0c9b961d v4 score39.2 dist0.8m area2648.0m2 replaces wrong footprint ~60-150m from NRHP point. Identity check: merged 37x91m block, height 5.39m~eave; bank placed at NE corner (3rd/Main, east front) at documented 25x48ft. Anchor=vertex-mean [-114.71339567, 42.9422044].
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001328"; NAME='Citizens State Bank'; GERS="0c9b961d-36ba-408b-82d2-7cc02a3b9ded"
ANG=90; EAVE=5.4; TOTAL=6.3; W=7.6; D=14.6
WALL=[0.5, 0.3, 0.24, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.16, 0.2, 0.24, 1]  ; TEXTURE="brick"  # dark glass accent
ANCHOR=(-114.71339567,42.9422044)
FOOTPRINTS=[
 {'gersId': '0c9b961d-36ba-408b-82d2-7cc02a3b9ded', 'version': 4, 'outline': [[-114.7135394, 42.9418744], [-114.7135396, 42.9418067], [-114.7130852, 42.9418061], [-114.7130831, 42.9426298], [-114.7135107, 42.9426303], [-114.7135109, 42.9425577], [-114.7133929, 42.9425575], [-114.713393, 42.9424908], [-114.7135271, 42.942491], [-114.7135275, 42.9423584], [-114.7134497, 42.9423583], [-114.71345, 42.9422209], [-114.7133508, 42.9422207], [-114.713351, 42.9421481], [-114.7134609, 42.9421482], [-114.7134613, 42.9420147], [-114.7132118, 42.9420144], [-114.713212, 42.9419427], [-114.7134282, 42.941943], [-114.7134283, 42.9418743], [-114.7135394, 42.9418744]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001500000014da28a1aaad5cc0467820578f784540a999ffa1aaad5cc0acd3371f8d784540be501b30a3ad5cc02f562f1a8d78454024754c27a3ad5cc0159ee117a87845402676c828aaad5cc0fd5b131ca8784540bb359f29aaad5cc0e70b10bba5784540b6acb13aa8ad5cc0bd8c62b9a5784540800c1d3ba8ad5cc0f463dd89a3784540d2d3916daaad5cc01de38a8ba3784540fc523f6faaad5cc0328e36339f784540d335ee28a9ad5cc09dce5f329f7845403255302aa9ad5cc0c98dc7b19a784540d4241d8aa7ad5cc09f0e1ab09a78454069e4f38aa7ad5cc088be164f98784540621ee857a9ad5cc01d7eed4f987845408c9d9559a9ad5cc0f66c0cf093784540c3071b43a5ad5cc0372e88ed9378454058c7f143a5ad5cc05c9a119491784540d3c2c0cea8ad5cc01bd99596917845409e222ccfa8ad5cc0b1b849568f78454014da28a1aaad5cc0467820578f784540",-114.71339567,42.9422044)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Merged block: bank at NE corner. u=north, v=west; centre offset from anchor.
    CU,CV=43.3,-18.3; Fv=CV-D2  # east front face
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2-0.18,CU+W2+0.18,CV-D2-0.18,CV+D2+0.18,EAVE,TOTAL,mat='wall')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0,0.9,mat='trim',off=0.08)
    F=((CU+W2,Fv),(CU-W2,Fv)); N=((CU+W2,Fv),(CU+W2,CV+D2))
    s.win(F,0.72,2.6,1.2,4.3)   # plate glass, right bay
    s.win(F,0.28,1.5,0.9,3.9,'door')  # inset entry
    for t in (0.14,0.3): s.win(N,t,1.0,1.5,4.2)  # side windows visible in NE photo
    for t in (0.35,0.65): s.win(F,t,0.9,0.15,0.75)  # basement casements
    for du in (-3.55,0,3.55): s.box(CU+du-0.28,CU+du+0.28,Fv-0.22,Fv,0.8,EAVE,mat='wall')
    for h in (2.0,3.1,4.2): s.box(CU-0.3,CU+0.3,Fv-0.28,Fv-0.2,h,h+0.18,mat='trim')
    du=CU+W2-0.28*W  # entry centre u
    s.prism([(du-1.3,Fv-0.55),(du+1.3,Fv-0.55),(du,Fv-0.55)],4.05,4.75,mat='trim')
    s.steps(F,0.28,w=2.0,top=0.9,n=4)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,4.9,5.4,mat='trim',off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 6.3m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
