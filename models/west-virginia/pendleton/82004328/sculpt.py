#!/usr/bin/env python3
"""McCoy House (Main St., Franklin).
Evidence: Greek Revival brick house 1848, L-shaped, west facade two stories east three on slope, American-bond brick painted gray, sandstone ground level, off-centre gable perpendicular to west facade, standing-seam tin, dentils, one-bay portico with double Ionic columns, entablature, dentil band and balustrade, pilastered entrance with transom/sidelights, three-story NE porch, narrow 4/4 sash with green shutters, paired windows under architrave cornices, large centre second-floor window, inside end chimneys. Photos: gray brick 3-bay front, columned portico, low hip/gable roof, end chimneys.
MATCH: Name-sim 1.00 point-in-footprint score 115, 259.4 m2 L footprint; accepted. Servants quarters separate, not modelled.
Frame u at 166 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82004328"; NAME='McCoy House'; GERS="daa570b5-660d-4ce9-91d9-5bd97e11b384"
ANG=166; EAVE=7.6; TOTAL=9.6
WALL=[0.57, 0.58, 0.57, 1]; ROOF=[0.48, 0.5, 0.5, 1]; ACCENT=[0.18, 0.28, 0.22, 1]; TEXTURE="brick"  # painted-grey brick, green shutters (stage-5)
ANCHOR=(-79.33100746666666, 38.64157125)
FOOTPRINTS=[
 {'gersId': 'daa570b5-660d-4ce9-91d9-5bd97e11b384', 'version': 2, 'outline': [[-79.3310943, 38.6416639], [-79.3311414, 38.6415152], [-79.3309179, 38.641472], [-79.3308917, 38.6415549], [-79.3310102, 38.6415778], [-79.3309893, 38.6416437], [-79.3310943, 38.6416639]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000179925a630d553c00cc3ec0a2252434082d6b26b31d553c086f1892b1d5243404e8a45c22dd553c05da626c11b524340248161542dd553c0560b91781e5243401de967452fd553c0796baa381f524340dcb4beed2ed553c09c97796121524340179925a630d553c00cc3ec0a22524340",-79.33100746666666,38.64157125)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # Stage-5: painted-grey walls, sandstone ground level, paired narrow
    # sash with green shutters, dentils, pilastered entrance, and the
    # documented three-story NE porch stacked in the L notch.
    s.box(-10.2,9.8,-8.2,8.8,0,0.8,mat='trim')
    s.walls(0.4,9.8,-8.2,8.8,0.8,7.6)
    s.roof_hip(0.4,9.8,-8.2,8.8,7.6,9.6,inset=3.4,over=0.35)
    s.walls(-10.2,0.4,-0.6,8.8,0.8,7.6)
    s.roof_gable(-10.2,0.4,-0.6,8.8,7.6,9.4,axis='u',over=0.35)
    # sandstone ground level distinct from painted-grey upper walls
    s.band(0.4,9.8,-8.2,8.8,0.8,2.1,mat='trim',off=0.07)
    s.band(-10.2,0.4,-0.6,8.8,0.8,2.1,mat='trim',off=0.07)
    # slope: stepped sandstone terraces falling to the low (v-) side
    s.box(0.4,9.8,-9.6,-8.2,-0.0,0.45,mat='trim'); s.box(0.4,9.8,-10.6,-9.6,0,0.22,mat='trim')
    s.box(9.8,11.2,-1.8,1.8,0.8,1.25,mat='trim')
    for v in (-1.5,-0.9,0.9,1.5): s.column(10.95,v,1.25,4.6,r=0.14)
    s.box(9.7,11.35,-2.0,2.0,4.6,5.0,mat='trim')
    # three-story NE porch in L notch against main-block side wall
    for lvl,deck in enumerate((0.8,3.35,5.9)):
        s.box(-2.3,0.4,-7.6,-1.4,deck,deck+0.22,mat='trim')
        for v in (-7.3,-4.5,-1.7): s.column(-2.05,v,deck+0.22,deck+2.35,r=0.11)
        s.rail(((-2.2,-7.5),(-2.2,-1.5)),deck+0.22,deck+1.05,n=12)
        s.rail(((-2.2,-7.5),(0.3,-7.5)),deck+0.22,deck+1.05,n=5)
    s.box(-2.5,0.5,-7.8,-1.2,8.15,8.4,mat='roof')
    W(((0.4,-7.6),(0.4,-1.4)),[0.3,0.7],0.85,1.2,3.1); W(((0.4,-7.6),(0.4,-1.4)),[0.5],0.95,0.8,3.2,'door')
    # paired narrow sash (two 0.62 m lights) + green shutters, front
    for vc in (-5.44,5.44):
        for h0,h1 in ((1.5,4.2),(5.0,7.2)):
            for dv in (-0.42,0.42): W(((9.8,-8.2),(9.8,8.8)),[(vc+dv+8.2)/17.0],0.62,h0,h1)
            for dv in (-1.05,1.05): s.box(9.8,9.9,vc+dv-0.2,vc+dv+0.2,h0,h1,mat='accent')
    W(((9.8,-8.2),(9.8,8.8)),[0.5],1.4,0.8,3.9,'door'); W(((9.8,-8.2),(9.8,8.8)),[0.5],1.3,3.95,4.35)
    W(((9.8,-8.2),(9.8,8.8)),[0.5],1.35,5.0,7.3)
    for dv in (-0.95,0.95): s.box(9.8,9.92,dv-0.14,dv+0.14,0.8,4.4,mat='trim')  # entrance pilasters
    s.box(9.8,9.95,-1.15,1.15,4.35,4.6,mat='trim')
    for seg in [((0.4,8.8),(9.8,8.8)),((-10.2,8.8),(0.4,8.8)),((9.8,-8.2),(0.4,-8.2))]:
        W(seg,[0.3,0.7],0.78,1.5,4.2); W(seg,[0.3,0.7],0.75,5.0,7.2)
    W(((-10.2,-0.6),(-10.2,8.8)),[0.35,0.7],0.78,1.5,4.2); W(((-10.2,-0.6),(-10.2,8.8)),[0.35,0.7],0.75,5.0,7.2)
    # green shutters on side elevations too
    for u in (3.22,6.98):
        for h0,h1 in ((1.5,4.2),(5.0,7.2)):
            for du in (-0.68,0.68):
                s.box(u+du-0.18,u+du+0.18,8.8,8.9,h0,h1,mat='accent')
                s.box(u+du-0.18,u+du+0.18,-8.3,-8.2,h0,h1,mat='accent')
    s.band(0.4,9.8,-8.2,8.8,7.3,7.6,mat='trim',off=0.08); s.band(-10.2,0.4,-0.6,8.8,7.3,7.6,mat='trim',off=0.08)
    # dentil banding under cornice and portico entablature
    s.brackets(((9.85,-8.2),(9.85,8.8)),7.3,n=34)
    s.brackets(((0.4,8.85),(9.8,8.85)),7.3,n=20); s.brackets(((9.8,-8.25),(0.4,-8.25)),7.3,n=20)
    s.brackets(((11.3,-2.0),(11.3,2.0)),4.6,n=10)
    s.rail(((11.25,-1.9),(11.25,1.9)),5.0,5.85,n=10)
    s.chimney(5.1,-7.8,7.8,10.2,w=0.95); s.chimney(5.1,8.4,7.8,10.2,w=0.95); s.chimney(-9.8,4.1,7.8,10.0,w=0.9)
    s.steps(((11.2,-1.8),(11.2,1.8)),0.5,w=2.2,top=1.25,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6 m / total 9.6 m from nomination description + photo proportion; Overture height 6.012836933135986 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
