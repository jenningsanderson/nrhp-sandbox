#!/usr/bin/env python3
"""Grouselands (83004224), Danville, Caledonia County, VT.
Evidence: Continuously connected complex: main house + service wing + attached horsebarn, remodelled 1904 into Shingle-style country estate (Section 7).
Evidence: Main block c.1865 2.5-story 3x2-bay Italianate transformed: bellcast gambrel roof of red slate, undulating wood-shingle walls, large Doric veranda; 1.5-story service wing with paired eave brackets, 2/2 sash.
Evidence: 1906 1.5-story horsebarn: asbestos siding, double garage doors, hip-roofed wall-dormer hay door, cupola. Named footprint 'Broadview Farm B&B' (historic name Broadview).
Match: reassigned-confident: named 'Broadview Farm B&B' 618a6f6a (Grouselands historically Broadview), 22.8m, connected-complex plan matches. Chosen 618a6f6a-c163-46c3-99e9-17bbb5a04d57 score 17.2 dist 22.8m.
Footprint problem: complex connected footprint; bellcast gambrel approximated with steep gable, shed/sugarhouse not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -86.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="83004224"; NAME='Grouselands'; GERS="618a6f6a-c163-46c3-99e9-17bbb5a04d57"
ANG=-86.4; EAVE=7.2; TOTAL=11.0
WALL=[0.4, 0.34, 0.28]; ROOF=[0.48, 0.26, 0.22]; ACCENT=[0.15, 0.17, 0.19]; TEXTURE="clapboard"
ANCHOR=(-72.1199642125, 44.4936251125)
FOOTPRINTS=[
 {'gersId': '618a6f6a-c163-46c3-99e9-17bbb5a04d57', 'version': 1, 'outline': [[-72.1198658, 44.4936762], [-72.1198738, 44.4937674], [-72.1200056, 44.4937615], [-72.1199979, 44.4936744], [-72.1200557, 44.4936719], [-72.1200305, 44.4933864], [-72.1199298, 44.4933909], [-72.1199546, 44.4936722], [-72.1198658, 44.4936762]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000002bba9ae1ab0752c023e81ec8303f46406ca92803ac0752c05d6a29c5333f46408fd5f72bae0752c00f43ab93333f4640ad05ac0bae0752c0ac6f05b9303f4640b24c1afeae0752c023ba0ca4303f464071016894ae0752c045251a49273f464036340aeeac0752c06fd2d96e273f46404e000f56ad0752c0e1f890a6303f46402bba9ae1ab0752c023e81ec8303f4640",-72.1199642125,44.4936251125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # stage-5 helpers (explicit local primitives; dimensions at call sites)
    def panel(seg,t,w,h0,h1,mat='accent',off=0.10):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def shutters(seg,ts,w,h0,h1):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**.5
        for t in ts:
            for d in (-(w/2+0.30),(w/2+0.30)): panel(seg,t+d/L,0.44,h0,h1)
    def gambrel(u0,u1,v0,v1,eave,mid,ridge,inset):
        prof=[(v0-0.3,eave),(v0+inset,mid),((v0+v1)/2,ridge),(v1-inset,mid),(v1+0.3,eave)]
        for (va,ha),(vb,hb) in zip(prof,prof[1:]):
            s.B.roof_quad('roof',(s.T(u0-0.3,va),ha),(s.T(u1+0.3,va),ha),(s.T(u1+0.3,vb),hb),(s.T(u0-0.3,vb),hb))
        for u in (u0,u1):
            for i in range(1,len(prof)-1):
                s.B.g.triangle('wall',P(s.T(u,prof[0][0]+0.3),eave),P(s.T(u,prof[i][0]),prof[i][1]),P(s.T(u,prof[i+1][0]),prof[i+1][1]))
    def mansard(u0,u1,v0,v1,eave,top,inset):
        stages=[(eave,0.0),((eave+top)/2,inset*0.38),(top,inset)]
        for (ha,ia),(hb,ib) in zip(stages,stages[1:]):
            A=[(u0+ia,v0+ia),(u1-ia,v0+ia),(u1-ia,v1-ia),(u0+ia,v1-ia)]
            B=[(u0+ib,v0+ib),(u1-ib,v0+ib),(u1-ib,v1-ib),(u0+ib,v1-ib)]
            for k in range(4):
                s.B.roof_quad('roof',(s.T(*A[k]),ha),(s.T(*A[(k+1)%4]),ha),(s.T(*B[(k+1)%4]),hb),(s.T(*B[k]),hb))
        s.box(u0+inset,u1-inset,v0+inset,v1-inset,top-0.08,top,mat='roof')
    # stage-1 massing/footprint lock
    s.walls(-15.3,-5.1,-2.3,8.2,0,7.2)
    gambrel(-15.3,-5.1,-2.3,8.2,7.2,9.5,11.0,2.4)  # bellcast gambrel, red slate
    s.walls(-5.6,10.0,-6.9,1.1,0,5.0)
    s.roof_gable(-5.6,10.0,-6.9,1.1,5.0,8.0,axis='u')
    s.walls(10.0,26.0,-6.9,1.1,0,5.4)
    s.roof_gable(10.0,26.0,-6.9,1.1,5.4,8.6,axis='u')
    # stage-2 identity/openings
    W(((-15.3,-2.3),(-5.1,-2.3)),[0.167, 0.5, 0.833],1.05,1.1,3.4)
    W(((-5.1,8.2),(-15.3,8.2)),[0.167, 0.5, 0.833],1.05,1.1,3.4)
    W(((-15.3,8.2),(-15.3,-2.3)),[0.167, 0.5, 0.833],1.05,1.1,3.4)
    W(((-5.1,-2.3),(-5.1,8.2)),[0.167, 0.5, 0.833],1.05,1.1,3.4)
    W(((-15.3,-2.3),(-5.1,-2.3)),[0.167, 0.5, 0.833],1.05,4.6,6.9)
    W(((-5.1,8.2),(-15.3,8.2)),[0.167, 0.5, 0.833],1.05,4.6,6.9)
    W(((-15.3,8.2),(-15.3,-2.3)),[0.167, 0.5, 0.833],1.05,4.6,6.9)
    W(((-5.1,-2.3),(-5.1,8.2)),[0.167, 0.5, 0.833],1.05,4.6,6.9)
    W(((-5.6,-6.9),(10.0,-6.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((10.0,1.1),(-5.6,1.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,2.9)
    W(((-5.6,1.1),(-5.6,-6.9)),[0.25, 0.75],1.05,1.0,2.9)
    W(((10.0,-6.9),(10.0,1.1)),[0.25, 0.75],1.05,1.0,2.9)
    W(((-5.6,-6.9),(10.0,-6.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.8,4.9)
    W(((10.0,1.1),(-5.6,1.1)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.8,4.9)
    W(((-5.6,1.1),(-5.6,-6.9)),[0.25, 0.75],1.05,3.8,4.9)
    W(((10.0,-6.9),(10.0,1.1)),[0.25, 0.75],1.05,3.8,4.9)
    W(((10.0,-6.9),(26.0,-6.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.2)
    W(((26.0,1.1),(10.0,1.1)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.2)
    W(((10.0,1.1),(10.0,-6.9)),[0.25, 0.75],1.05,1.1,3.2)
    W(((26.0,-6.9),(26.0,1.1)),[0.25, 0.75],1.05,1.1,3.2)
    s.win(((-15.3,-2.3),(-5.1,-2.3)),0.5,1.25,0.25,2.85,'door')
    s.box(-15.3,-5.1,-4.4,-2.3,3.3,3.65,mat='roof')
    for u in (-14.4,-11.5,-8.6,-5.9): s.column(u,-4.15,0,3.3,r=0.15)
    s.win(((10.0,-6.9),(26.0,-6.9)),0.35,3.2,0.3,3.6,'door'); s.win(((10.0,-6.9),(26.0,-6.9)),0.7,3.2,0.3,3.6,'door')
    s.box(16.8,19.2,-4.1,-1.7,8.6,10.0,mat='wall'); s.pyramid(18.0,-2.9,1.4,1.4,10.0,11.2)
    # stage-3 materials/refinement
    for u in (-13.0,-7.5): s.chimney(u,3.0,10.0,11.8,w=0.85,mat='roof')
    s.band(-15.3,-5.1,-2.3,8.2,6.75,7.2,mat='trim',off=0.11)
    s.dormer(18.0,-6.3,'S',5.8,w=1.8,h=1.6,depth=1.6)

    # stage-5 fix: bellcast gambrel (above), large Doric veranda, shingle walls, trapezoidal bay
    s.box(-15.6,-4.8,-4.9,-2.3,0,0.4,mat='trim')  # veranda deck
    s.roof_hip(-15.6,-4.8,-4.9,-2.3,3.65,4.55,1.2,over=0.25)
    s.box(-15.6,-4.8,-4.9,-4.55,3.15,3.65,mat='trim')  # veranda entablature
    for u in (-15.0,-12.6,-10.2,-7.8,-5.4): s.column(u,-4.6,0.4,3.65,r=0.16)  # Doric columns
    s.rail(((-15.6,-4.9),(-4.8,-4.9)),0.5,1.3,n=15)
    s.prism([(-6.4,-2.3),(-4.6,-2.3),(-4.9,-3.6),(-6.1,-3.6)],0.4,3.1,mat='wall',cap='roof')  # trapezoidal bay, diamond lights
    s.win(((-6.1,-3.6),(-4.9,-3.6)),0.5,0.95,1.0,2.8)
    s.band(-15.3,-5.1,-2.3,8.2,3.35,3.65,mat='trim',off=0.12)  # beltcourse, shingle curl line
    s.brackets(((-5.6,-6.9),(10.0,-6.9)),4.95,n=14)  # paired eave brackets, service wing
    for t in (0.35,0.7): panel(((10.0,-6.9),(26.0,-6.9)),t,3.2,0.3,3.6,mat='roof',off=0.12)  # horsebarn garage doors
    for seg in [((16.8,-4.1),(19.2,-4.1)),((19.2,-1.7),(16.8,-1.7))]:
        panel(seg,0.5,1.1,8.9,9.8,mat='accent',off=0.1)  # cupola louvers
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/ridge 11.0m main block; Overture height 9.8m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
