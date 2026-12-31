#!/usr/bin/env python3
"""River Heights Sinclair Station (594 South 400 East, River Heights).
Evidence: 1950 one-story service-bay station footprint approx 32.5x25.5 ft angled cut 17.5 ft at southwest corner, concrete block walls brick facing south/southwest facade painted white Modern, parapet three elevations flat built-up roof slopes north, walls over 16 ft seamed metal coping, two service bays west garage doors glass/wood panels, plate-glass windows south + angled facade green trim, front door centre angled section, Sinclair signage restored (lettering not modelled). Photos PDF undigitized; text only. Trace longer N-S; building modelled in north portion.
MATCH: Score 39.3, dist 0.7 m, margin 15.9; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="100001077"; NAME='River Heights Sinclair Station'; GERS="3c31cce3-a901-4ea8-97b1-1d72c9822b01"
ANG=0; EAVE=5.0; TOTAL=5.5
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.16, 0.3, 0.24, 1]; TEXTURE='ashlar'
ANCHOR=(-111.82557344, 41.7216267)
FOOTPRINTS=[
 {'gersId': '3c31cce3-a901-4ea8-97b1-1d72c9822b01', 'version': 1, 'outline': [[-111.8255194, 41.7215614], [-111.8255096, 41.7216965], [-111.8256275, 41.7217012], [-111.825634, 41.7216107], [-111.8255767, 41.7215637], [-111.8255194, 41.7215614]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000ab4d524fd5f45bc02a87bb1f5cdc44402ea23726d5f45bc09f91088d60dc444068cbb914d7f45bc0f2bd75b460dc4440cd1dfd2fd7f45bc0ca784abd5ddc4440bcb5a73fd6f45bc089bd06335cdc4440ab4d524fd5f45bc02a87bb1f5cdc4440',-111.82557344,41.7216267)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    # stage5: documented 25.5ft (U) x 32.5ft (V) in north trace, 17.5ft angled SW cut
    _pts=[(U0+0.491*Wd,V0+0.321*Dp),(U0+0.878*Wd,V0+0.321*Dp),(U0+0.878*Wd,V0+0.960*Dp),
          (U0+0.122*Wd,V0+0.960*Dp),(U0+0.122*Wd,V0+0.566*Dp)]
    s.prism(_pts,0.0,5.0,mat='wall',cap='roof')
    for _i in range(len(_pts)):
        s.seg(_pts[_i],_pts[(_i+1)%len(_pts)],5.0,5.5,mat='wall',off=0.04)
        s.seg(_pts[_i],_pts[(_i+1)%len(_pts)],4.7,5.05,mat='accent',off=0.1)
    # south plate glass, angled plate glass + centre door, west service bays
    s.win(((U0+0.491*Wd,V0+0.321*Dp),(U0+0.878*Wd,V0+0.321*Dp)),0.5,2.6,1.0,3.8,'rect')
    s.win(((U0+0.122*Wd,V0+0.566*Dp),(U0+0.491*Wd,V0+0.321*Dp)),0.28,2.2,1.0,3.8,'rect')
    s.win(((U0+0.122*Wd,V0+0.566*Dp),(U0+0.491*Wd,V0+0.321*Dp)),0.72,1.25,0.2,3.4,'door')
    s.win(((U0+0.122*Wd,V0+0.566*Dp),(U0+0.491*Wd,V0+0.321*Dp)),0.5,3.4,4.05,4.6,'rect',mat='trim')
    for _t in (0.3,0.72):
        s.win(((U0+0.122*Wd,V0+0.566*Dp),(U0+0.122*Wd,V0+0.960*Dp)),_t,2.8,0.2,3.9,'door')
    for _t in (0.35,0.7):
        s.win(((U0+0.878*Wd,V0+0.321*Dp),(U0+0.878*Wd,V0+0.960*Dp)),_t,1.35,1.5,3.8,'rect')
        s.win(((U0+0.122*Wd,V0+0.960*Dp),(U0+0.878*Wd,V0+0.960*Dp)),_t,1.35,1.7,3.8,'rect')
    s.steps(((U0+0.122*Wd,V0+0.566*Dp),(U0+0.491*Wd,V0+0.321*Dp)),0.72,w=1.9,top=0.25,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Walls over 16 ft; parapet 5.5 from text; no Overture height. Photos undigitized.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
