#!/usr/bin/env python3
"""Hotel Rea, 207 W. State St. Corydon (100004426).
Nomination Text/Photos NOT digitized at NPS pdfhost (placeholder PNG returned 2026-12-31). Substitute evidence: preparer summary (AKAY Consulting: built 1898 by Everett A. Rea concurrent with adjacent bank building, bank second floor originally hotel rooms, Late Victorian, rehabilitated/reopened 2019), NPS data (Architecture/Commerce, Italianate), and exterior photographs viewed: two-story red brick, white-columned sidewalk porch with HOTEL REA frieze, tall ground-floor windows/central door, arched upper windows under decorative cornice; adjacent bank with tan cornice to the east. Match: candidate b04dbb22 point-in-footprint, 702.8 m2. footprintProblem: outline merges hotel + adjacent bank into one 47.8 m row (porch over sidewalk outside outline); hotel/bank split at u=15 estimated from photographs, rear NW bump modelled as hotel rear wing.
u east, v north (m); sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'b04dbb22-c65a-4a28-a17d-7bec71cb91c3', 'version': 1, 'outline': [[-93.3193845, 40.7580745], [-93.3195734, 40.7580731], [-93.3195722, 40.7579793], [-93.3195997, 40.7579792], [-93.3195989, 40.7579088], [-93.3190326, 40.7579127], [-93.319034, 40.7580329], [-93.3193839, 40.7580305], [-93.3193845, 40.7580745]]},
]
import math, sys
from pathlib import Path
REF="100004426"; NAME="Hotel Rea"; GERS="b04dbb22-c65a-4a28-a17d-7bec71cb91c3"
ANG=0; EAVE=8.8; TOTAL=9.4
WALL=[0.45, 0.18, 0.12, 1]; ROOF=[0.35, 0.33, 0.31, 1]; ACCENT=[0.62, 0.72, 0.78, 1]; TEXTURE="brick"  # dark/red brick or clay tile; wall factor written stage 5
ANCHOR=(-93.3193974, 40.75799887)
WKB="010300000001000000090000005b96afcb705457c03db7d09508614440fa6afde3735457c0193d128a086144407dedf4de735457c0c245387705614440eed34c52745457c02d866176056144409bd5f14e745457c0e1acd22703614440e7d6b5076b5457c08ddc894803614440f913950d6b5457c06265d938076144409d572bc9705457c06d6fb724076144405b96afcb705457c03db7d09508614440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(0,0)

    s.walls(-17.0,15.0,-9.7,3.6,0,EAVE); s.box(-17.0,15.0,-9.7,3.6,EAVE-0.15,EAVE,mat="roof")
    s.walls(-14.8,1.1,3.6,8.3,0,EAVE,sides="NEW"); s.box(-14.8,1.1,3.6,8.3,EAVE-0.15,EAVE,mat="roof")
    s.walls(15.0,30.8,-9.7,3.6,0,8.4,mat="trim",sides="NES"); s.box(15.0,30.8,-9.7,3.6,8.25,8.4,mat="roof")

    S=((-17.0,-9.7),(15.0,-9.7)); B=((15.0,-9.7),(30.8,-9.7)); W=((-17.0,3.6),(-17.0,-9.7)); N=((-14.8,8.3),(1.1,8.3))
    for i in range(8):
        t=(i+0.5)/8; s.win(S,t,1.6,5.2,8.0,kind="arch")
    for i in range(6):
        t=(i+0.5)/6
        if i==2: s.win(S,t,2.0,0.2,3.6,kind="door")
        else: s.win(S,t,2.6,0.5,3.6)
    for t in [0.2,0.5,0.8]:
        s.win(B,t,1.8,5.0,7.7,kind="arch"); s.win(B,t,2.4,0.5,3.6)
    for seg,ts in [(W,[0.3,0.7]),(N,[0.2,0.5,0.8])]:
        for t in ts: s.win(seg,t,1.5,1.2,3.8,kind="arch"); s.win(seg,t,1.5,5.2,8.0,kind="arch")

    s.box(-16.5,14.5,-13.0,-9.7,3.7,4.05,mat="trim")
    s.box(-16.5,14.5,-13.15,-12.85,3.35,3.75,mat="trim")     # porch fascia
    for i in range(7): s.column(-15.5+i*4.9,-12.7,0,3.7,r=0.27)  # white sidewalk-porch columns
    s.box(-17.0,15.0,-10.1,-9.5,7.95,8.8,mat="trim")         # HOTEL REA frieze band
    for i in range(9):  # stylised raised lettering blocks on frieze (HOTEL REA)
        u=-8.0+i*1.9; s.box(u,u+0.95,-10.22,-10.08,8.2,8.58,mat="accent")
    s.brackets(((-17.0,-9.7),(15.0,-9.7)),7.95,n=20)        # decorative cornice brackets
    s.band(-17.0,15.0,-9.7,3.6,8.35,8.8,off=0.16)
    s.box(15.0,30.8,-10.05,-9.45,7.9,8.45,mat="trim")        # adjacent bank tan cornice (distinct, lower)
    s.band(15.0,30.8,-9.7,3.6,7.95,8.4,off=0.14)
    s.band(-17.0,15.0,-9.7,3.6,4.45,4.7)
    return s.B.g
if __name__=="__main__":
    spec=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"hand-sculpted from nomination/photos; see README",photo_credit="substitute photographs (nomination not digitized); see README")
    print(write_model(spec,build(),HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
