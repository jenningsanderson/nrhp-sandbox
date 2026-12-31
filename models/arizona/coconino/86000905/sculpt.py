#!/usr/bin/env python3
"""Coconino County Hospital Complex (86000905), Ft. Valley Rd., Flagstaff.
Evidence: Text+Photos not digitized. NPS asset: Colonial Revival, significant 1882/1908, six contributing buildings. Secondary (AHS/survey): 1908 Coconino County Hospital for the Indigent, large two-story rough-cut local tufa/malpais stone building, residential Greek Revival format, gable roof, hipped porch roof over midportion of first story on wooden posts with wooden railing, front entry two doors each flanked by paired windows with arched transoms, arched window openings generally, flat-headed second-story front/rear windows, wide veranda. Mapillary distant/trees, not determinative. Modelled: main hospital block only within merged complex footprint.
MATCH: GERS 5088b147-7c96-4ea4-8445-22df7059fa9f v2 score 39.2 dist 0.8m area 1350.7m2; see README match decision. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: front (+v) azimuth 270deg, modelled main block 24.0x12.5m centred at anchor (OU,OV)=(0.0,0.0) within merged complex footprint in footprint frame; openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="86000905"; NAME="Coconino County Hospital Complex"; GERS="5088b147-7c96-4ea4-8445-22df7059fa9f"
ANG=-270; EAVE=6.8; TOTAL=10.2; W=24.0; D=12.5; OU=0.0; OV=0.0
WALL=[0.5, 0.42, 0.36, 1]; ROOF=[0.34, 0.28, 0.24, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-111.65531593125,35.2250239375)
FOOTPRINTS=[
 {'gersId': '5088b147-7c96-4ea4-8445-22df7059fa9f', 'version': 2, 'outline': [[-111.655017, 35.2249752], [-111.6549717, 35.2250711], [-111.6550018, 35.2251498], [-111.6550024, 35.2251841], [-111.6554791, 35.2251846], [-111.6555556, 35.2251357], [-111.6555818, 35.2251343], [-111.6556071, 35.2250841], [-111.6554804, 35.224975], [-111.6554809, 35.2249523], [-111.6554493, 35.2249519], [-111.6554486, 35.22498], [-111.6553226, 35.2249784], [-111.6552778, 35.2248409], [-111.6552014, 35.2248401], [-111.6551774, 35.2249455], [-111.655017, 35.2249752]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000bd546cccebe95bc09e34c3fccb9c41408ed36b0eebe95bc02be33a21cf9c41408d74ab8cebe95bc0b8d969b5d19c41404cb32f8febe95bc0238a24d5d29c4140896d9c5ef3e95bc00b4856d9d29c41406bad799ff4e95bc0bf54223fd19c414094b65d0df5e95bc09bda6333d19c4140a0617b77f5e95bc0bf2c488ecf9c4140d14a1064f3e95bc074b515fbcb9c4140c5292966f3e95bc07ad4a93ccb9c4140e9eb9ee1f2e95bc027d64e39cb9c4140604dafdef2e95bc086200725cc9c41401ad533cef0e95bc038279b17cc9c4140de324c12f0e95bc0cf262c96c79c4140c752dad1eee95bc0292a768fc79c41400385306deee95bc0f1f09e03cb9c4140bd546cccebe95bc09e34c3fccb9c4140",-111.65531593125,35.2250239375)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def panel_walls(s,u0,u1,v0,v1,h0,h1,mat='wall'):
    # panelized walls (~1.8m panels) vs painter-sort shards on single quads
    for a,b in [((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))]:
        n=max(1,int(max(abs(b[0]-a[0]),abs(b[1]-a[1]))/1.8)+1)
        for i in range(n):
            s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    # Stage 1: footprint lock + massing
    panel_walls(s,U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings on modelled walls
    s.win(F,0.42,1.3,0.3,2.9,'door')
    s.win(F,0.58,1.3,0.3,2.9,'door')
    for _t in (0.13,0.23,0.77,0.87):  # paired arched windows flanking paired entries
        s.win(F,_t,0.82,0.95,3.1,'arch')
    s.win(F,0.42,1.15,2.98,3.5,'arch')  # arched transoms over entries
    s.win(F,0.58,1.15,2.98,3.5,'arch')
    s.win(F,0.18,1.1,4.0,6.1,'rect')
    s.win(F,0.38,1.1,4.0,6.1,'rect')
    s.win(F,0.62,1.1,4.0,6.1,'rect')
    s.win(F,0.82,1.1,4.0,6.1,'rect')
    s.win(Lf,0.3,1.1,0.95,3.1,'arch')
    s.win(Lf,0.3,1.1,4.0,6.1,'rect')
    s.win(Lf,0.7,1.1,0.95,3.1,'arch')
    s.win(Lf,0.7,1.1,4.0,6.1,'rect')
    s.win(Rt,0.3,1.1,0.95,3.1,'arch')
    s.win(Rt,0.3,1.1,4.0,6.1,'rect')
    s.win(Rt,0.7,1.1,0.95,3.1,'arch')
    s.win(Rt,0.7,1.1,4.0,6.1,'rect')
    s.win(Bk,0.25,1.1,4.0,6.1,'rect')
    s.win(Bk,0.5,1.1,4.0,6.1,'rect')
    s.win(Bk,0.75,1.1,4.0,6.1,'rect')
    s.win(Bk,0.5,1.2,0.3,2.8,'door')
    # Refinement + stage-5 fix (az6-1): documented features, dark-glass regular panes
    s.band(U0,U1,V0,V1,6.45,6.8,mat='trim',off=0.1)
    s.band(U0,U1,V0,V1,0,0.55,mat='roof',off=0.07)  # stone foundation
    s.brackets(F,6.45,n=14)
    # hipped veranda over midportion of front, attached
    s.box(OU-7.5,OU+7.5,V1,V1+2.6,0,0.4,mat='trim')
    s.roof_hip(OU-7.5,OU+7.5,V1,V1+2.7,3.65,4.5,1.8,over=0.25)
    for du in (-7.1,-3.6,0,3.6,7.1):
        s.column(OU+du,V1+2.45,0.4,3.65,0.11)
    s.rail(((OU-7.5,V1+2.45),(OU+7.5,V1+2.45)),0.4,1.25,n=16)
    s.steps(((OU-7.5,V1+2.6),(OU+7.5,V1+2.6)),0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.2m from documented stories/form + photo proportion; Overture height 5.8110504150390625 not used directly.",photo_credit="NRHP nomination/inventory evidence; see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
