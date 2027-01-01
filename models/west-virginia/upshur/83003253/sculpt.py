#!/usr/bin/env python3
"""Agnes Howard Hall (West Virginia Wesleyan College Campus, Buckhannon).
Evidence: 4-story red-brick women's residence hall 1895 + 1929 addition, sandstone trim/basement, Victorian eclectic/Italianate, 3 tower caps, multiple hip roofs, arcaded bays, blind arches top story, belt courses, expansive modillion eaves, concrete-brick roofed front porch, Meade St entrance. Photo: 4-story brick block, arched ground openings, tower bay left, regular sash grid.
MATCH: Name-sim 0.94 dist 6.4 m score 57.1, 822 m2 L footprint = original + addition merged (flagged); two wings modelled.
Frame u at 66 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83003253"; NAME='Agnes Howard Hall'; GERS="13347163-8024-4f46-8838-875405d461b0"
ANG=66; EAVE=13.5; TOTAL=17.5
WALL=[0.52, 0.27, 0.2, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-80.22007922499999, 38.98934648333333)
FOOTPRINTS=[
 {'gersId': '13347163-8024-4f46-8838-875405d461b0', 'version': 2, 'outline': [[-80.2201134, 38.9895122], [-80.2201319, 38.9894805], [-80.2201792, 38.9894971], [-80.2203084, 38.9892744], [-80.2203199, 38.9892546], [-80.2200328, 38.989154], [-80.2198733, 38.9890981], [-80.219813, 38.989202], [-80.220101, 38.9893029], [-80.2200173, 38.9894472], [-80.2200378, 38.9894544], [-80.2200227, 38.9894804], [-80.2201134, 38.9895122]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000549a8356160e54c01bfff455a87e43409bd31ba4160e54c0cec3094ca77e43409bd07f6a170e54c051fe49d7a77e43402e426788190e54c09062258ba07e43401d4aa3b8190e54c073350de59f7e434007037404150e54c0925a28999c7e4340df307667120e54c093043cc49a7e4340158f8b6a110e54c0a391cf2b9e7e434048348122160e54c042ab387aa17e4340780371c3140e54c0348fb234a67e434090b86c19150e54c010711871a67e43402b3817da140e54c03904334ba77e4340549a8356160e54c01bfff455a87e4340",-80.22007922499999,38.98934648333333)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-5 fix: no oversized ground slab (foundation walls only), defined
    # tower caps, separated hip roofs, readable porch/arched entrance,
    # arcaded ground bays, blind-arch top story, belt courses, modillions
    s.walls(-17.8,-5.2,-27.5,14.9,0,1.0,mat='trim')  # sandstone basement, long wing
    s.walls(-5.2,15.5,-0.4,14.9,0,1.0,mat='trim')  # sandstone basement, cross wing
    s.band(-17.8,-5.2,-27.5,14.9,0.95,1.25,mat='trim',off=0.09)  # watertable
    s.band(-5.2,15.5,-0.4,14.9,0.95,1.25,mat='trim',off=0.09)
    s.walls(-17.8,-5.2,-27.5,14.9,1.0,13.5)  # long wing
    s.roof_hip(-17.8,-5.2,-27.5,14.9,13.5,16.4,inset=4.6,over=0.4)
    s.walls(-5.2,15.5,-0.4,14.9,1.0,13.5)  # cross wing / 1929 addition
    s.roof_hip(-5.2,15.5,-0.4,14.9,13.5,15.6,inset=4.2,over=0.4)  # separate, lower hip
    for (cu,cv) in [(-16.2,13.2),(13.8,13.2),(-16.2,-25.8)]:  # three tower caps
        s.walls(cu-1.9,cu+1.9,cv-1.9,cv+1.9,1.0,15.6)
        s.band(cu-1.9,cu+1.9,cv-1.9,cv+1.9,15.15,15.6,mat='trim',off=0.1)
        s.pyramid(cu,cv,2.35,2.35,15.6,17.5)
    for seg in [((-18.1,11.3),(-18.1,15.1)),((-18.1,15.1),(-14.3,15.1)),
                ((15.7,11.3),(15.7,15.1)),((11.9,15.1),(15.7,15.1)),
                ((-18.1,-27.7),(-18.1,-23.9)),((-18.1,-27.7),(-14.3,-27.7))]:
        W(seg,[0.5],1.0,11.4,13.2,'arch'); W(seg,[0.5],1.0,1.7,4.1,'arch')
    s.prism([(1.2,-2.9),(9.8,-2.9),(9.8,-0.4),(1.2,-0.4)],1.0,1.55,mat='trim',cap='trim')  # porch deck
    s.band(1.2,9.8,-2.9,-0.4,4.3,4.65,mat='trim',off=0.08)  # porch entablature
    s.roof_hip(1.2,9.8,-2.9,-0.3,4.65,5.75,inset=1.4,over=0.18)  # roofed front porch
    for u in (1.7,4.2,6.8,9.3): s.column(u,-2.65,1.55,4.35,r=0.22)
    for h0,h1,k,w in [(1.6,4.1,'arch',1.25),(5.0,7.4,'rect',1.05),(8.2,10.6,'rect',1.05),(11.3,13.15,'arch',1.2)]:
        W(((-5.2,-0.4),(15.5,-0.4)),[0.1,0.24,0.38,0.62,0.76,0.9],w,h0,h1,k)
        W(((-17.8,-27.5),(-17.8,14.9)),[0.1,0.24,0.38,0.52,0.66,0.8,0.92],w,h0,h1,k)
        W(((-17.8,14.9),(15.5,14.9)),[0.1,0.22,0.34,0.5,0.66,0.8,0.92],w,h0,h1,k)
        W(((15.5,-0.4),(15.5,14.9)),[0.22,0.5,0.78],w,h0,h1,k)
        W(((-17.8,-27.5),(-5.2,-27.5)),[0.3,0.7],w,h0,h1,k)
        W(((-5.2,-27.5),(-5.2,-0.4)),[0.2,0.45,0.7,0.9],w,h0,h1,k)  # inner L elevation
    W(((-5.2,-0.4),(15.5,-0.4)),[0.5],2.0,1.55,4.3,'arch')  # arched main entrance
    W(((-5.2,-0.4),(15.5,-0.4)),[0.5],1.6,1.55,3.9,'door')
    W(((-5.2,-0.4),(15.5,-0.4)),[0.442,0.558],0.62,5.85,6.5,'disc')  # scroll panels over entrance
    for h in (4.55,7.8,11.0):  # sandstone belt courses, both wings
        s.band(-5.2,15.5,-0.4,14.9,h,h+0.32,mat='trim',off=0.08)
        s.band(-17.8,-5.2,-27.5,14.9,h,h+0.32,mat='trim',off=0.08)
    s.band(-17.8,-5.2,-27.5,14.9,13.1,13.5,mat='trim',off=0.1)
    s.band(-5.2,15.5,-0.4,14.9,13.1,13.5,mat='trim',off=0.1)
    s.brackets(((-5.2,-0.55),(15.5,-0.55)),13.1,n=16)  # modillion eaves
    s.brackets(((-17.95,-27.5),(-17.95,14.9)),13.1,n=20)
    s.brackets(((-17.8,15.05),(15.5,15.05)),13.1,n=20)
    s.steps(((1.2,-2.9),(9.8,-2.9)),0.5,w=3.2,top=1.55,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.5 m / total 17.5 m from nomination description + photo proportion; Overture height 8.839031219482422 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
