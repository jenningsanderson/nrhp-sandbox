#!/usr/bin/env python3
"""US Post Office--Buffalo Main, 193 S Main St, Buffalo (87000785).
Evidence: nomination Section 7 + Photos 1,3,5 viewed. 1928 two-story buff
brick on raised basement, Indiana limestone detail, granite entry stairs;
five-bay symmetrical front (west/SW), slightly projecting central 3 bays,
three semicircular-arched bays (centered pedimented limestone entry flanked
by Palladian windows with sunburst/scalloped fan panels), small paired
flat-arched second-floor windows over central bays, flat-arched end-wing
windows both floors, plain frieze/dentils/molded cornice, alternating solid
and balustraded parapet, flat tar roof, 1967 rear addition. Match: top
candidate 84e0789b point-in-footprint, Overture name 'Buffalo Main Post
Office', 559.6 m2 -- accepted. Local u NE (depth, front at u=-17.6), v NW
along 23.2 m front; main block u[-17.6,2.9] v[-11.7,11.5], rear addition
u[1.8,12.9] v[-4.3,4.5]. Origin = footprint vertex-mean. No arguments;
writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '84e0789b-d734-439b-9604-577f58e96b7f', 'version': 2, 'outline': [[-106.6975814, 44.3450473], [-106.697823, 44.3449815], [-106.6977186, 44.3447853], [-106.6974912, 44.3448471], [-106.6975245, 44.3449098], [-106.6973938, 44.3449454], [-106.6974333, 44.3450197], [-106.6975498, 44.344988], [-106.6975814, 44.3450473]]},
]
import math, sys
from pathlib import Path
REF="87000785"; NAME='US Post Office--Buffalo Main'
GERS="84e0789b-d734-439b-9604-577f58e96b7f"
ANG=20.7; EAVE=9.3; TOTAL=10.05
WALL=[0.81, 0.73, 0.59, 1]; ROOF=[0.35, 0.33, 0.3, 1]  # paler buff brick (stage 5)
ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-106.69756445, 44.3449405125)
WKB="0103000000010000000900000011d3742ca5ac5ac05b898a822a2c464062d9cc21a9ac5ac0ce1c925a282c4640e633ea6ba7ac5ac01ed2b9ec212c4640dc4f21b2a3ac5ac06b4f24f3232c464029eacc3da4ac5ac0f3881b01262c4640b9db9a19a2ac5ac0ecf3bd2b272c46400ca947bfa2ac5ac0e5fc039b292c46403595eaa7a4ac5ac098c11891282c464011d3742ca5ac5ac05b898a822a2c4640"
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
    # Stage 5 (judge fixes, regression-checked vs stage 3): full-height
    # brick/limestone raised basement (was thin dark plinth) lifting both
    # storeys +0.7 m; two-flight granite stair (5 + landing + 3) flanked by
    # limestone buttresses with lamp standards; solid brick parapet with
    # recessed limestone balustrade panels aligned to bays over a stronger
    # frieze/cornice (was crenellation); rear 1967 addition raised to the
    # second-storey sill line with loading platform/door. Window rhythm
    # kept regular and unchanged in count on front/sides.
    s.walls(-17.6,2.9,-11.7,11.5,0,1.9)                   # raised basement, brick-faced
    s.walls(-17.95,-17.6,-7.0,7.0,0,1.9)                  # basement, projecting centre
    s.walls(-17.6,2.9,-11.7,11.5,1.9,9.3)                 # main block
    s.walls(-17.95,-17.6,-7.0,7.0,1.9,9.3)                # projecting central bays
    s.prism([(-17.6,-11.7),(2.9,-11.7),(2.9,11.5),(-17.6,11.5)],9.3,9.42,mat="roof",cap="roof")
    s.walls(1.8,12.9,-4.3,4.5,0,6.0)                      # rear addition to 2nd-storey sill (6.3)
    s.prism([(1.8,-4.3),(12.9,-4.3),(12.9,4.5),(1.8,4.5)],6.0,6.18,mat="roof",cap="roof")
    s.box(12.9,14.7,-2.1,2.1,0,1.15,"wall")               # rear loading platform
    # openings: 5-bay front, Palladian arches, entry, side bays (regular)
    front=((-17.95,-7.0),(-17.95,7.0)); fend_s=((-17.6,-11.7),(-17.6,-7.0)); fend_n=((-17.6,7.0),(-17.6,11.5))
    s.win(front,0.5,1.9,2.05,5.0,"arch")                  # arched entry bay
    s.win(front,0.5,1.5,2.05,4.3,"door")
    for t in (0.18,0.82):
        s.win(front,t,2.5,2.2,5.3,"arch")                 # Palladian windows
        s.win(front,t,1.15,4.7,5.0,"disc",mat="trim")    # sunburst fan panel
    for v in (-5.35,-3.95,-0.7,0.7,3.95,5.35): s.win(front,(v+7)/14,0.95,6.3,8.2)  # paired upper over 3 arched bays
    for seg in (fend_s,fend_n):
        s.win(seg,0.5,1.25,2.4,4.9); s.win(seg,0.5,1.25,6.3,8.2)
    for seg in (((-17.6,11.5),(2.9,11.5)),((2.9,-11.7),(-17.6,-11.7))):
        for t in (0.22,0.5,0.78):                         # 3 equally spaced side bays
            s.win(seg,t,1.2,2.5,4.9); s.win(seg,t,1.2,6.3,8.2)
            s.win(seg,t,0.9,0.65,1.45)                    # basement windows
    # rear addition fenestration per Section 7: south bays, single north
    # bay toward rear, paired rear windows flanking overhead loading door
    for t in (0.25,0.5,0.75): s.win(((12.9,-4.3),(1.8,-4.3)),t,1.15,2.5,5.2)
    s.win(((1.8,4.5),(12.9,4.5)),0.78,1.15,2.5,5.2)
    rear=((12.9,-4.3),(12.9,4.5))
    for t in (0.16,0.84): s.win(rear,t,1.15,2.6,5.2)
    s.win(((14.7,-2.1),(14.7,2.1)),0.5,2.4,1.15,3.9,"door")  # overhead loading door
    for t in (0.14,0.86): s.win(((-17.6,-11.7),(-17.6,11.5)),t,0.9,0.65,1.45)
    # limestone trim: water table, frieze, dentils, moulded cornice
    s.band(-17.6,2.9,-11.7,11.5,1.78,2.02,mat="trim",off=0.14)   # water table
    s.band(-17.95,-17.6,-7.0,7.0,1.78,2.02,mat="trim",off=0.1)
    s.band(-17.6,2.9,-11.7,11.5,8.5,8.92,mat="trim",off=0.09)    # plain frieze
    s.band(-17.6,2.9,-11.7,11.5,8.92,9.3,mat="trim",off=0.22)    # moulded cornice
    s.brackets(((-17.6,-11.7),(-17.6,11.5)),8.9,n=26)            # dentils, front
    # parapet: continuous solid brick + limestone coping, with recessed
    # balustrade panels (dark reveal + limestone balusters) at bay centres
    s.band(-17.6,2.9,-11.7,11.5,9.3,9.95,mat="wall",off=0.04)    # solid parapet
    s.band(-17.6,2.9,-11.7,11.5,9.95,10.05,mat="trim",off=0.1)   # coping
    for v in (-9.35,-4.65,0.0,4.65,9.35):                        # front panels = 5 bays
        s.box(-17.72,-17.6,v-1.05,v+1.05,9.42,9.88,"accent")
        for k in range(7): s.column(-17.68,v-0.84+k*0.28,9.44,9.86,r=0.055)
    for u in (-14.2,-7.35,-0.5):                                 # side panels = 3 bays
        for vv in (-11.82,11.62):
            s.box(u-1.05,u+1.05,vv-0.06,vv+0.06,9.42,9.88,"accent")
            for k in range(7): s.column(u-0.84+k*0.28,vv,9.44,9.86,r=0.055)
    for v in (-2.32,2.32):                                       # roundels between paired groups
        s.win(front,(v+7)/14,0.85,6.85,7.7,"disc",mat="trim")
    for v in (-6.55,6.55):                                      # roundels flanking central bays
        s.win(front,(v+7)/14,0.85,6.85,7.7,"disc",mat="trim")
    s.box(-18.25,-17.9,-1.5,1.5,5.05,5.32,"trim")                # pedimented frontispiece
    s.pyramid(-18.05,0,0.35,1.5,5.32,5.85,mat="trim")
    for i in range(17):                                          # UNITED STATES POST OFFICE ticks
        v=-5.6+i*0.7; s.box(-18.02,-17.94,v-0.14,v+0.14,5.65,6.0,"accent")
    # monumental approach: 5 granite steps, broad landing, 3 steps up,
    # square limestone buttresses with cast-iron lamp standards flanking
    for i in range(5):
        s.box(-22.3+i*0.4,-21.9+i*0.4,-5.2,5.2,0,0.24*(i+1),"trim")
    s.box(-20.3,-18.55,-5.2,5.2,0,1.2,"trim")                    # broad landing
    for i in range(3):
        s.box(-18.55+i*0.22,-18.33+i*0.22,-2.3,2.3,0,1.43+0.23*i,"trim")
    for vv in (-5.95,5.15):
        s.box(-20.7,-19.3,vv,vv+0.8,0,1.6,"trim")                # buttress
        s.box(-20.8,-19.2,vv-0.08,vv+0.88,1.6,1.74,"trim")       # buttress cap
        s.column(-20.0,vv+0.4,1.74,3.35,r=0.09,mat="accent")                  # lamp standard
        s.box(-20.22,-19.78,vv+0.18,vv+0.62,3.35,3.72,"accent")  # lamp head
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights from nomination proportions/photos and Overture height where present; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"pending-rejudge","heldReason":'stage-5 fix pending rejudge; point-in name-matched footprint accepted, anchor unverified'}))
