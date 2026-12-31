#!/usr/bin/env python3
"""Lind Houses (88001589), South Ryegate, Caledonia County, VT.
Evidence: Seven identical 2-story gable-front balloon-frame row houses c.1905, Colonial Revival/Queen Anne, each main block 24x32ft, 3x3 bays, brick foundation, clapboards, asphalt roof, interior brick chimney (Section 7).
Evidence: Each has 1-story Queen Anne front porch (turned posts, scrollsawn brackets, balustrade) and rear 1-story gable shed wing; #6/#7 rear carriage barns. Spaced c.10ft apart on Pleasant St.
Evidence: Chosen footprint is one row house (point-in-footprint); the other six are separate footprints and not modelled in this GERS model.
Match: confident for one unit (point-in-footprint, score 90); row of seven not in single footprint. Chosen 5f5a9f84-be39-46d1-9ef4-7ef9993595b7 score 90.0 dist 0.0m.
Footprint problem: complex: seven-house row, only the matched unit modelled; siblings are separate GERS footprints
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 88.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="88001589"; NAME='Lind Houses'; GERS="5f5a9f84-be39-46d1-9ef4-7ef9993595b7"
ANG=88.6; EAVE=6.4; TOTAL=9.4
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.13820211333334, 44.185377446666664)
FOOTPRINTS=[
 {'gersId': '5f5a9f84-be39-46d1-9ef4-7ef9993595b7', 'version': 1, 'outline': [[-72.1382032, 44.1853573], [-72.1382011, 44.185435], [-72.1382182, 44.1854352], [-72.1382861, 44.185436], [-72.1382861, 44.1854354], [-72.1382911, 44.185292], [-72.1382051, 44.185291], [-72.1382042, 44.1853229], [-72.1381853, 44.1853217], [-72.1381559, 44.1853198], [-72.1381123, 44.1853171], [-72.1380987, 44.1854279], [-72.1381928, 44.1854338], [-72.1381939, 44.1854339], [-72.1381977, 44.1854027], [-72.1382032, 44.1853573]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000010000000f70c3c52d80852c095c9bac9b91746405c316d49d80852c052448655bc174640912d2691d80852c07cc33357bc174640733ff1add90852c023c0e95dbc174640733ff1add90852c0a642e158bc174640fcf4e9c2d90852c0ef1af4a5b7174640fc28345ad80852c01f9f909db7174640dfca6d56d80852c0965929a9b81746406e122807d80852c09c5e189fb8174640f70fd88bd70852c09026288fb817464039ebf8d4d60852c0ddf18178b8174640b007ee9bd60852c00b22f719bc174640bb229d26d80852c05849754bbc1746406e403a2bd80852c0ed084c4cbc1746407a782a3bd80852c0888b9246bb174640f70c3c52d80852c095c9bac9b9174640",-72.13820211333334,44.185377446666664)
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
    s.walls(-9.6,6.4,-0.0,6.9,0,6.4)
    s.roof_gable(-9.6,6.4,-0.0,6.9,6.4,9.4,axis='u')
    s.walls(-6.5,6.2,-8.1,0.0,0,2.9)
    s.roof_gable(-6.5,6.2,-8.1,0.0,2.9,4.5,axis='u')  # rear 1-story shed wing, lowered
    # stage-2 identity/openings
    W(((-9.6,-0.0),(6.4,-0.0)),[0.167, 0.5, 0.833],1.05,1.1,3.2)
    W(((6.4,6.9),(-9.6,6.9)),[0.167, 0.5, 0.833],1.05,1.1,3.2)
    W(((-9.6,6.9),(-9.6,-0.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.2)
    W(((6.4,-0.0),(6.4,6.9)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.2)
    W(((-9.6,-0.0),(6.4,-0.0)),[0.167, 0.5, 0.833],1.05,4.3,6.1)
    W(((6.4,6.9),(-9.6,6.9)),[0.167, 0.5, 0.833],1.05,4.3,6.1)
    W(((-9.6,6.9),(-9.6,-0.0)),[0.125, 0.375, 0.625, 0.875],1.05,4.3,6.1)
    W(((6.4,-0.0),(6.4,6.9)),[0.125, 0.375, 0.625, 0.875],1.05,4.3,6.1)
    W(((-6.5,-8.1),(6.2,-8.1)),[0.25, 0.75],1.05,1.0,2.7)
    W(((6.2,0.0),(-6.5,0.0)),[0.25, 0.75],1.05,1.0,2.7)
    W(((-6.5,0.0),(-6.5,-8.1)),[0.167, 0.5, 0.833],1.05,1.0,2.7)
    W(((6.2,-8.1),(6.2,0.0)),[0.167, 0.5, 0.833],1.05,1.0,2.7)
    s.win(((6.4,-0.0),(6.4,6.9)),0.3,1.25,0.25,2.85,'door')
    s.roof_hip(6.4,8.6,-0.5,6.9,3.2,4.15,1.0,over=0.25)  # Queen Anne porch hip roof
    for v in (0.2,2.6,5.0,6.6): s.column(8.35,v,0,3.2,r=0.11)
    s.rail(((8.6,-0.5),(8.6,6.9)),0.35,1.2,n=11)
    s.box(6.4,8.6,-0.5,6.9,0,0.35,mat='trim')
    # stage-3 materials/refinement
    s.chimney(-1.6,3.4,8.4,10.2,w=0.75,mat='roof')  # interior brick chimney
    s.band(-9.6,6.4,0.0,6.9,6.0,6.4,mat='trim',off=0.1)
    s.steps(((6.4,0.0),(6.4,6.9)),0.3,w=1.8,top=0.4,n=2)

    # stage-5 fix: readable Queen Anne front porch; rear shed wing lowered (above); white clapboards in texture
    s.box(6.4,8.75,-0.65,7.05,2.78,3.2,mat='trim')  # porch entablature/frieze
    for v in (0.2,1.4,2.6,3.8,5.0,6.6): s.column(8.45,v,0.35,3.2,r=0.11)  # turned posts
    s.brackets(((8.6,-0.5),(8.6,6.9)),2.78,n=10)  # scrollsawn brackets
    s.rail(((6.4,-0.5),(8.6,-0.5)),0.45,1.25,n=4); s.rail(((8.6,6.9),(6.4,6.9)),0.45,1.25,n=4)
    s.band(-9.6,6.4,0.0,6.9,0,0.6,mat='roof',off=0.08)  # brick foundation
    for u in (-9.6,6.4):
        for v in (0.0,6.9): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,6.0,mat='trim')  # cornerboards
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/ridge 9.4m (2.5-story main block); Overture height 8.9m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
