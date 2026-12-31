#!/usr/bin/env python3
"""St. Johnsbury Athenaeum (96000970), St. Johnsbury, Caledonia County, VT.
Evidence: Library (1871) two stories over full basement, rubble foundation, rock-faced granite ashlar/brick over timber frame, mansard roof with dormers in slate flanks; front 47ft on Main St, sides 95ft west (Section 7).
Evidence: Art Gallery (1873) extends 50ft west at NW portion, west elevation 25ft, cross-shaped gallery 37ft across bays, single tall story no dormers; 1924 1-story children's library addition SW, flat roof 30x35ft.
Evidence: East entrance up nine steps/5ft. Mansard approximated with steep gable + dormer row; footprint merges library+gallery+addition (702m2).
Match: confident (point-in-footprint + name-sim 0.94 + polygon, score 143.4). Chosen 89ad3639-34a2-48e4-a0ab-8ca9be3333f4 score 143.4 dist 0.0m.
Footprint problem: complex merged footprint; mansard approximated, gallery cross-plan simplified
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 12.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="96000970"; NAME='St. Johnsbury Athenaeum'; GERS="89ad3639-34a2-48e4-a0ab-8ca9be3333f4"
ANG=12.6; EAVE=10.6; TOTAL=15.2
WALL=[0.48, 0.34, 0.28]; ROOF=[0.34, 0.36, 0.4]; ACCENT=[0.13, 0.15, 0.18]; TEXTURE="ashlar"
ANCHOR=(-72.021560075, 44.418395358333335)
FOOTPRINTS=[
 {'gersId': '89ad3639-34a2-48e4-a0ab-8ca9be3333f4', 'version': 1, 'outline': [[-72.0212192, 44.4185271], [-72.0215937, 44.4184669], [-72.0215824, 44.4184309], [-72.0216148, 44.4184257], [-72.0216263, 44.4184622], [-72.0217789, 44.4184377], [-72.0217455, 44.4183314], [-72.0216835, 44.4183414], [-72.021663, 44.4182763], [-72.0215104, 44.4183008], [-72.0215241, 44.4183442], [-72.0211791, 44.4183997], [-72.0212192, 44.4185271]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000000783c6a75b0152c0af7ec74b923546402dd38aca610152c0b0fac85290354640d48a259b610152c06391cb248f35464003c70a23620152c028a72cf98e354640f1ce4653620152c05dce5b2b903546408bcf53d3640152c0ec74d65d8f35464073d53c47640152c0e8f120e28b35464038d73043630152c00cc803368c354640212235ed620152c09098ea138a3546408721286d600152c000f26fe18a354640da649ea6600152c053bc804d8c354640f57695ff5a0152c0ff13121f8e3546400783c6a75b0152c0af7ec74b92354640",-72.021560075,44.418395358333335)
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
    s.walls(1.6,29.7,-6.1,8.3,0,10.6)
    mansard(1.6,29.7,-6.1,8.3,10.6,14.7,2.3)  # slate mansard flanks
    s.walls(-16.0,1.6,-3.7,8.4,0,8.8)
    s.roof_gable(-16.0,1.6,-3.7,8.4,8.8,12.6,axis='u')
    s.walls(-10.9,1.6,-11.1,-3.7,0,5.2)
    s.box(-10.9,1.6,-11.1,-3.7,5.2,5.8,mat='roof')
    # stage-2 identity/openings
    W(((1.6,-6.1),(29.7,-6.1)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.4,5.2)
    W(((29.7,8.3),(1.6,8.3)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.4,5.2)
    W(((1.6,8.3),(1.6,-6.1)),[0.167, 0.5, 0.833],1.05,1.4,5.2)
    W(((29.7,-6.1),(29.7,8.3)),[0.167, 0.5, 0.833],1.05,1.4,5.2)
    W(((1.6,-6.1),(29.7,-6.1)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,6.6,10.0)
    W(((29.7,8.3),(1.6,8.3)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,6.6,10.0)
    W(((1.6,8.3),(1.6,-6.1)),[0.167, 0.5, 0.833],1.05,6.6,10.0)
    W(((29.7,-6.1),(29.7,8.3)),[0.167, 0.5, 0.833],1.05,6.6,10.0)
    W(((-16.0,-3.7),(1.6,-3.7)),[0.125, 0.375, 0.625, 0.875],1.05,1.4,6.4)
    W(((1.6,8.4),(-16.0,8.4)),[0.125, 0.375, 0.625, 0.875],1.05,1.4,6.4)
    W(((-16.0,8.4),(-16.0,-3.7)),[0.167, 0.5, 0.833],1.05,1.4,6.4)
    W(((1.6,-3.7),(1.6,8.4)),[0.167, 0.5, 0.833],1.05,1.4,6.4)
    W(((-10.9,-11.1),(1.6,-11.1)),[0.167, 0.5, 0.833],1.05,1.2,4.2)
    W(((1.6,-3.7),(-10.9,-3.7)),[0.167, 0.5, 0.833],1.05,1.2,4.2)
    W(((-10.9,-3.7),(-10.9,-11.1)),[0.25, 0.75],1.05,1.2,4.2)
    W(((1.6,-11.1),(1.6,-3.7)),[0.25, 0.75],1.05,1.2,4.2)
    s.win(((29.7,-6.1),(29.7,8.3)),0.5,1.25,0.25,2.85,'door')
    for t in (0.3,0.5,0.7): s.win(((29.7,-6.1),(29.7,8.3)),t,1.7,1.2,5.6,'arch')
    for t in (0.3,0.5,0.7): s.win(((29.7,-6.1),(29.7,8.3)),t,1.5,6.8,10.2,'arch')
    s.box(29.7,31.4,-1.6,3.8,0,0.9,mat='accent')
    s.steps(((29.7,-6.1),(29.7,8.3)),0.5,w=3.2,top=0.9,n=5)
    for u in (6.0,12.0,18.0,24.0): s.dormer(u,7.55,'N',10.75,w=1.45,h=2.0,depth=1.8)  # mansard dormers, north flank
    for u in (6.0,12.0,18.0,24.0): s.dormer(u,-5.35,'S',10.75,w=1.45,h=2.0,depth=1.8)  # mansard dormers, south flank
    # stage-3 materials/refinement
    s.band(1.6,29.7,-6.1,8.3,10.1,10.6,mat='accent',off=0.14)
    s.band(-16.0,1.6,-3.7,8.4,8.35,8.8,mat='accent',off=0.12)
    for u,v in [(29.7,8.3),(29.7,-6.1)]: s.box(u-0.55,u+0.55,v-0.55,v+0.55,0,11.6,mat='trim')  # stone corner quoins
    s.chimney(8.0,1.1,13.8,15.4,w=1.0,mat='wall')

    # stage-5 fix: mansard (above) + dormers, tall arched entrance/windows, granite/brick palette, gallery cross
    front=((29.7,-6.1),(29.7,8.3))
    s.win(front,0.5,2.5,0.9,5.9,'arch')  # tall arched entrance
    panel(front,0.5,1.7,0.95,4.6,mat='accent',off=0.13)
    for t in (0.18,0.82): s.win(front,t,1.7,1.2,5.6,'arch')
    s.win(front,0.5,1.9,6.8,10.3,'arch')  # tall second-story arch over entrance
    for seg,ts in [(((1.6,8.3),(29.7,8.3)),[0.12,0.3,0.5,0.7,0.88]),(((29.7,-6.1),(1.6,-6.1)),[0.12,0.3,0.5,0.7,0.88])]:
        for t in ts: s.win(seg,t,1.6,5.9,10.1,'arch')  # tall arched side windows
    for t in (0.25,0.5,0.75): s.win(((-16.0,8.4),(1.6,8.4)),t,1.7,2.2,7.9,'arch')  # gallery tall windows
    s.band(-10.9,1.6,-11.1,-3.7,5.0,5.8,mat='trim',off=0.12)  # children's-library parapet
    s.band(1.6,29.7,-6.1,8.3,0,1.0,mat='trim',off=0.1)  # rubble/granite foundation course
    for u in (1.6,29.7):
        for v in (-6.1,8.3):
            for k in range(7): s.box(u-0.62,u+0.62,v-0.62,v+0.62,0.6+k*1.45,1.25+k*1.45,mat='trim')  # alternating quoins
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.6m/ridge 15.2m; Overture height 15.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
