#!/usr/bin/env python3
"""Reed, Isaac, House (78000337), 30--34 Main St., Newport.
Evidence read/viewed: NPS nomination Text (Section 7) + Photos PDF. c.1869 two-story clapboard Second Empire house, mansard roof with dormers with central segmental pediments, bracketed bay window abutting porch sheltering sidehall entry, molded window heads, 2/2 sash, panelled frieze and paired brackets at cornice; original mansarded section and rear ell only remaining (rear additions/porches removed 1976); photo caption 20x32ft section. Photo viewed: 3-bay front, entry porch left, bay right, two front dormers.
MATCH: REJECTED top ab7f5d08 'The Old Courthouse' (24.7m) and cc397e97 Newport Opera House by name. Chosen b282df49 (14.2m,397m2) is a merged civic-row footprint; its distinct west block (7.8x8.6m in footprint frame, matching 20x32ft section + ell) at the published Reed coordinates/east side of Main St south of Opera House is modelled only, rest of merged footprint not modelled. identity_held assumptive (merged footprint).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 26deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000337"; NAME="Reed, Isaac, House"; GERS="b282df49-4c4c-458e-9c7c-6137be074bee"
ANG=26; EAVE=6.2; TOTAL=9.4
WALL=[0.48, 0.44, 0.4, 1]; ROOF=[0.36, 0.33, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="clapboard"
ANCHOR=(-72.17227883,43.36405885)
FOOTPRINTS=[
 {'gersId': 'b282df49-4c4c-458e-9c7c-6137be074bee', 'version': 2, 'outline': [[-72.1722855, 43.3641164], [-72.1725252, 43.3640313], [-72.172478, 43.3639612], [-72.1723922, 43.3639917], [-72.1723668, 43.3639539], [-72.1720362, 43.3640713], [-72.1720826, 43.3641404], [-72.172172, 43.3641087], [-72.1721812, 43.3641223], [-72.1722686, 43.3640913], [-72.1722855, 43.3641164]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000cd04c3b9060b52c0f8f7be5d9bae454018ef22a70a0b52c0351ce09398ae4540e3512ae1090b52c0a781d54796ae454079454b79080b52c0fac1af4797ae4540a33ac20e080b52c036e0980a96ae4540992e1fa4020b52c0c3746be399ae45407bcdbc66030b52c0809312279cae45405d52b5dd040b52c03458271d9bae45401bbf4b04050b52c0451f3d8f9bae45402cc8e072060b52c00a21318b9aae4540cd04c3b9060b52c0f8f7be5d9bae4540",-72.17227883,43.36405885)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-19.3,-11.5,-2.6,6.0; W=U1-U0; D=V1-V0
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,9.0,2.3,over=0.35)  # steep mansard
    s.box(U0+2.1,U1-2.1,V0+2.1,V1-2.1,8.95,9.4,mat='roof')  # mansard cap
    for t in (0.18,0.5,0.82):
        s.win(F,t,1.05,3.7,5.8)
        cu=U0+t*W; s.box(cu-0.68,cu+0.68,V1-0.02,V1+0.14,5.8,6.02,mat='trim')  # stage6: molded window heads
    s.walls(U0+3.9,U1-0.5,V1,V1+0.75,0.55,3.35)  # bracketed bay, right of entry (inside merged outline)
    s.win(((U0+3.9,V1+0.75),(U1-0.5,V1+0.75)),0.5,1.25,0.95,3.0)
    s.win(F,0.18,1.15,0.2,2.9,'door')
    s.dormer(U0+1.9,V1-0.5,'N',6.55,w=1.25,h=1.75,depth=1.5)
    s.dormer(U1-1.9,V1-0.5,'N',6.55,w=1.25,h=1.75,depth=1.5)
    for seg in (Lf,Rt):
     for t in (0.3,0.68): s.win(seg,t,0.95,1.0,2.9); s.win(seg,t,0.95,3.7,5.8)
    s.box(U0+0.15,U0+3.3,V1,V1+1.15,3.35,3.62,mat='trim')  # entry porch roof
    s.column(U0+0.45,V1+0.95,0.2,3.35,0.11); s.column(U0+3.0,V1+0.95,0.2,3.35,0.11)
    s.box(U0+0.7,U0+2.75,V1+0.85,V1+1.2,3.62,4.05,mat='trim')  # broken-pediment suggestion
    s.band(U0,U1,V0,V1,5.72,6.2,mat='trim',off=0.1)
    s.brackets(((U0,V1+0.3),(U1,V1+0.3)),6.15,n=7)
    s.box(U0+3.75,U1-0.35,V1,V1+0.9,3.35,3.6,mat='trim')
    # stage5: rear ell (surviving original section) behind main block
    s.walls(U0+0.4,U0+4.4,V0-6.2,V0,0,5.2)  # stage6: ell eave raised, upper windows clear of eave
    s.roof_gable(U0+0.4,U0+4.4,V0-6.2,V0+0.4,5.2,6.9,axis='v',over=0.3)
    for seg in (((U0+0.4,V0-6.2),(U0+0.4,V0)),((U0+4.4,V0),(U0+4.4,V0-6.2))):
        for t in (0.3,0.7): s.win(seg,t,0.9,1.0,2.9); s.win(seg,t,0.9,3.5,4.8)
    for t in (0.3,0.7): s.win(((U0+4.4,V0-6.2),(U0+0.4,V0-6.2)),t,0.9,1.0,2.9)
    s.chimney(U0+2.4,V0-5.2,5.6,7.4,0.65)
    for cu in (U0+1.9,U1-1.9):  # stage5: segmental-pediment dormer caps
        s.box(cu-0.78,cu+0.78,V1-0.72,V1-0.28,8.28,8.52,mat='trim')
        s.box(cu-0.5,cu+0.5,V1-0.68,V1-0.32,8.52,8.72,mat='trim')
    for i in range(6):  # stage5: panelled frieze panels + paired brackets, front
        u=U0+0.7+i*1.25; s.box(u-0.42,u+0.42,V1-0.02,V1+0.1,5.78,6.14,mat='accent')
    # stage6: duplicate second brackets() call removed (was doubled at cornice)
    s.chimney(U0+2.2,V0+2.4,8.2,10.0,0.7)
    s.steps(F,0.18,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/mansard top 9.4m from two-story form + dormered mansard in photo; Overture merged h3.87 rejected.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
