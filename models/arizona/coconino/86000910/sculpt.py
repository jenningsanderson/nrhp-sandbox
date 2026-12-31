#!/usr/bin/env python3
"""Campbell, H. E., House (86000910), 215 Leroux, Flagstaff.
Evidence: Text+Photos not digitized; inventory form via NPS asset OCR: H.E. Campbell House 1890, Queen Anne/Neo-Colonial transitional double-ell house, 1 story (tall), 40x50 ft, hip roof asphalt shingles, box cornice, 1/1 double-hung wood windows (some infilled multi-light), central recessed wood entry, central entry porch. Mapillary 1401545944888906 by mapillary01730 (CC BY-SA) viewed: hip-roof house behind stone wall, brick chimney, porch. No dormer evidenced, none modelled.
MATCH: GERS 8953f6a0-c764-4602-ac32-217833f70add v2 score 36.9 dist 3.1m area 233.4m2; see README match decision. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: front (+v) azimuth 270deg, modelled main block 12.2x12.5m centred at anchor + double-ell wings (documented 40x50ft overall) in footprint frame; openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="86000910"; NAME="Campbell, H. E., House"; GERS="8953f6a0-c764-4602-ac32-217833f70add"
ANG=-270; EAVE=4.6; TOTAL=7.6; W=12.2; D=12.5; OU=0.0; OV=0.0
WALL=[0.8, 0.76, 0.66, 1]; ROOF=[0.36, 0.32, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.64830886153847,35.200046353846155)
FOOTPRINTS=[
 {'gersId': '8953f6a0-c764-4602-ac32-217833f70add', 'version': 2, 'outline': [[-111.648314, 35.200086], [-111.648385, 35.2001095], [-111.6484027, 35.2000737], [-111.6484214, 35.2000802], [-111.6484563, 35.2000127], [-111.6482644, 35.1999481], [-111.6482466, 35.1999846], [-111.6482568, 35.199988], [-111.6482367, 35.2000089], [-111.6482149, 35.2000531], [-111.6482601, 35.2000681], [-111.6482513, 35.2000858], [-111.648305, 35.2001039], [-111.648314, 35.200086]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e0000007ee200fa7de95bc09831056b9c994140e38dcc237fe95bc0390f27309d994140d7c8096e7fe95bc01525d7039c994140b3c178bc7fe95bc0e0c95d3a9c994140a758da4e80e95bc070a422049a9941404f4af7297de95bc0dc323be69799414090af4edf7ce95bc0115a6a189999414037da160a7de95bc0d5cbef349999414049a4c8b57ce95bc0583442e499994140ea11595a7ce95bc051fb08579b9941404f33ee177de95bc0873cddd49b994140ba4505f37ce95bc06eb257699c994140543541d47de95bc0aa262d019d9941407ee200fa7de95bc09831056b9c994140",-111.64830886153847,35.200046353846155)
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
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,min(W,D)*0.32,over=0.4)
    panel_walls(s,U0-3.2,U0+0.8,V0+1.5,V0+8.5,0,4.3)  # west ell
    s.roof_hip(U0-3.2,U0+0.8,V0+1.5,V0+8.5,4.3,6.3,1.4,over=0.3)
    panel_walls(s,U1-0.8,U1+2.8,V1-8.0,V1-1.0,0,4.3)  # east ell (double-ell plan)
    s.roof_hip(U1-0.8,U1+2.8,V1-8.0,V1-1.0,4.3,6.3,1.3,over=0.3)
    s.win(((U0-3.2,V0+1.5),(U0-3.2,V0+8.5)),0.3,1.0,0.95,2.95,'rect')
    s.win(((U0-3.2,V0+1.5),(U0-3.2,V0+8.5)),0.7,1.0,0.95,2.95,'rect')
    s.win(((U1+2.8,V1-1.0),(U1+2.8,V1-8.0)),0.35,1.0,0.95,2.95,'rect')
    s.win(((U1+2.8,V1-1.0),(U1+2.8,V1-8.0)),0.72,1.0,0.95,2.95,'rect')
    s.band(U0-3.2,U0+0.8,V0+1.5,V0+8.5,4.05,4.3,mat='trim',off=0.08)
    s.band(U1-0.8,U1+2.8,V1-8.0,V1-1.0,4.05,4.3,mat='trim',off=0.08)
    # Stage 2: openings on modelled walls
    s.win(F,0.5,1.3,0.3,2.8,'door')
    s.win(F,0.2,1.15,0.95,2.95,'rect')
    s.win(F,0.8,1.15,0.95,2.95,'rect')
    s.win(Lf,0.2,1.05,0.95,2.95,'rect')
    s.win(Lf,0.45,1.05,0.95,2.95,'rect')
    s.win(Lf,0.7,1.05,0.95,2.95,'rect')
    s.win(Lf,0.9,1.05,0.95,2.95,'rect')
    s.win(Rt,0.2,1.05,0.95,2.95,'rect')
    s.win(Rt,0.45,1.05,0.95,2.95,'rect')
    s.win(Rt,0.7,1.05,0.95,2.95,'rect')
    s.win(Bk,0.3,1.05,0.95,2.95,'rect')
    s.win(Bk,0.6,1.15,0.3,2.7,'door')
    s.win(Bk,0.85,1.05,0.95,2.95,'rect')
    # Refinement + stage-5 fix (az6-1): documented features, dark-glass regular panes
    s.band(U0,U1,V0,V1,4.35,4.6,mat='trim',off=0.09)
    s.box(OU-3.2,OU+3.2,V1,V1+2.2,0,0.4,mat='trim')
    s.roof_hip(OU-3.2,OU+3.2,V1,V1+2.3,3.5,4.35,1.5,over=0.25)
    for du in (-2.9,-1.0,1.0,2.9):
        s.column(OU+du,V1+2.05,0.4,3.5,0.09)
    s.rail(((OU-3.2,V1+2.05),(OU+3.2,V1+2.05)),0.4,1.2,n=9)
    s.steps(((OU-3.2,V1+2.2),(OU+3.2,V1+2.2)),0.5,w=2.0,top=0.5,n=3)
    s.chimney(OU+2.5,OV-1.5,6.0,7.9,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.6m from documented stories/form + photo proportion; Overture height 6.035799026489258 not used directly.",photo_credit="NRHP nomination/inventory evidence; see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
