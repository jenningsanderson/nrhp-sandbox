#!/usr/bin/env python3
"""Montrose City Hall (82002309), 433 S. 1st St., Montrose, Colorado.
Evidence: Nomination + Photo 1 viewed: vernacular Art Deco two-story red/yellow brick geometric cross/diamond patterns quoins battlement parapet flat roof curvilinear east parapet, multi-pane sash lugsills, arched south/east entrances.
MATCH: score115 point-in+name+address margin98; 874m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 42.3deg, W=48.1m D=33.9m centred CU=-2.43 CV=-1.32 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002309"; NAME='Montrose City Hall'; GERS="30884973-6bd4-478e-80bf-5a67c68bd786"
ANG=42.3; EAVE=8.2; TOTAL=9.2; W=48.1; D=33.9; CU=-2.43; CV=-1.32
WALL=[0.72, 0.54, 0.42, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.86, 0.8, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-107.87535595416666,38.479476975000004)
FOOTPRINTS=[
 {'gersId': '30884973-6bd4-478e-80bf-5a67c68bd786', 'version': 2, 'outline': [[-107.8750605, 38.4794655], [-107.8751996, 38.4795919], [-107.8752494, 38.4795583], [-107.8752977, 38.4796021], [-107.8752229, 38.4796526], [-107.8752959, 38.4797021], [-107.8755004, 38.4795644], [-107.8754886, 38.4795533], [-107.8756925, 38.4794157], [-107.8756403, 38.4793673], [-107.8754326, 38.4795161], [-107.8754467, 38.479529], [-107.8753332, 38.4796054], [-107.875263, 38.4795415], [-107.87531, 38.4795099], [-107.8752698, 38.4794734], [-107.8754103, 38.4793789], [-107.8754478, 38.479413], [-107.8755227, 38.4793625], [-107.8753922, 38.4792438], [-107.8753234, 38.4792901], [-107.8753516, 38.4793157], [-107.8752106, 38.4794108], [-107.8751812, 38.4793841], [-107.8750605, 38.4794655]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000005F61C1FD00F85AC0B80721205F3D43403ADE2E4503F85AC098F67244633D4340FE350F1604F85AC03F83972A623D4340E6F0A4E004F85AC0E54B039A633D4340750DE9A603F85AC07F38A341653D4340AA3418D904F85AC048A9DFE0663D4340A368D43208F85AC0B629C35D623D43405541560108F85AC02D18A600623D43408F368E580BF85AC02F58607E5D3D4340D1E39C7D0AF85AC0CB225EE85B3D43408BB6741607F85AC0E6B397C8603D43400879985107F85AC0E63DCE34613D434098C68A7505F85AC014FEB1B5633D434087191A4F04F85AC093C9A99D613D434027F73B1405F85AC0DA4D9594603D43404B8B9F6B04F85AC0A62666625F3D43403845ECB806F85AC03CF2AC495C3D4340BB96355607F85AC07D23BA675D3D4340F6D95C9008F85AC0E3361AC05B3D43401A8B016D06F85AC0C7E75FDC573D43401B1B704C05F85AC0F665C460593D434015A0B7C205F85AC0CCFA83375A3D43403407527303F85AC0B2AC45555D3D4340BD0402F802F85AC077DC4B755C3D43405F61C1FD00F85AC0B80721205F3D4340",-107.87535595416666,38.479476975000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.5,EAVE+0.12,mat='trim',off=0.1)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=8; SB=7
    for i,(h0,h1) in enumerate([(0.9, 3.55), (5.1, 7.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-2.6,CU+2.6,CV+D2-0.3,CV+D2+0.5,8.2,10.6,mat='wall')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,7.4,8.2,mat='trim',off=0.1)
    s.steps(F,0.5,w=3.4,top=0.7,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
