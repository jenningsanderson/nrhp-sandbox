#!/usr/bin/env python3
"""Clark, J. M., House (84000446), 503 N. Humphreys St., Flagstaff.
Evidence: Section 7 + Photos viewed: 1911 1.5-story Craftsman Bungalow, ca.50x60 ft, malpais rock first floor, stucco half-timbered gable ends, cross-gabled asphalt roof (main N-S gable intersected by broad east porch gable; NOT collapsed to single gable), low pitch, overhanging eaves/exposed rafters/knee braces, central three-bay east porch on four battered malpais columns, large round-arched multi-light transom in east gable, massive battered malpais chimney on south elevation, rear gabled dormer with triple 9/1 window and small stone chimney, diamond-transom complex window units flanking entry.
MATCH: GERS a4c85ba8-c06d-43fb-999f-1aa861ac9b58 v2 score 29.0 dist 11.0m area 254.9m2; see README match decision. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: front (+v) azimuth 105deg, modelled block 18.0x14.5m centred at (OU,OV)=(2.0,0.0) in footprint frame; openings on modelled walls only.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84000446"; NAME="Clark, J. M., House"; GERS="a4c85ba8-c06d-43fb-999f-1aa861ac9b58"
ANG=-105; EAVE=4.6; TOTAL=6.9; W=18.0; D=14.5; OU=2.0; OV=0.0
WALL=[0.36, 0.3, 0.26, 1]; ROOF=[0.3, 0.24, 0.2, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-111.64934146,35.203128400000004)
FOOTPRINTS=[
 {'gersId': 'a4c85ba8-c06d-43fb-999f-1aa861ac9b58', 'version': 2, 'outline': [[-111.6492999, 35.2030389], [-111.6492521, 35.2031408], [-111.6492951, 35.2031543], [-111.6492702, 35.2032074], [-111.6493839, 35.2032434], [-111.6494139, 35.2031799], [-111.6493953, 35.2031741], [-111.6494454, 35.203067], [-111.649333, 35.2030314], [-111.6493258, 35.2030468], [-111.6492999, 35.2030389]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000f3f22a218ee95bc06da8bd2dfd994140ff16ae588de95bc0dc3d8a84009a4140fffc080d8ee95bc05945c9f5009a41401dd198a48de95bc010a738b3029a414022437d818fe95bc05d1036e1039a4140578451ff8fe95bc02fda88cc019a414045eb4db18fe95bc07672e19b019a41406962708390e95bc0cbf27519fe994140abcdffab8ee95bc0d287d3eefc994140bddccc8d8ee95bc05bc70270fd994140f3f22a218ee95bc06da8bd2dfd994140",-111.64934146,35.203128400000004)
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
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.5,gable='trim')  # stucco gable ends vs malpais walls
    # Stage 2: openings on modelled walls
    s.win(F,0.5,1.3,0.2,2.7,'door')
    s.win(F,0.22,2.2,0.9,2.8,'rect')
    s.win(F,0.78,2.2,0.9,2.8,'rect')
    s.win(Lf,0.25,1.6,0.9,2.7,'arch')
    s.win(Lf,0.55,1.8,0.9,2.7,'rect')
    s.win(Lf,0.85,1.1,0.2,2.5,'door')
    s.win(Rt,0.3,0.8,1.6,2.6,'rect')
    s.win(Rt,0.7,0.8,1.6,2.6,'rect')
    s.win(Rt,0.5,2.0,0.9,2.8,'rect')
    s.win(Bk,0.2,0.9,0.9,2.7,'rect')
    s.win(Bk,0.4,1.2,0.9,2.7,'rect')
    s.win(Bk,0.6,1.2,0.9,2.7,'rect')
    s.win(Bk,0.82,0.9,0.9,2.7,'rect')
    # Refinement + stage-5 fix (az6-1): documented features, dark-glass regular panes
    # cross-gable: broad east porch gable intersecting main roof, kept legible
    s.roof_gable(OU-6.5,OU+6.5,V1-4.5,V1+2.6,4.6,6.3,axis='v',over=0.45,gable='trim')  # low-pitch porch cross-gable
    s.win(((OU-6.5,V1+2.6),(OU+6.5,V1+2.6)),0.5,3.2,4.85,6.05,'arch')
    for du in (-5.4,-1.8,1.8,5.4):
        s.box(OU+du-0.45,OU+du+0.45,V1+1.9,V1+2.7,0,3.6,mat='wall')
    s.box(OU-6.5,OU+6.5,V1,V1+2.7,0,0.35,mat='trim')
    s.steps(((OU-6.5,V1+2.7),(OU+6.5,V1+2.7)),0.5,w=2.6,top=0.5,n=3)
    s.brackets(F,4.55,n=10)
    # half-timber gable ends (vertical beams on south/north gable walls)
    for du in (-3.5,0,3.5):
        s.box(OU+du-0.14,OU+du+0.14,V0-0.55,V0-0.35,4.6,5.9,mat='roof')  # dark half-timber beams on stucco
        s.box(OU+du-0.14,OU+du+0.14,V1+0.35,V1+0.55,4.6,5.9,mat='roof')
    # massive battered south chimney + rear dormer (documented)
    s.box(U1-1.1,U1+0.5,OV-1.0,OV+1.0,0,7.4,mat='wall')
    s.dormer(OU,V0+1.2,'S',4.85,w=3.2,h=1.5,depth=2.2)
    s.chimney(OU-2.2,V0+1.6,5.6,7.1,0.6)
    s.win(F,0.22,0.62,3.02,3.64,'disc')  # diamond-transom lights flanking entry
    s.win(F,0.78,0.62,3.02,3.64,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.9m (low-pitch Craftsman, stage-5 fix) from documented stories/form + photo proportion; Overture height 5.338498592376709 not used directly.",photo_credit="NRHP nomination/inventory evidence; see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
