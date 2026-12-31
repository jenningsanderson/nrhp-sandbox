#!/usr/bin/env python3
"""La Iglesia Metodista Mexicana, El Divino Redentor (85000147), 319 S. San Francisco St., Flagstaff.
Evidence: Section 7 + Photos viewed: 1891 one-story vernacular Gothic Revival wood church (moved 1925, tower lowered), east front, squat bell tower at southeast corner with entry at its base (double doors, round-arched fanlight, rectangular louver above and on south side, gable cap on exposed trusses), double Gothic-arched window right of entry, three Gothic windows each north/south, wood-shake gable roof, shiplap/asbestos-shingle siding, volcanic-rock foundation, concrete steps with pipe railings, sign board over entry, small chimney at northeast roof corner.
MATCH: GERS f355262b-6cdc-47d1-a91c-913c816f99a3 v2 score 34.3 dist 5.7m area 119.2m2; see README match decision. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: front (+v) azimuth 90deg, modelled block 9.5x12.0m (114m2, within 119.2m2 footprint) centred at (OU,OV)=(0.0,0.0) in footprint frame; openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="85000147"; NAME="La Iglesia Metodista Mexicana, El Divino Redentor"; GERS="f355262b-6cdc-47d1-a91c-913c816f99a3"
ANG=-90; EAVE=4.6; TOTAL=7.8; W=9.5; D=12.0; OU=0.0; OV=0.0
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.42, 0.34, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-111.649991075,35.192756375)
FOOTPRINTS=[
 {'gersId': 'f355262b-6cdc-47d1-a91c-913c816f99a3', 'version': 2, 'outline': [[-111.6499091, 35.1927788], [-111.6500374, 35.192816], [-111.650073, 35.192734], [-111.6499448, 35.1926967], [-111.6499091, 35.1927788]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000dc77561c98e95bc05aaec8f9ac984140528b77369ae95bc0a112d731ae984140cfc0c8cb9ae95bc0e469f981ab984140230d13b298e95bc008461449aa984140dc77561c98e95bc05aaec8f9ac984140",-111.649991075,35.192756375)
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
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)
    panel_walls(s,U0,U0+3.4,V1-3.2,V1+1.2,0,6.6)  # squat SE tower projecting to anchor east front
    s.roof_gable(U0,U0+3.4,V1-3.2,V1+1.2,6.6,7.8,axis='v',over=0.3)
    # Stage 2: openings on modelled walls
    s.win(F,0.68,1.9,1.1,3.6,'gothic')
    s.win(Lf,0.25,0.95,1.1,3.6,'gothic')
    s.win(Lf,0.5,0.95,1.1,3.6,'gothic')
    s.win(Lf,0.75,0.95,1.1,3.6,'gothic')
    s.win(Rt,0.25,0.95,1.1,3.6,'gothic')
    s.win(Rt,0.5,0.95,1.1,3.6,'gothic')
    s.win(Rt,0.72,0.95,1.1,3.6,'gothic')
    s.win(Bk,0.25,1.1,0.2,2.6,'door')
    # Refinement + stage-5 fix (az6-1): documented features, dark-glass regular panes
    s.win(((U0,V1+1.2),(U0+3.4,V1+1.2)),0.5,1.6,0.35,2.9,'door')
    s.win(((U0,V1+1.2),(U0+3.4,V1+1.2)),0.5,1.5,2.95,3.75,'arch')
    s.win(((U0,V1+1.2),(U0+3.4,V1+1.2)),0.5,1.3,4.9,6.4,'rect')
    s.win(((U0,V1-3.2),(U0,V1+1.2)),0.62,1.2,4.9,6.4,'rect')
    for _h in (5.25,5.65,6.05):  # louver slats
        s.box(U0+1.05,U0+2.35,V1+1.2,V1+1.34,_h,_h+0.09,mat='trim')
    s.box(U0+0.5,U0+2.9,V1+1.2,V1+1.36,4.05,4.65,mat='trim')  # sign board, no lettering
    s.steps(((U0,V1+1.2),(U0+3.4,V1+1.2)),0.5,w=2.2,top=0.55,n=4)
    s.band(U0,U1,V0,V1,0,0.55,mat='roof',off=0.08)  # volcanic-rock foundation
    s.chimney(U1-0.7,V1-1.2,5.9,7.75,0.45)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.8m from documented stories/form + photo proportion; Overture height 4.707226276397705 not used directly.",photo_credit="NRHP nomination/inventory evidence; see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
