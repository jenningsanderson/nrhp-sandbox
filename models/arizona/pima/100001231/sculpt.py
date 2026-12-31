#!/usr/bin/env python3
"""Drexel House (100001231), 5535 N. Camino Real, Tucson.
Evidence: Joesler Regional Eclectic multi-level parapet-walled flat-roof crescent-plan house; hand-applied stucco, soft curved corners, protruding vigas, steel casements with carved lintels, SW raised porch on hewn beams/corbels, east deep post-and-beam porch between two wings, small rooftop sunroom, parapets stepping down from central core. Section 7 read; Photos PDF not digitized (stub), text-only.
MATCH: score 90.0 point-in-footprint, area 382.7m2, margin 65 over 102m2 neighbour; crescent wings shrunk centred in footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 30m at -80deg, v depth 18m; openings on modelled walls, panelized walls/roofs.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100001231"; NAME='Drexel House'; GERS="aa85825b-d263-4316-9080-05b31a526940"
ANG=-80; EAVE=4.6; TOTAL=7.0; W=30; D=18
WALL=[0.90, 0.83, 0.69, 1]; ROOF=[0.84, 0.78, 0.66, 1]; ACCENT=[0.07, 0.10, 0.12, 1]; TEXTURE="stucco"
ANCHOR=(-110.92765736,32.30676671)
FOOTPRINTS=[
 {'gersId': 'aa85825b-d263-4316-9080-05b31a526940', 'version': 2, 'outline': [[-110.9277069, 32.3069122], [-110.9277697, 32.3068993], [-110.9277386, 32.3067906], [-110.9277813, 32.3067818], [-110.9277651, 32.3067252], [-110.9276866, 32.3067412], [-110.9276503, 32.3066143], [-110.9276119, 32.3066222], [-110.9276201, 32.306635], [-110.9275869, 32.306642], [-110.9276008, 32.3066891], [-110.9275666, 32.3066963], [-110.9276108, 32.3068464], [-110.9275486, 32.3068958], [-110.9275854, 32.3069288], [-110.9276882, 32.3068471], [-110.9277069, 32.3069122]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000082f1c28c5fbb5bc028df22e64827404010ee299460bb5bc02855ec7948274040288fb81160bb5bc030dc14ea44274040c955d1c460bb5bc0070143a044274040b1b7de8060bb5bc0f66d77c542274040fffb9d375fbb5bc0fb2aaf4b43274040f9275d9f5ebb5bc0337e2b233f27404059784dfe5dbb5bc0219d70653f2740402f27b2205ebb5bc08c67d0d03f274040acec71955dbb5bc03eca880b4027404094efbecf5dbb5bc01445a396412740402af74c405dbb5bc0f02609d341274040a65ab0f95dbb5bc09a722abe46274040d69ccdf45cbb5bc0cf23905c48274040d04f278f5dbb5bc0ab19637149274040a6f8533e5fbb5bc0acaf09c44627404082f1c28c5fbb5bc028df22e648274040",-110.92765736,32.30676671)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def pwalls(s,u0,u1,v0,v1,h0,h1):
    nu=max(1,int(abs(u1-u0)/3.5)); nv=max(1,int(abs(v1-v0)/3.5))
    for i in range(nu):
        a=u0+(u1-u0)*i/nu; b=u0+(u1-u0)*(i+1)/nu
        s.seg((a,v1),(b,v1),h0,h1); s.seg((b,v0),(a,v0),h0,h1)
    for i in range(nv):
        a=v0+(v1-v0)*i/nv; b=v0+(v1-v0)*(i+1)/nv
        s.seg((u1,a),(u1,b),h0,h1); s.seg((u0,b),(u0,a),h0,h1)
def flat(s,u0,u1,v0,v1,h):
    n=max(1,int(abs(u1-u0)/3.0))
    for i in range(n):
        a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
        s.box(a,b,v0,v1,h-0.18,h,mat='roof')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.5,shed_v_step=1.4)
    # Stage 5 fix: crescent plan + soft curved corners legible (judge largest discrepancy).
    # Wings sweep toward +v, central core recessed on +v so east porch sits in crescent notch;
    # outer corners are multi-point arcs, not rectilinear slab corners. Flat roofs pale.
    def poly(pts,h):
        s.prism(pts,0,h,mat='wall',cap='roof')
        for i in range(len(pts)):  # parapet coping following the curve, panelized per facet
            s.seg(pts[i],pts[(i+1)%len(pts)],h-0.28,h,mat='trim',off=0.07)
    poly([(-12,-7),(-4,-7),(-4,3.5),(-8,5),(-12,7),(-14.3,6.2),(-15,3.5),(-15,-1),(-14.3,-5),(-13,-6.7)],3.8)   # west crescent wing
    poly([(5,-7),(12,-7),(13,-6.7),(14.3,-5),(15,-1),(15,3.5),(14.3,6.2),(12,7),(8,5),(5,3.5)],3.8)              # east crescent wing
    poly([(-3,-9),(4,-9),(5,-8),(5,3.5),(-4,3.5),(-4,-8)],4.6)                                                       # taller central core, curved SW/SE corners
    poly([(-2.2,-3),(2.2,-3),(2.5,-1),(2.5,2.6),(-2.5,2.6),(-2.5,-1)],6.6)                                            # rooftop sunroom (walls from roof plane approx.)
    s.box(-2.5,2.5,-3,2.6,4.6,4.75,mat='trim')
    # east deep post-and-beam porch in crescent notch, attached to core +v wall
    s.box(-3.5,3.5,3.5,6.4,3.15,3.4,mat='trim'); s.box(-3.5,3.5,3.5,6.4,0,0.35,mat='trim')
    for u in (-3.2,-1.1,1.1,3.2): s.column(u,6.1,0.35,3.15,0.17,mat='trim')
    s.win(((-3,3.5),(3,3.5)),0.5,1.9,0.35,2.95,'door')
    for t in (0.16,0.84): s.win(((-4,3.5),(5,3.5)),t,1.25,1.05,2.95)
    # SW raised porch on hewn posts, attached to core -v wall
    s.box(-3,3,-11.2,-9,3.1,3.35,mat='trim'); s.box(-3,3,-11.2,-9,0,0.4,mat='trim')
    for u in (-2.7,0,2.7): s.column(u,-10.9,0.4,3.1,0.16,mat='trim')
    s.steps(((3,-11.2),(-3,-11.2)),0.5,w=2.2,top=0.4,n=2)
    s.win(((3,-9),(-3,-9)),0.5,1.5,0.4,2.9,'door')
    # steel casements: regular rhythm on south wing walls + diagonal crescent faces, carved lintels
    for seg,ts in [(((-12,-7),(-4,-7)),(0.25,0.55,0.85)),(((5,-7),(12,-7)),(0.2,0.5,0.8)),
                   (((-12,7),(-8,5)),(0.5,)),(((8,5),(12,7)),(0.5,)),
                   (((-15,3.5),(-14.3,6.2)),(0.5,)),(((14.3,6.2),(15,3.5)),(0.5,))]:
        for t in ts: s.win(seg,t,1.2,1.05,2.9)
    for u in (-10,-7.5,7,9.5): s.box(u-0.75,u+0.75,-7.18,-7.0,2.92,3.12,mat='trim')  # carved lintels
    s.win(((-2.5,2.6),(2.5,2.6)),0.5,2.8,5.0,6.3); s.win(((2.5,-3),(-2.5,-3)),0.5,2.8,5.0,6.3)
    for u in (-11,-8.5,-6,6.5,9,11.5): s.box(u-0.09,u+0.09,-7.6,-7,3.25,3.43,mat='trim')  # protruding vigas
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.0m from nomination stories/dimensions and text proportion; Overture height 3.3519020080566406 not used as sole source.",photo_credit="NRHP nomination / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
