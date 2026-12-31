#!/usr/bin/env python3
"""Whitney, James F. & Mary Jane, House (195 W. 100 North, Mendon).
Evidence: 1891-98 1.5-story Victorian Eclectic red-brick central-block-with-projecting-bays cottage stone foundation, multiple-gable asphalt roof, asymmetrical recessed side entrance, two octagonal bays south+east one square bay west, yellow brick water table, segmental-arched hoods, porches heavy lathe-turned posts elaborate scroll/spindle/sunburst frieze, gable walls fish-scale shingles green, one corbelled chimney, 1,388 sq ft main floor. Photos PDF undigitized; text only.
MATCH: Nearest candidate 8.8 m, score 31.2 (<34), margin 27.4; <=25 m rule, address geocode at footprint centre + size convergence; identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="08000061"; NAME='Whitney, James F. & Mary Jane, House'; GERS="7f75bf1f-c246-4ee3-b8fc-14e00c5bd84b"
ANG=0; EAVE=4.8; TOTAL=8.6
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.22, 0.4, 0.3, 1]; TEXTURE='brick'
ANCHOR=(-111.9814674, 41.71038725)
FOOTPRINTS=[
 {'gersId': '7f75bf1f-c246-4ee3-b8fc-14e00c5bd84b', 'version': 2, 'outline': [[-111.9813964, 41.7104597], [-111.981522, 41.7104672], [-111.9815384, 41.7103148], [-111.9814128, 41.7103073], [-111.9813964, 41.7104597]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000609ad832cffe5bc02050ec57f0da44407d93a641d1fe5bc0ba70d696f0da44402af16f86d1fe5bc0b1ee6998ebda44400df8a177cffe5bc016ce7f59ebda4440609ad832cffe5bc02050ec57f0da4440',-111.9814674,41.71038725)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut13_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut13_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    s.walls(U0+0.100*Wd,U0+0.900*Wd,V0+0.080*Dp,V0+0.920*Dp,0.0,4.8,mat='wall')
    s.roof_gable(U0+0.100*Wd,U0+0.900*Wd,V0+0.080*Dp,V0+0.920*Dp,4.8,8.6,axis='v',over=0.35)
    s.walls(U0+0.100*Wd,U0+0.900*Wd,V0+0.350*Dp,V0+0.720*Dp,0.0,4.8,mat='wall')
    s.roof_gable(U0+0.100*Wd,U0+0.900*Wd,V0+0.350*Dp,V0+0.720*Dp,4.8,8.2,axis='u',over=0.35)
    s.cyl(U0+0.500*Wd,V0+0.060*Dp,2.2,0.55,4.5,mat='wall',seg=8)
    s.cyl(U0+0.930*Wd,V0+0.530*Dp,2.2,0.55,4.5,mat='wall',seg=8)
    s.box(U0+0.000*Wd,U0+0.110*Wd,V0+0.380*Dp,V0+0.680*Dp,0.55,4.5,mat='wall')
    s.box(U0+0.100*Wd,U0+0.420*Wd,V0+0.860*Dp,V0+0.990*Dp,0.0,0.65,mat='trim')
    s.column(U0+0.153*Wd,V0+0.978*Dp,0.65,3.6,r=0.13)
    s.column(U0+0.260*Wd,V0+0.978*Dp,0.65,3.6,r=0.13)
    s.column(U0+0.367*Wd,V0+0.978*Dp,0.65,3.6,r=0.13)
    s.roof_hip(U0+0.100*Wd,U0+0.420*Wd,V0+0.860*Dp,V0+0.990*Dp,3.6,4.5,inset=1.4,over=0.3)
    s.win(((U0+0.100*Wd,V0+0.920*Dp),(U0+0.900*Wd,V0+0.920*Dp)),0.26,1.15,0.65,3.1,'door')
    s.win(((U0+0.100*Wd,V0+0.920*Dp),(U0+0.900*Wd,V0+0.920*Dp)),0.62,1.1,1.4,3.8,'rect')
    s.win(((U0+0.100*Wd,V0+0.920*Dp),(U0+0.900*Wd,V0+0.920*Dp)),0.86,1.1,1.4,3.8,'rect')
    s.win(((U0+0.100*Wd,V0+0.080*Dp),(U0+0.900*Wd,V0+0.080*Dp)),0.18,1.1,1.4,3.8,'rect')
    s.win(((U0+0.100*Wd,V0+0.080*Dp),(U0+0.900*Wd,V0+0.080*Dp)),0.82,1.1,1.4,3.8,'rect')
    s.win(((U0+0.100*Wd,V0+0.080*Dp),(U0+0.900*Wd,V0+0.080*Dp)),0.5,0.85,5.4,7.2,'rect')
    s.win(((U0+0.900*Wd,V0+0.080*Dp),(U0+0.900*Wd,V0+0.920*Dp)),0.18,1.1,1.4,3.8,'rect')
    s.win(((U0+0.900*Wd,V0+0.080*Dp),(U0+0.900*Wd,V0+0.920*Dp)),0.85,1.1,1.4,3.8,'rect')
    s.win(((U0+0.100*Wd,V0+0.080*Dp),(U0+0.100*Wd,V0+0.920*Dp)),0.18,1.1,1.4,3.8,'rect')
    s.win(((U0+0.100*Wd,V0+0.080*Dp),(U0+0.100*Wd,V0+0.920*Dp)),0.85,1.1,1.4,3.8,'rect')
    s.band(U0+0.100*Wd,U0+0.900*Wd,V0+0.080*Dp,V0+0.920*Dp,0.65,1.05,mat='trim',off=0.12)  # stage5 yellow water table
    s.band(U0+0.100*Wd,U0+0.900*Wd,V0+0.080*Dp,V0+0.920*Dp,4.45,4.8,mat='trim',off=0.08)
    s.brackets(((U0+0.100*Wd,V0+0.990*Dp),(U0+0.420*Wd,V0+0.990*Dp)),3.55,n=7)
    s.steps(((U0+0.100*Wd,V0+0.990*Dp),(U0+0.420*Wd,V0+0.990*Dp)),0.4,w=2.0,top=0.65,n=4)
    s.chimney(U0+0.620*Wd,V0+0.550*Dp,7.6,9.1,w=0.65)
    # stage5: heavy turned porch posts, sunburst frieze, segmental hoods, bay caps
    for _u in (0.153,0.260,0.367):
        s.column(U0+_u*Wd,V0+0.978*Dp,0.65,3.6,r=0.21)
        s.box(U0+_u*Wd-0.25,U0+_u*Wd+0.25,V0+0.978*Dp-0.25,V0+0.978*Dp+0.25,3.28,3.6,mat='trim')
    s.box(U0+0.100*Wd,U0+0.420*Wd,V0+0.965*Dp,V0+0.995*Dp,3.05,3.6,mat='trim')
    s.win(((U0+0.100*Wd,V0+0.998*Dp),(U0+0.420*Wd,V0+0.998*Dp)),0.5,0.95,3.08,3.58,'disc',mat='accent')
    s.rail(((U0+0.100*Wd,V0+0.990*Dp),(U0+0.420*Wd,V0+0.990*Dp)),0.65,1.55,n=13)
    for _t in (0.62,0.86):
        s.win(((U0+0.100*Wd,V0+0.920*Dp),(U0+0.900*Wd,V0+0.920*Dp)),_t,1.45,3.55,4.05,'arch',mat='trim')
    s.cone(U0+0.500*Wd,V0+0.060*Dp,2.55,4.5,5.9,seg=8)
    s.cone(U0+0.930*Wd,V0+0.530*Dp,2.55,4.5,5.9,seg=8)
    s.win(((U0+0.100*Wd,V0+0.920*Dp),(U0+0.900*Wd,V0+0.920*Dp)),0.5,1.0,5.3,7.3,'disc',mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story; eave 4.8/ridge 8.6 inferred; Overture h 3.20 ML low. Photos undigitized.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=1))
if __name__=="__main__":
    main()
