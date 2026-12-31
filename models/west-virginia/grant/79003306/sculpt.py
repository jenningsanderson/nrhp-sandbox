#!/usr/bin/env python3
"""Grant County Courthouse (Virginia Ave., Petersburg).
Evidence: Neo-Classical brick courthouse: 3 rectangles, taller 3-bay centre, lower single-bay wings projecting forward, 2-story pedimented front portico with 4 Corinthian fluted columns, hip roofs elsewhere, double windows in 1909 wings, brick quoins, jackarches/keystones, centre double-door, 2nd-floor doors + balcony across front, corbel-capped chimneys, central lowered cupola. Photo rear: brick 2-story centre + lower wing, tall sash.
MATCH: Point-in-footprint score 90, 412 m2; identical NRHP point also claimed by Hermitage Motor Inn 86000776 - footprint form (centre+wings+portico) is the courthouse, Hermitage flagged wrong. 1960s SW cinder addition included in trace, modelled low.
Frame u at 96 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003306"; NAME='Grant County Courthouse'; GERS="7e28c595-c726-4e6b-804a-32083911763d"
ANG=96; EAVE=7.4; TOTAL=11.0
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-79.12084389166667, 38.99287591666667)
FOOTPRINTS=[
 {'gersId': '7e28c595-c726-4e6b-804a-32083911763d', 'version': 3, 'outline': [[-79.1207634, 38.9928065], [-79.1207166, 38.9928104], [-79.1207388, 38.9929712], [-79.1207961, 38.9929664], [-79.1207984, 38.9929829], [-79.1209336, 38.9929716], [-79.12093, 38.9929448], [-79.1209644, 38.992942], [-79.1209425, 38.9927833], [-79.1208932, 38.9927874], [-79.1208903, 38.9927668], [-79.1207594, 38.9927777], [-79.1207634, 38.9928065]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, P, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000071636996bac753c0cc608c48147f434065451ed2b9c753c079904369147f4340ee563b2fbac753c058ef26ae197f434000bf901fbbc753c07003e385197f43402f5a3629bbc753c05e7e4c101a7f4340343f4860bdc753c0abed81b1197f4340bdc62e51bdc753c0db5db1d0187f4340bd7e77e1bdc753c0946934b9187f4340938c9c85bdc753c0eac1ee85137f4340c313d5b6bcc753c0c07053a8137f4340d539abaabcc753c0fc4685fb127f4340d06ba285bac753c05bd9f456137f434071636996bac753c0cc608c48147f4340",-79.12084389166667,38.99287591666667)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def TRI(p,q,r,mat='trim'):
        s.B.g.triangle(mat,P(s.T(p[0],p[1]),p[2]),P(s.T(q[0],q[1]),q[2]),P(s.T(r[0],r[1]),r[2]))
    # stage-5 fix: true triangular pediment over 4 columns, centre taller
    # than wings, front balcony + 2nd-floor doors, small lowered cupola
    # (rooftop maze removed), quoins, jackarch/keystone trim
    s.walls(-5.5,5.5,-5.2,9.6,0,0.6,mat='trim'); s.walls(-11.6,-5.5,-6.1,5.3,0,0.6,mat='trim')
    s.walls(5.5,11.3,-6.1,6.6,0,0.6,mat='trim')
    s.walls(-5.5,5.5,-5.2,9.6,0.6,7.9)  # centre block, taller
    s.roof_hip(-5.5,5.5,-5.2,9.6,7.9,10.0,inset=3.4,over=0.3)
    s.walls(-11.6,-5.5,-6.1,5.3,0.6,6.4); s.roof_hip(-11.6,-5.5,-6.1,5.3,6.4,8.0,inset=2.4,over=0.28)  # wing, lower
    s.walls(5.5,11.3,-6.1,6.6,0.6,6.4); s.roof_hip(5.5,11.3,-6.1,6.6,6.4,8.0,inset=2.4,over=0.28)  # wing, lower
    s.prism([(-4.2,-10.2),(4.2,-10.2),(4.2,-5.2),(-4.2,-5.2)],0.6,1.0,mat='trim',cap='trim')  # portico floor
    for u in (-3.6,-1.2,1.2,3.6):
        s.column(u,-9.7,1.0,7.4,r=0.25)  # four Corinthian columns
        s.box(u-0.34,u+0.34,-10.04,-9.36,7.05,7.4,mat='trim')  # capitals
    s.roof_gable(-4.6,4.6,-10.2,-5.0,7.85,9.35,axis='v',over=0.15)  # portico roof behind pediment
    s.seg((-4.75,-10.28),(4.75,-10.28),7.4,7.9,mat='trim',off=0.04)  # entablature
    TRI((-4.75,-10.3,7.9),(4.75,-10.3,7.9),(0,-10.3,9.65),'trim')  # true pediment triangle
    TRI((-4.05,-10.38,8.02),(4.05,-10.38,8.02),(0,-10.38,9.38),'wall')  # recessed tympanum
    s.walls(-1.2,1.2,1.0,3.4,9.3,10.35)  # small central lowered cupola
    s.band(-1.2,1.2,1.0,3.4,10.12,10.38,mat='trim',off=0.09)
    s.pyramid(0,2.2,1.45,1.45,10.38,11.0)
    for seg in [((-1.2,1.0),(1.2,1.0)),((-1.2,3.4),(1.2,3.4)),((-1.2,1.0),(-1.2,3.4)),((1.2,1.0),(1.2,3.4))]:
        W(seg,[0.5],0.85,9.55,10.15,'arch')
    s.walls(-11.6,-8.4,5.3,9.6,0.6,3.4); s.box(-11.7,-8.3,5.2,9.7,3.4,3.65,mat='roof')  # 1960s SW addition
    s.prism([(-5.5,-6.45),(5.5,-6.45),(5.5,-5.2),(-5.5,-5.2)],3.85,4.05,mat='trim',cap='trim')  # front balcony
    s.rail(((-5.45,-6.4),(5.45,-6.4)),4.05,4.95,n=22)
    s.rail(((-5.45,-6.4),(-5.45,-5.25)),4.05,4.95,n=3); s.rail(((5.45,-6.4),(5.45,-5.25)),4.05,4.95,n=3)
    W(((-5.5,-5.2),(5.5,-5.2)),[0.22,0.78],1.15,1.2,3.6); W(((-5.5,-5.2),(5.5,-5.2)),[0.22,0.78],1.15,4.4,6.9)
    W(((-5.5,-5.2),(5.5,-5.2)),[0.5],1.9,0.6,3.8,'door')
    W(((-5.5,-5.2),(5.5,-5.2)),[0.055,0.5,0.945],1.05,4.05,6.7,'door')  # 2nd-floor balcony doors incl. angles
    W(((-11.6,-6.1),(-5.5,-6.1)),[0.3,0.7],1.05,1.2,3.5); W(((-11.6,-6.1),(-5.5,-6.1)),[0.3,0.7],1.05,4.3,6.1)
    W(((5.5,-6.1),(11.3,-6.1)),[0.3,0.7],1.05,1.2,3.5); W(((5.5,-6.1),(11.3,-6.1)),[0.3,0.7],1.05,4.3,6.1)
    W(((-11.6,5.3),(11.3,5.3)),[0.15,0.38,0.62,0.85],1.05,1.2,3.5); W(((-11.6,5.3),(11.3,5.3)),[0.15,0.38,0.62,0.85],1.05,4.3,6.1)
    W(((-11.6,-6.1),(-11.6,5.3)),[0.35,0.7],1.05,1.2,3.5); W(((11.3,-6.1),(11.3,6.6)),[0.35,0.7],1.05,1.2,3.5)
    for (u,v) in [(-5.5,-5.2),(5.5,-5.2),(-11.6,-6.1),(-5.5,-6.1),(5.5,-6.1),(11.3,-6.1)]:  # quoins
        for i in range(6): s.box(u-0.23,u+0.23,v-0.23,v+0.23,0.75+i*1.02,1.22+i*1.02,mat='trim')
    for (u,v,h1) in [(-3.08,-5.28,3.6),(3.08,-5.28,3.6),(-3.08,-5.28,6.9),(3.08,-5.28,6.9),
                     (-9.77,-6.18,3.5),(-7.33,-6.18,3.5),(7.24,-6.18,3.5),(9.66,-6.18,3.5),
                     (-9.77,-6.18,6.1),(-7.33,-6.18,6.1),(7.24,-6.18,6.1),(9.66,-6.18,6.1)]:
        s.seg((u-0.68,v),(u+0.68,v),h1+0.1,h1+0.34,mat='trim',off=0.05)  # jackarch
        s.box(u-0.12,u+0.12,v-0.12,v+0.12,h1+0.04,h1+0.52,mat='trim')  # keystone
    s.band(-5.5,5.5,-5.2,9.6,7.55,7.9,mat='trim',off=0.09)
    s.band(-11.6,-5.5,-6.1,5.3,6.1,6.4,mat='trim',off=0.08); s.band(5.5,11.3,-6.1,6.6,6.1,6.4,mat='trim',off=0.08)
    s.chimney(-5.3,2.0,7.9,10.1,w=0.8); s.chimney(5.3,2.0,7.9,10.1,w=0.8)  # corbel-capped chimneys
    s.steps(((-4.2,-10.2),(4.2,-10.2)),0.5,w=3.0,top=1.0,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4 m / total 11.0 m from nomination description + photo proportion; Overture height 5.65965461730957 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
