#!/usr/bin/env python3
"""Benoit Apartment House--74 Pearl Street (94000378), St. Johnsbury, Caledonia County, VT.
Evidence: Southern Benoit house, 2.5-story eaves-front Queen Anne/Colonial Revival c.1894 with 2.5-story side wing, three apartments, brick foundation, clapboards, asphalt roof, interior ridge chimney (Section 7).
Evidence: 5-bay front, plain cornerboards, complete entablature with gable returns, 2/2 sash; Queen Anne gable wall dormer with lattice apex; Colonial Revival porch (Tuscan colonnettes, shingled half-wall) wraps north side and wing.
Evidence: Pair assignment: 74 is southern house; chosen 52dc7661 is southern of the named/point pair (NRHP point 0.4m). See 76 Pearl note.
Match: reassigned pair: chosen unnamed 52dc7661 (point 0.4m, southern); named 'Benoit Apartments' decc155d assigned to northern 76 Pearl. Top-score candidate for 74 was decc by name, rejected on north/south evidence. Chosen 52dc7661-2375-4b58-ae3b-86b380f4b752 score 39.6 dist 0.4m.
Footprint problem: pair identity assumptive: two similar houses + named footprint; north/south text + point used. Wing merged into rectangle
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 80.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="94000378"; NAME='Benoit Apartment House--74 Pearl Street'; GERS="52dc7661-2375-4b58-ae3b-86b380f4b752"
ANG=80.5; EAVE=7.4; TOTAL=10.4
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.0168118, 44.4197393)
FOOTPRINTS=[
 {'gersId': '52dc7661-2375-4b58-ae3b-86b380f4b752', 'version': 2, 'outline': [[-72.0168527, 44.4198242], [-72.0168889, 44.4196684], [-72.0167709, 44.4196544], [-72.0167347, 44.4198102], [-72.0168527, 44.4198242]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000005bd6581d140152c0e188a4ccbc354640964a2eb5140152c01395b2b1b735464091c140c6120152c0aecf413cb7354640564d6b2e120152c07cc33357bc3546405bd6581d140152c0e188a4ccbc354640",-72.0168118,44.4197393)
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
    s.walls(-8.7,8.7,-4.8,4.8,0,7.4)
    s.roof_gable(-8.7,8.7,-4.8,4.8,7.4,10.4,axis='u')
    # stage-2 identity/openings
    W(((-8.7,-4.8),(8.7,-4.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.3)
    W(((8.7,4.8),(-8.7,4.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.1,3.3)
    W(((-8.7,4.8),(-8.7,-4.8)),[0.167, 0.5, 0.833],1.05,1.1,3.3)
    W(((8.7,-4.8),(8.7,4.8)),[0.167, 0.5, 0.833],1.05,1.1,3.3)
    W(((-8.7,-4.8),(8.7,-4.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.8)
    W(((8.7,4.8),(-8.7,4.8)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.4,6.8)
    W(((-8.7,4.8),(-8.7,-4.8)),[0.167, 0.5, 0.833],1.05,4.4,6.8)
    W(((8.7,-4.8),(8.7,4.8)),[0.167, 0.5, 0.833],1.05,4.4,6.8)
    s.win(((8.7,-4.8),(8.7,4.8)),0.72,1.25,0.25,2.85,'door')
    s.box(8.7,10.7,-4.8,1.6,3.2,3.55,mat='roof')
    for v in (-4.4,-1.6,1.2): s.column(10.45,v,0,3.2,r=0.12)
    s.rail(((10.7,-4.8),(10.7,1.6)),0.4,1.25,n=10)
    s.dormer(0,4.2,'N',7.8,w=1.7,h=1.7,depth=1.7)
    # stage-3 materials/refinement
    s.chimney(-4.0,0,9.4,11.2,w=0.75,mat='roof')
    s.band(-8.7,8.7,-4.8,4.8,7.0,7.4,mat='trim',off=0.1)
    s.steps(((8.7,-4.8),(8.7,4.8)),0.72,w=1.9,top=0.45,n=3)

    # stage-5 fix: Colonial Revival wraparound porch, lattice gable dormer, relieved wing, 5-bay front
    s.box(8.7,10.85,-4.95,6.7,0,0.35,mat='trim')  # porch deck, front + north wrap
    s.box(-3.0,10.85,4.8,6.7,0,0.35,mat='trim')
    s.roof_hip(8.7,10.85,-4.95,6.7,3.2,4.05,1.0,over=0.25)
    s.roof_hip(-3.0,10.85,4.8,6.7,3.2,4.05,0.9,over=0.25)
    s.box(10.45,10.85,-4.95,6.7,2.78,3.2,mat='trim'); s.box(-3.0,10.85,6.3,6.7,2.78,3.2,mat='trim')  # entablatures
    s.box(10.35,10.7,-4.8,6.55,0.35,1.15,mat='wall')  # shingled half-wall, front
    s.box(-2.85,10.7,6.2,6.55,0.35,1.15,mat='wall')  # shingled half-wall, wrap
    for v in (-4.4,-2.2,0.0,2.2,4.4,6.2):
        s.column(10.55,v,0.35,3.2,r=0.11); s.column(10.55,v+0.42,0.35,3.2,r=0.09)  # Tuscan colonnette pairs
    for u in (-2.4,0.4,3.2,6.0,8.8): s.column(u,6.45,0.35,3.2,r=0.11)
    s.box(8.7,9.15,1.6,4.8,0,7.4,mat='wall')  # relieved 2.5-story side wing on front
    for h0,h1 in [(1.1,3.3),(4.4,6.8)]: s.win(((9.15,1.6),(9.15,4.8)),0.5,1.15,h0,h1)
    for d in (-0.55,0,0.55): panel(((-0.85,5.05),(0.85,5.05)),0.5+d/1.7,0.09,8.0,9.45,mat='trim',off=0.12)  # lattice dormer apex
    panel(((-0.85,5.05),(0.85,5.05)),0.5,1.7,8.68,8.8,mat='trim',off=0.12)
    s.cyl(0,4.9,0.07,9.55,10.25,mat='accent',seg=6)  # dormer finial
    for u in (-8.7,8.7):
        for v in (-4.8,4.8): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,7.0,mat='trim')  # cornerboards
    s.band(-8.7,8.7,-4.8,4.8,0,0.6,mat='roof',off=0.08)  # brick foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/ridge 10.4m (2.5 stories); Overture height 5.4m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
