#!/usr/bin/env python3
"""Marshall, Caleb H., House (94000868), St. Johnsbury, Caledonia County, VT.
Evidence: Large 2.5-story gable-front Italianate house c.1858, brackets and bay windows, Colonial Revival porch, long 2-story rear wing with matching double-decker porch (Section 7).
Evidence: Brick foundation, asbestos siding, asphalt roof, cross gable north side, paired eave brackets, round-headed gable windows; sidehall entrance left bay of 2-bay front, polygonal bay right bay.
Evidence: Wraparound 1-story hip-roof porch Tuscan colonnettes/shingled apron. Footprint merges house + rear wing + garage zone (509m2).
Match: confident (point-in-footprint, score 90). Chosen 5c151b00-2da5-48e3-9e4f-bb723c9878e3 score 90.0 dist 0.0m.
Footprint problem: complex merged footprint; garage zone modelled as north mass, junctions simplified
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -21.4 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="94000868"; NAME='Marshall, Caleb H., House'; GERS="5c151b00-2da5-48e3-9e4f-bb723c9878e3"
ANG=-21.4; EAVE=7.6; TOTAL=11.0
WALL=[0.89, 0.88, 0.83]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.02115193888889, 44.421536172222226)
FOOTPRINTS=[
 {'gersId': '5c151b00-2da5-48e3-9e4f-bb723c9878e3', 'version': 1, 'outline': [[-72.0210521, 44.4216324], [-72.0211044, 44.4216472], [-72.0211123, 44.421633], [-72.0212073, 44.4216598], [-72.0212589, 44.4215664], [-72.0214347, 44.4216159], [-72.0214834, 44.4215278], [-72.0212634, 44.4214658], [-72.0212565, 44.4214784], [-72.0210934, 44.4214324], [-72.0210852, 44.4214474], [-72.0210372, 44.4214339], [-72.0210133, 44.4214772], [-72.0210613, 44.4214907], [-72.0210517, 44.421508], [-72.0210763, 44.4215149], [-72.0210541, 44.421555], [-72.0210894, 44.4215649], [-72.0210521, 44.4216324]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000013000000c740e8ea580152c08d77ec0cf83546404ff344c6590152c099391389f8354640c68267e7590152c00af5f411f8354640effbdc755b0152c0da84c5f2f8354640ef0f4a4e5c0152c0d68b46e3f5354640f9dfa52f5f0152c09ffc8282f73546400a1ae9fb5f0152c06bad799ff435464083e629615c0152c0f5b06197f2354640f51439445c0152c036fc1301f335464055ca2198590152c0c6bc337ff13546407f1bbd75590152c0fbfd07fdf1354640f67f69ac580152c07ef6c88bf1354640fd112b48580152c03c0103f7f235464085ad7e11590152c0b9084268f33546409dc13ae9580152c04e8061f9f335464020ce6850590152c06b234333f435464097bc4bf3580152c08e3ba583f5354640b4d25a87590152c01d52b1d6f5354640c740e8ea580152c08d77ec0cf8354640",-72.02115193888889,44.421536172222226)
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
    s.walls(3.5,12.6,-9.0,4.8,0,7.6)
    s.roof_gable(3.5,12.6,-9.0,4.8,7.6,11.0,axis='v')
    s.walls(-24.2,3.5,-10.5,0.0,0,7.0)
    s.roof_gable(-24.2,3.5,-10.5,0.0,7.0,10.0,axis='u')
    s.walls(-9.1,3.5,0.0,12.8,0,5.6)
    s.roof_gable(-9.1,3.5,0.0,12.8,5.6,8.2,axis='u')
    # stage-2 identity/openings
    W(((3.5,-9.0),(12.6,-9.0)),[0.25, 0.75],1.05,1.1,3.4)
    W(((12.6,4.8),(3.5,4.8)),[0.25, 0.75],1.05,1.1,3.4)
    W(((3.5,4.8),(3.5,-9.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.4)
    W(((12.6,-9.0),(12.6,4.8)),[0.125, 0.375, 0.625, 0.875],1.05,1.1,3.4)
    W(((3.5,-9.0),(12.6,-9.0)),[0.25, 0.75],1.05,4.6,7.1)
    W(((12.6,4.8),(3.5,4.8)),[0.25, 0.75],1.05,4.6,7.1)
    W(((3.5,4.8),(3.5,-9.0)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,7.1)
    W(((12.6,-9.0),(12.6,4.8)),[0.125, 0.375, 0.625, 0.875],1.05,4.6,7.1)
    W(((-24.2,-10.5),(3.5,-10.5)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.1,3.3)
    W(((3.5,0.0),(-24.2,0.0)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.1,3.3)
    W(((-24.2,0.0),(-24.2,-10.5)),[0.167, 0.5, 0.833],1.05,1.1,3.3)
    W(((3.5,-10.5),(3.5,0.0)),[0.167, 0.5, 0.833],1.05,1.1,3.3)
    W(((-24.2,-10.5),(3.5,-10.5)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,4.4,6.7)
    W(((3.5,0.0),(-24.2,0.0)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,4.4,6.7)
    W(((-24.2,0.0),(-24.2,-10.5)),[0.167, 0.5, 0.833],1.05,4.4,6.7)
    W(((3.5,-10.5),(3.5,0.0)),[0.167, 0.5, 0.833],1.05,4.4,6.7)
    W(((-9.1,0.0),(3.5,0.0)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((3.5,12.8),(-9.1,12.8)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((-9.1,12.8),(-9.1,0.0)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((3.5,0.0),(3.5,12.8)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((-9.1,0.0),(3.5,0.0)),[0.167, 0.5, 0.833],1.05,3.9,5.3)
    W(((3.5,12.8),(-9.1,12.8)),[0.167, 0.5, 0.833],1.05,3.9,5.3)
    W(((-9.1,12.8),(-9.1,0.0)),[0.167, 0.5, 0.833],1.05,3.9,5.3)
    W(((3.5,0.0),(3.5,12.8)),[0.167, 0.5, 0.833],1.05,3.9,5.3)
    s.win(((12.6,-9.0),(12.6,4.8)),0.35,1.25,0.25,2.85,'door')
    s.prism([(12.6,-7.6),(13.9,-7.6),(14.55,-6.85),(14.55,-5.35),(13.9,-4.6),(12.6,-4.6)],0,7.2,mat='wall')  # polygonal bay, right front bay
    for h0,h1 in [(1.1,3.4),(4.6,7.1)]:
        s.win(((14.55,-6.85),(14.55,-5.35)),0.5,1.05,h0,h1)
        s.win(((13.9,-7.6),(14.55,-6.85)),0.5,0.62,h0,h1); s.win(((14.55,-5.35),(13.9,-4.6)),0.5,0.62,h0,h1)
    s.prism([(12.85,-7.35),(13.8,-7.35),(14.3,-6.75),(14.3,-5.45),(13.8,-4.85),(12.85,-4.85)],7.2,7.95,mat='roof',cap='roof')
    for lvl in (0,3.4):
        s.box(-20.0,-4.0,-12.4,-10.5,lvl+3.1,lvl+3.4,mat='roof')
        for u in (-19.6,-14.0,-8.4,-4.4): s.column(u,-12.15,lvl,lvl+3.1,r=0.11)
    # stage-3 materials/refinement
    for u,v in [(8.0,-2.0),(-12.0,-5.2)]: s.chimney(u,v,9.8,11.6,w=0.8,mat='roof')
    s.band(3.5,12.6,-9.0,4.8,7.15,7.6,mat='trim',off=0.12)
    s.brackets(((12.6,-9.0),(12.6,4.8)),7.1,n=10)
    s.win(((12.6,-9.0),(12.6,4.8)),0.82,1.1,8.0,9.6,'arch')

    # stage-5 fix: wraparound hip porch, polygonal bay (above), cross gable, round-head gable windows
    s.box(12.6,14.95,-9.2,6.9,0,0.35,mat='trim')  # wraparound porch deck, front + side return
    s.box(3.5,14.95,4.8,6.9,0,0.35,mat='trim')
    s.roof_hip(12.6,14.95,-9.2,6.9,3.3,4.2,1.05,over=0.25)
    s.roof_hip(3.5,14.95,4.8,6.9,3.3,4.2,0.95,over=0.25)
    s.box(14.55,14.95,-9.2,6.9,0.35,1.1,mat='wall'); s.box(3.5,14.95,6.5,6.9,0.35,1.1,mat='wall')  # shingled aprons
    s.box(14.55,14.95,-9.2,6.9,2.9,3.3,mat='trim'); s.box(3.5,14.95,6.5,6.9,2.9,3.3,mat='trim')
    for v in (-8.6,-5.9,-3.2,-0.5,2.2,4.9,6.5): s.column(14.72,v,0.35,3.3,r=0.12)  # Tuscan colonnettes
    for u in (4.2,6.9,9.6,12.3): s.column(u,6.68,0.35,3.3,r=0.12)
    s.box(8.6,12.6,0.6,4.8,7.6,8.9,mat='wall')  # cross gable, north side
    s.roof_gable(8.6,12.6,0.6,4.8,8.9,10.35,axis='u')
    s.win(((12.6,0.6),(12.6,4.8)),0.5,1.1,7.95,9.55,'arch')  # round-headed cross-gable window
    s.win(((12.6,-9.0),(12.6,4.8)),0.18,1.1,8.0,9.6,'arch')  # paired round-head gable window
    s.brackets(((3.5,4.8),(12.6,4.8)),7.1,n=8); s.brackets(((12.6,-9.0),(3.5,-9.0)),7.1,n=8)  # paired eave brackets
    for lvl in (0,3.4):  # rear-wing double-decker porch decks/rails
        s.box(-20.15,-3.85,-12.55,-10.5,lvl,lvl+0.3,mat='trim')
        s.rail(((-20.0,-12.4),(-4.0,-12.4)),lvl+0.42,lvl+1.25,n=17)
    panel(((-9.1,12.8),(3.5,12.8)),0.5,3.2,0.25,3.2,mat='roof',off=0.12)  # garage-zone door, north mass
    s.band(3.5,12.6,-9.0,4.8,0,0.65,mat='roof',off=0.08)  # brick foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/ridge 11.0m; Overture height 8.8m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
