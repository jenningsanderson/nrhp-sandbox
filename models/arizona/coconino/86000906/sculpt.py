#!/usr/bin/env python3
"""La Cuidad de Mexico Grocery (86000906), 217 S. San Francisco, Flagstaff.
Evidence: Text+Photos not digitized; inventory form via NPS asset OCR: La Cuidad de Mexico Grocery, 1923, Neo-Colonial, 2 stories, 50x100 ft, adobe/stone/brick, tufa stone/brick/wood/stucco walls, concrete/stone foundation, hip roof, exposed rafters, 1/1 double-hung wood windows, central/recessed storefront doors, segmental-arched display windows; locally rare two-story store/residence. Mapillary distant, not determinative.
MATCH: GERS 482281e2-c4c3-4b64-9635-e4041c7c2b65 v1 score 34.9 dist 5.1m area 664.0m2; see README match decision. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: front (+v) azimuth 105deg, modelled block 15.2x30.0m (documented 50x100ft) centred at (OU,OV)=(2.0,0.0) in footprint frame; openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="86000906"; NAME="La Cuidad de Mexico Grocery"; GERS="482281e2-c4c3-4b64-9635-e4041c7c2b65"
ANG=-105; EAVE=7.0; TOTAL=9.4; W=15.2; D=30.0; OU=2.0; OV=0.0
WALL=[0.66, 0.5, 0.38, 1]; ROOF=[0.4, 0.32, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-111.64983911666667,35.19398435)
FOOTPRINTS=[
 {'gersId': '482281e2-c4c3-4b64-9635-e4041c7c2b65', 'version': 1, 'outline': [[-111.6496404, 35.1941094], [-111.6498375, 35.1941674], [-111.6499181, 35.1939844], [-111.6499053, 35.1939807], [-111.6499589, 35.1938592], [-111.6497745, 35.193805], [-111.6496404, 35.1941094]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000430a54b593e95bc0506caa93d8984140b98d06f096e95bc08479347ada9841400525164298e95bc093f7167bd4984140d03f660c98e95bc010470d5cd4984140a0cf36ed98e95bc0ad03d660d098414096d1c8e795e95bc090662c9ace984140430a54b593e95bc0506caa93d8984140",-111.64983911666667,35.19398435)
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
    panel_walls(s,U0,U1,V0,V1,3.7,EAVE,mat='trim')  # stucco upper story over tufa/stone ground floor
    # Stage 2: openings on modelled walls
    s.win(F,0.5,1.8,0.2,3.0,'door')
    for _t in (0.13,0.27,0.73,0.87):  # paired segmental-arch display panes
        s.win(F,_t,1.15,0.55,3.1,'arch')
    s.win(F,0.2,1.1,4.1,6.3,'rect')
    s.win(F,0.4,1.1,4.1,6.3,'rect')
    s.win(F,0.6,1.1,4.1,6.3,'rect')
    s.win(F,0.8,1.1,4.1,6.3,'rect')
    s.win(Lf,0.2,1.0,1.0,3.0,'rect')
    s.win(Lf,0.45,1.0,1.0,3.0,'rect')
    s.win(Lf,0.7,1.0,1.0,3.0,'rect')
    s.win(Lf,0.2,1.0,4.1,6.3,'rect')
    s.win(Lf,0.45,1.0,4.1,6.3,'rect')
    s.win(Lf,0.7,1.0,4.1,6.3,'rect')
    s.win(Rt,0.25,1.0,1.0,3.0,'rect')
    s.win(Rt,0.55,1.0,1.0,3.0,'rect')
    s.win(Rt,0.25,1.0,4.1,6.3,'rect')
    s.win(Rt,0.55,1.0,4.1,6.3,'rect')
    s.win(Bk,0.4,1.2,0.2,2.8,'door')
    s.win(Bk,0.7,1.0,4.1,6.3,'rect')
    # Refinement + stage-5 fix (az6-1): documented features, dark-glass regular panes
    s.band(U0,U1,V0,V1,3.35,3.7,mat='trim',off=0.1)
    s.brackets(F,6.95,n=9)  # exposed rafter tails, all elevations
    s.brackets(Bk,6.95,n=9); s.brackets(Lf,6.95,n=16); s.brackets(Rt,6.95,n=16)
    for _du in (-7.0,0,7.0):  # brick front piers (mixed tufa/brick/stucco)
        s.box(OU+_du-0.42,OU+_du+0.42,V1,V1+0.38,0,3.7,mat='roof')
    s.box(OU-3.4,OU+3.4,V1,V1+0.45,3.75,4.35,mat='trim')  # sign band, no lettering
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.4m from documented stories/form + photo proportion; Overture height None not used directly.",photo_credit="NRHP nomination/inventory evidence; see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
