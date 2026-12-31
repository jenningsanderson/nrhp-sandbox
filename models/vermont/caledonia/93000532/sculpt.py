#!/usr/bin/env python3
"""Riverside (93000532), Lyndonville, Caledonia County, VT.
Evidence: 2-story hip-roofed Italianate house (1866-67) with belvedere and veranda, 2.5-story gable wing and 1.5-story gable wing east; main block 3x2 bays 28x32ft, granite foundation, clapboards (Section 7).
Evidence: Bracketed belvedere with finial and twin interior brick chimneys on shallow asphalt hip roof, central front gable dormer, dentilled box cornice, 2/2 sash with louvered shutters, polygonal bay window south front.
Evidence: Farmstead estate with barns; chosen footprint merges house+wings (670m2). Modelled as main block + west wing + east wing + veranda.
Match: assumptive-nearest (1.1m) merged estate footprint. Chosen 858a0f5c-aa6f-4198-a58c-5ff33a0a8b70 score 38.9 dist 1.1m.
Footprint problem: complex merged footprint incl. wings/veranda; barns separate/not modelled, main block enlarged to footprint scale
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -82.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="93000532"; NAME='Riverside'; GERS="858a0f5c-aa6f-4198-a58c-5ff33a0a8b70"
ANG=-82.7; EAVE=7.2; TOTAL=11.0
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-71.99378167500001, 44.51321953)
FOOTPRINTS=[
 {'gersId': '858a0f5c-aa6f-4198-a58c-5ff33a0a8b70', 'version': 1, 'outline': [[-71.9937644, 44.5134112], [-71.9939272, 44.5133965], [-71.9939129, 44.5133164], [-71.9939517, 44.5133129], [-71.993936, 44.5132254], [-71.9939703, 44.5132223], [-71.9939583, 44.5131554], [-71.9938854, 44.5131621], [-71.9938768, 44.5131139], [-71.9937321, 44.513127], [-71.993724, 44.5130816], [-71.9936767, 44.5130859], [-71.9936848, 44.5131313], [-71.9936503, 44.5131345], [-71.993653, 44.5131497], [-71.9936226, 44.5131524], [-71.9936437, 44.5132711], [-71.9936504, 44.5132705], [-71.9936627, 44.5133392], [-71.9937502, 44.5133313], [-71.9937644, 44.5134112]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000015000000767bffd599ff51c037b34c75b7414640b6a6d4809cff51c0c0b0fcf9b6414640a424da449cff51c00f400f5ab44146406e5397e79cff51c0b60eb33cb44146404b94bda59cff51c0ff3cb25eb141464080ec9a359dff51c0f909b144b14146409e0546039dff51c006627e13af414640333e82d19bff51c0fa85b24baf414640331070ad9bff51c0bfcf5db7ad414640119f854e99ff51c0e8d84125ae41464005508c2c99ff51c0f5166aa8ac4146400553286698ff51c0f5447cccac41464011a2218898ff51c0e8065449ae414640478a6df797ff51c083f92b64ae414640a0a4c00298ff51c0e2b9ade3ae41464041e43e8397ff51c095ee53faae41464018d8bedb97ff51c0b03d0edeb241464012ead8f797ff51c033c005d9b241464053f06f2b98ff51c09de05119b54146402e59709a99ff51c0afc10cd7b4414640767bffd599ff51c037b34c75b7414640",-71.99378167500001,44.51321953)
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
    s.walls(-11.9,10.6,-9.0,11.0,0,7.2)
    s.roof_hip(-11.9,10.6,-9.0,11.0,7.2,10.2,6.4)
    s.walls(-20.9,-11.9,-9.0,4.0,0,7.8)
    s.roof_gable(-20.9,-11.9,-9.0,4.0,7.8,11.0,axis='u')
    s.walls(10.6,15.7,2.6,6.4,0,4.8)
    s.roof_gable(10.6,15.7,2.6,6.4,4.8,7.4,axis='u')
    s.walls(-2.2,5.3,-14.8,-9.0,0,3.6)
    s.roof_gable(-2.2,5.3,-14.8,-9.0,3.6,5.6,axis='u')
    # stage-2 identity/openings
    W(((-11.9,-9.0),(10.6,-9.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.4)
    W(((10.6,11.0),(-11.9,11.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.4)
    W(((-11.9,11.0),(-11.9,-9.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.4)
    W(((10.6,-9.0),(10.6,11.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.4)
    W(((-11.9,-9.0),(10.6,-9.0)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,6.9)
    W(((10.6,11.0),(-11.9,11.0)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,6.9)
    W(((-11.9,11.0),(-11.9,-9.0)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,6.9)
    W(((10.6,-9.0),(10.6,11.0)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,6.9)
    W(((-20.9,-9.0),(-11.9,-9.0)),[0.167, 0.5, 0.833],1.05,1.1,3.4)
    W(((-11.9,4.0),(-20.9,4.0)),[0.167, 0.5, 0.833],1.05,1.1,3.4)
    W(((-20.9,4.0),(-20.9,-9.0)),[0.167, 0.5, 0.833],1.05,1.1,3.4)
    W(((-11.9,-9.0),(-11.9,4.0)),[0.167, 0.5, 0.833],1.05,1.1,3.4)
    W(((-20.9,-9.0),(-11.9,-9.0)),[0.167, 0.5, 0.833],1.05,4.8,7.4)
    W(((-11.9,4.0),(-20.9,4.0)),[0.167, 0.5, 0.833],1.05,4.8,7.4)
    W(((-20.9,4.0),(-20.9,-9.0)),[0.167, 0.5, 0.833],1.05,4.8,7.4)
    W(((-11.9,-9.0),(-11.9,4.0)),[0.167, 0.5, 0.833],1.05,4.8,7.4)
    W(((10.6,2.6),(15.7,2.6)),[0.25, 0.75],1.05,1.0,2.9)
    W(((15.7,6.4),(10.6,6.4)),[0.25, 0.75],1.05,1.0,2.9)
    W(((10.6,6.4),(10.6,2.6)),[0.25, 0.75],1.05,1.0,2.9)
    W(((15.7,2.6),(15.7,6.4)),[0.25, 0.75],1.05,1.0,2.9)
    W(((-2.2,-14.8),(5.3,-14.8)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((5.3,-9.0),(-2.2,-9.0)),[0.167, 0.5, 0.833],1.05,1.0,2.8)
    W(((-2.2,-9.0),(-2.2,-14.8)),[0.25, 0.75],1.05,1.0,2.8)
    W(((5.3,-14.8),(5.3,-9.0)),[0.25, 0.75],1.05,1.0,2.8)
    s.win(((-11.9,-9.0),(10.6,-9.0)),0.5,1.25,0.25,2.85,'door')
    s.box(-1.7,1.7,-1.7,1.7,10.2,12.1,mat='wall')  # bracketed belvedere
    s.brackets(((-1.7,-1.7),(1.7,-1.7)),10.35,n=6); s.brackets(((1.7,1.7),(-1.7,1.7)),10.35,n=6)
    for seg in [((-1.7,-1.7),(1.7,-1.7)),((1.7,1.7),(-1.7,1.7)),((-1.7,1.7),(-1.7,-1.7)),((1.7,-1.7),(1.7,1.7))]:
        s.win(seg,0.5,1.7,10.55,11.95,'arch')
    s.roof_hip(-1.7,1.7,-1.7,1.7,12.1,13.15,1.1,over=0.35)
    s.cyl(0,0,0.09,13.15,13.95,mat='accent',seg=6)  # turned finial staff
    s.cone(0,0,0.32,13.35,13.85,seg=8)
    for t in (0.3,0.7): s.win(((-11.9,-9.0),(10.6,-9.0)),t,1.7,1.1,3.6,'arch')
    # stage-3 materials/refinement
    for u in (-7.0,7.0): s.chimney(u,1.0,9.4,11.4,w=0.85,mat='roof')  # twin interior brick chimneys
    s.band(-11.9,10.6,-9.0,11.0,6.75,7.2,mat='trim',off=0.12)
    s.brackets(((-11.9,-9.0),(10.6,-9.0)),6.7,n=16)
    s.dormer(0,-8.4,'S',7.6,w=1.5,h=1.6,depth=1.6)

    # stage-5 fix: wraparound veranda (south front + west return), polygonal bay, shutters, dentilled cornice
    s.box(-11.9,10.6,-11.1,-9.0,0,0.4,mat='trim')  # veranda deck, south front
    s.roof_hip(-11.9,10.6,-11.1,-9.0,3.55,4.35,1.0,over=0.25)
    s.box(-11.9,10.6,-11.1,-10.75,3.12,3.55,mat='trim')  # veranda entablature
    for u in (-11.3,-8.5,-5.7,-2.9,-0.1,2.7,5.5,8.3,10.1): s.column(u,-10.85,0.4,3.55,r=0.13)  # chamfered columns
    s.rail(((-11.9,-11.1),(10.6,-11.1)),0.5,1.3,n=24)
    s.box(-13.9,-11.9,-9.0,4.0,0,0.4,mat='trim')  # west return deck (over wing junction zone)
    s.roof_hip(-13.9,-11.9,-9.0,4.0,3.55,4.35,0.9,over=0.25)
    for v in (-8.4,-5.6,-2.8,0.0,2.8): s.column(-13.65,v,0.4,3.55,r=0.13)
    s.rail(((-13.9,-9.0),(-13.9,4.0)),0.5,1.3,n=14)
    s.prism([(5.2,-9.0),(8.2,-9.0),(8.7,-10.3),(7.6,-11.2),(5.8,-11.2),(4.7,-10.3)],0.4,3.35,mat='wall',cap='roof')  # polygonal bay, south front right flank
    s.win(((5.8,-11.2),(7.6,-11.2)),0.5,1.25,1.0,2.9)
    shutters(((-11.9,-9.0),(10.6,-9.0)),[0.167,0.833],1.05,1.1,3.4)
    shutters(((-11.9,-9.0),(10.6,-9.0)),[0.167,0.5,0.833],1.05,4.6,6.9)
    s.brackets(((10.6,11.0),(-11.9,11.0)),6.7,n=16); s.brackets(((-11.9,11.0),(-11.9,-9.0)),6.7,n=14)
    s.band(-11.9,10.6,-9.0,11.0,0,0.65,mat='roof',off=0.08)  # granite foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/ridge 10.2m, belvedere to 13.4m; Overture height 10.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
