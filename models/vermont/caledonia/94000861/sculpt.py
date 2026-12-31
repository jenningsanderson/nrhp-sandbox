#!/usr/bin/env python3
"""Shearer and Corser Double House (94000861), St. Johnsbury, Caledonia County, VT.
Evidence: Large Italianate 6x2-bay 2-story hipped-roof double house, double-decker Colonial Revival front porch, rear ell, entablature with paired scrolled brackets and pyramidal dentils (Section 7).
Evidence: Centred paired entrances with sidelights sharing moulded lintel; brick foundation, asbestos siding, asphalt roof, twin interior chimneys; 2/2 sash with moulded cornices/labels.
Evidence: Porch c.1910: four bays, shed roof with shallow centre pediment, Tuscan colonnettes, clapboard aprons. Footprint includes rear ell.
Match: confident (point-in-footprint, score 90). Chosen 1045a19f-8e54-4a29-867a-b9e614d0824e score 90.0 dist 0.0m.
Footprint problem: footprint merges main block + rear ell; both modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -20.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="94000861"; NAME='Shearer and Corser Double House'; GERS="1045a19f-8e54-4a29-867a-b9e614d0824e"
ANG=-20.5; EAVE=7.2; TOTAL=10.6
WALL=[0.88, 0.87, 0.82]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.020051025, 44.42387454166666)
FOOTPRINTS=[
 {'gersId': '1045a19f-8e54-4a29-867a-b9e614d0824e', 'version': 1, 'outline': [[-72.0198386, 44.4238711], [-72.0199898, 44.4239118], [-72.0199764, 44.4239373], [-72.0200928, 44.4239686], [-72.0201062, 44.4239432], [-72.0201265, 44.4239486], [-72.0201753, 44.4238561], [-72.0201551, 44.4238506], [-72.020171, 44.4238203], [-72.0200546, 44.423789], [-72.0200386, 44.4238193], [-72.0198874, 44.4237786], [-72.0198386, 44.4238711]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000b38c1e09450152c01a1c8068413646403b504c83470152c0bab1eabd42364640472c184b470152c0fb86d39343364640a5b84f33490152c0f5c3639a4436464099dc836b490152c048ae51c5433646401cd2a8c0490152c0ae179ef243364640f86b578d4a0152c0e5daabea403646403fd69d384a0152c0ebb188bc40364640f8544e7b4a0152c0c2f05bbe3f36464099c81693480152c0c8b3cbb73e36464017eafa4f480152c0f174f8b53f3646408f26cdd5450152c051df8d603e364640b38c1e09450152c01a1c806841364640",-72.020051025,44.42387454166666)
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
    s.walls(-8.5,16.0,-5.4,5.6,0,7.2)
    s.roof_hip(-8.5,16.0,-5.4,5.6,7.2,10.6,3.5)
    s.walls(-6.8,3.1,-9.0,-5.4,0,5.4)
    s.roof_gable(-6.8,3.1,-9.0,-5.4,5.4,7.8,axis='u')
    # stage-2 identity/openings
    W(((-8.5,-5.4),(16.0,-5.4)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.1,3.4)
    W(((16.0,5.6),(-8.5,5.6)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.1,3.4)
    W(((-8.5,5.6),(-8.5,-5.4)),[0.25, 0.75],1.05,1.1,3.4)
    W(((16.0,-5.4),(16.0,5.6)),[0.25, 0.75],1.05,1.1,3.4)
    W(((-8.5,-5.4),(16.0,-5.4)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,4.5,6.8)
    W(((16.0,5.6),(-8.5,5.6)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,4.5,6.8)
    W(((-8.5,5.6),(-8.5,-5.4)),[0.25, 0.75],1.05,4.5,6.8)
    W(((16.0,-5.4),(16.0,5.6)),[0.25, 0.75],1.05,4.5,6.8)
    W(((-6.8,-9.0),(3.1,-9.0)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((3.1,-5.4),(-6.8,-5.4)),[0.167, 0.5, 0.833],1.05,1.0,2.9)
    W(((-6.8,-5.4),(-6.8,-9.0)),[0.5],1.05,1.0,2.9)
    W(((3.1,-9.0),(3.1,-5.4)),[0.5],1.05,1.0,2.9)
    W(((-6.8,-9.0),(3.1,-9.0)),[0.167, 0.5, 0.833],1.05,3.9,5.1)
    W(((3.1,-5.4),(-6.8,-5.4)),[0.167, 0.5, 0.833],1.05,3.9,5.1)
    W(((-6.8,-5.4),(-6.8,-9.0)),[0.5],1.05,3.9,5.1)
    W(((3.1,-9.0),(3.1,-5.4)),[0.5],1.05,3.9,5.1)
    s.win(((16.0,5.6),(-8.5,5.6)),0.5,1.25,0.25,2.85,'door')
    for lvl in (0,3.5):  # double-decker porch centred on paired entrances (u=3.75)
        s.box(-2.25,9.75,5.6,7.9,lvl,lvl+0.32,mat='trim')
        s.box(-2.25,9.75,7.45,7.9,lvl+0.32,lvl+1.05,mat='wall')  # clapboard apron
        s.box(-2.25,9.75,7.5,7.9,lvl+2.82,lvl+3.2,mat='trim')  # entablature
        for u in (-1.85,0.65,3.15,4.35,6.85,9.35): s.column(u,7.68,lvl+0.32,lvl+3.2,r=0.11)  # Tuscan colonnettes, 4 bays
        s.rail(((-2.25,7.9),(9.75,7.9)),lvl+1.05,lvl+1.35,n=17)
    s.roof_shed_v(-2.25,9.75,5.6,7.9,7.55,6.7)  # shed porch roof
    s.pyramid(3.75,6.75,2.1,1.35,6.95,8.05)  # shallow centre pediment
    for t in (0.44,0.56): s.win(((-8.5,5.6),(16.0,5.6)),t,1.1,0.3,3.0,'door')
    # stage-3 materials/refinement
    for u in (-4.0,8.0): s.chimney(u,0.1,9.6,11.4,w=0.8,mat='roof')  # twin interior chimneys
    s.band(-8.5,16.0,-5.4,5.6,6.75,7.2,mat='trim',off=0.12)
    s.brackets(((-8.5,5.6),(16.0,5.6)),6.7,n=18)

    # stage-5 fix: centred double-decker porch (above), paired entrances, bracket entablature, rear ell
    front=((-8.5,5.6),(16.0,5.6))
    for t in (0.44,0.56):  # sidelights flanking paired centred entrances
        for d in (-0.85,0.85): panel(front,t+d/24.5,0.42,0.45,2.85,mat='accent',off=0.11)
    panel(front,0.5,4.6,3.05,3.38,mat='trim',off=0.12)  # shared moulded lintel
    s.brackets(((16.0,5.6),(-8.5,5.6)),6.7,n=18); s.brackets(((-8.5,-5.4),(16.0,-5.4)),6.7,n=18)  # paired brackets
    for i in range(24): panel(front,(i+0.5)/24,0.34,6.42,6.72,mat='trim',off=0.11)  # pyramidal dentils
    s.band(-6.8,3.1,-9.0,-5.4,4.95,5.4,mat='trim',off=0.1)  # rear ell entablature
    s.band(-8.5,16.0,-5.4,5.6,0,0.65,mat='roof',off=0.08)  # brick foundation
    for t in (0.083,0.25,0.75,0.917):
        for h0,h1 in [(1.1,3.4),(4.5,6.8)]: panel(front,t,1.35,h0-0.14,h0+0.02,mat='trim',off=0.11)  # moulded window labels/sills
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2m/hip ridge 10.6m; Overture height 11.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
