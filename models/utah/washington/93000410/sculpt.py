#!/usr/bin/env python3
"""Enterprise Meetinghouse (Approximately 24 S. Center St., Enterprise).
Evidence: 1899 meetinghouse 24x38 ft narrow entry/gable east to Center St, stone rubble foundation, reddish-brown brick, east single panel door segmental arch dog-tooth + diamond brick blocks, large horizontal diamond above entry, N/S three evenly spaced windows segmental arches, west door far north, moderately pitched clipped gable asphalt roof shallow eaves frieze. Photo p.1 viewed (east gable, diamond).
MATCH: Point-in-footprint score 90, 63 m2; documented 24x38 ft (85 m2) - trace undersize, modelled to footprint. North of later meetinghouses. Accepted.
Frame u at ANG from east; anchor = footprint ring vertex-mean, never NRHP
point [-113.72187111099998, 37.57318604300008]. No procedural generator; explicit dimensions above.
Unseen elevations follow documented bay rhythm. Photos p.1 viewed."""
import math, sys
from pathlib import Path
REF="93000410"; NAME='Enterprise Meetinghouse'; GERS="ac003e4e-7b75-4396-a415-f800c6a6700a"
ANG=91.65; EAVE=3.6; TOTAL=6.6
WALL=[0.56, 0.32, 0.24, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.08,0.12,0.16,1]; TEXTURE="brick"
ANCHOR=(-113.72185762, 37.57316613)
FOOTPRINTS=[
 {'gersId': 'ac003e4e-7b75-4396-a415-f800c6a6700a', 'version': 2, 'outline': [[-113.7219024, 37.5732023], [-113.7218998, 37.573128], [-113.7218128, 37.5731299], [-113.7218155, 37.5732043], [-113.7219024, 37.5732023]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000dab91fa6336e5cc0f93e66b15ec942404bff379b336e5cc0003620425cc942406375502e326e5cc00c6e10525cc94240bd8fa339326e5cc09a362dc25ec94240dab91fa6336e5cc0f93e66b15ec94240",-113.72185762,37.57316613)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
# documented building within trace (shrink fractions 0.97,0.97)
A0=CU-Wd*0.97/2; A1=CU+Wd*0.97/2; B0=CV-Dp*0.97/2; B1=CV+Dp*0.97/2
def build():
    # Stage 5 fix round (judge largest discrepancy addressed; identity-held stays identity-held).
    if not getattr(Builder,'_wa2_panelized',False):
        install_panelization(Builder,[True,0.9]); Builder._wa2_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # Undersize trace kept; clipped gable + diamond at full scale, chimney to scale.
    s.box(A0-0.15,A1+0.15,B0-0.15,B1+0.15,0,0.45,mat='trim')   # stone rubble foundation
    s.walls(A0,A1,B0,B1,0.45,3.6)
    s.roof_hip(A0,A1,B0,B1,3.6,5.9,inset=1.25,over=0.35)       # clipped-gable silhouette
    # Three evenly spaced segmental-arch windows N and S.
    W(((A1,B0),(A1,B1)),[0.18,0.5,0.82],0.95,1.1,2.9,'arch')
    W(((A0,B1),(A0,B0)),[0.18,0.5,0.82],0.95,1.1,2.9,'arch')
    # East entry gable: panel door, west door far north + window.
    W(((A0,B0),(A1,B0)),[0.5],1.05,0.45,2.5,'door')
    W(((A1,B1),(A0,B1)),[0.8],0.95,0.45,2.4,'door')
    W(((A1,B1),(A0,B1)),[0.3],0.9,1.1,2.9,'arch')
    s.box(CU-0.85,CU+0.85,B0-0.02,B0+0.4,3.55,5.05,mat='wall')  # entry gablet carrying diamond
    # Large horizontal diamond brick element above entry, smooth stepped profile.
    for _i,_hw in enumerate([0.18,0.42,0.66,0.88,0.66,0.42,0.18]):
        _h=3.75+_i*0.17
        s.box(CU-_hw,CU+_hw,B0-0.16,B0-0.02,_h,_h+0.2,mat='trim')
    s.chimney(U0+Wd*0.22,CV,3.9,6.35,w=0.45)                   # seated, to scale
    s.band(A0,A1,B0,B1,3.3,3.6,mat='trim',off=0.09)            # frieze
    s.band(A0,A1,B0,B1,0.45,0.72,mat='trim',off=0.07)
    s.steps(((A0,B0),(A1,B0)),0.5,w=1.8,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6 m ridge 6.0 m from documented stories/photo proportions; Overture height 3.2231040000915527.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
