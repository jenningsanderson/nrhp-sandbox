#!/usr/bin/env python3
"""Sloat-Horn-Rossell House (415 Fairfax St., Berkeley Springs).
Evidence: 1879 Second Empire, board-and-batten siding, L-shaped square main block with smaller kitchen/servant extension, front basement with wide stairs to full-width front porch (standing-seam metal roof, columns with scroll brackets, ashlar-scored skirt), second story in patterned-shingle concave mansard with round-headed dormers (four north side, two paneled brick chimneys between), flatly sloped hip above with balustraded widow's walk, first-floor 2/2 sash with scrolled hoods and louvered shutters, dormer double casements, pilaster corner boards/entablature, main double-door entrance SW corner. Section 7 + Photos viewed (mansard dormers, porch, chimneys).
MATCH: Top candidate score 34.5, dist 5.5 m, 132.4 m2 at NRHP/Wikipedia point kept; exact-name candidate score 25.0 is ~210 m SE, likely misnamed other building, NOT reassigned. Footprint may be main block only, extension/porch partial. Flagged partial.
Frame u at -26 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Gaps/inference labelled in README. Stage 5 fix: two-tier concave mansard with patterned-shingle bands, paired chimneys between the four front dormers, round-headed dormers, shutters/hoods, extension/porch trimmed; footprint remains main-block-only (partial). Stage 6 fix: pyramid dormer caps replaced with round barrel heads (segmented half-cylinder caps with trim arch slice at the outer face, front/side/extension), extra patterned-shingle courses on the mansard, extension trimmed 9.2->8.4 m and porch edge 7.0->6.25 m toward the main-block footprint (columns/rail/fascia/steps moved in); footprint remains main-block-only, partial."""
import math, sys
from pathlib import Path
REF="84003643"; NAME='Sloat-Horn-Rossell House'; GERS="06f82ef9-9e68-4ea8-9a04-203e1a68eded"
ANG=-26; EAVE=4.4; TOTAL=10.0
WALL=[0.84, 0.8, 0.7, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="board-batten"
ANCHOR=(-78.225860775, 39.62730515)
FOOTPRINTS=[
 {'gersId': '06f82ef9-9e68-4ea8-9a04-203e1a68eded', 'version': 2, 'outline': [[-78.2258909, 39.6273748], [-78.2259529, 39.6272864], [-78.2258307, 39.6272355], [-78.2257686, 39.6273239], [-78.2258909, 39.6273748]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b2fd1aff748e53c0d22a44d14dd04340edfb2603768e53c0e09cb6eb4ad04340b3bb9b02748e53c0f2b1bb4049d04340ad5d24fe728e53c0e53f49264cd04340b2fd1aff748e53c0d22a44d14dd04340",-78.225860775,39.62730515)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-6.3,6.3,-5.3,6.25,0,1.0,mat='trim')
    s.box(6,8.55,-5.3,0.15,0,1.0,mat='trim')
    s.walls(-6,6,-5,5,1.0,4.4)
    # concave mansard: stacked frustum rings, steep at eave, shallower above
    def mansard(rings):
        for (u0,u1,v0,v1,h0),(a0,a1,b0,b1,h1) in zip(rings,rings[1:]):
            for p,q,r,w in [((u0,v1),(u1,v1),(a1,b1),(a0,b1)),((u1,v0),(u0,v0),(a0,b0),(a1,b0)),
                            ((u1,v1),(u1,v0),(a1,b0),(a1,b1)),((u0,v0),(u0,v1),(a0,b1),(a0,b0))]:
                s.B.roof_quad('roof',(s.T(*p),h0),(s.T(*q),h0),(s.T(*r),h1),(s.T(*w),h1))
    mansard([(-6.15,6.15,-5.15,5.15,4.4),(-5.55,5.55,-4.55,4.55,5.5),
             (-4.75,4.75,-3.75,3.75,6.6),(-3.9,3.9,-2.9,2.9,7.6)])
    s.roof_hip(-3.9,3.9,-2.9,2.9,7.6,9.3,inset=2.3,over=0.2)
    s.walls(6,8.4,-5,0,1.0,4.2)
    mansard([(5.9,8.5,-5.1,0.1,4.2),(6.3,8.0,-4.55,-0.45,5.6),(6.8,7.55,-4.05,-0.95,6.9)])
    s.box(-6,6,5,6.25,1.0,1.45,mat='trim')
    s.roof_shed_v(-6.25,6.25,4.8,6.5,4.15,3.6,over=0.12,mat='roof')


    W(((-6,5),(6,5)),[0.16,0.38,0.62,0.84],1.0,1.7,4.0)
    W(((-6,5),(6,5)),[0.5],1.5,1.45,4.0,'door')
    for seg in [((-6,-5),(-6,5)),((8.4,-5),(8.4,0)),((-6,-5),(8.4,-5))]:
        W(seg,[0.28,0.72],1.0,1.7,4.0)
    W(((6,0),(8.4,0)),[0.5],1.0,1.7,4.0)
    # mansard dormers, front and sides, with round barrel heads (not pyramids):
    # segmented half-cylinder cap + trim arch slice at the outer face
    def barrel(cu,cv,axis,r,a0,a1,spring,mat='roof'):
        pts=[]
        for i in range(11):
            ang=math.pi*i/10; c=r*math.cos(ang); h=spring+r*math.sin(ang)
            pts.append(((cu+c,a0,h),(cu+c,a1,h)) if axis=='v' else ((a0,cv+c,h),(a1,cv+c,h)))
        for (p0,p1),(q0,q1) in zip(pts,pts[1:]):
            s.B.roof_quad(mat,(s.T(p0[0],p0[1]),p0[2]),(s.T(q0[0],q0[1]),q0[2]),
                          (s.T(q1[0],q1[1]),q1[2]),(s.T(p1[0],p1[1]),p1[2]))
        # semicircular cap at the outer end (a1 for 'v', a0 for 'u')
        outer=[p1 if axis=='v' else p0 for p0,p1 in pts]
        cen=(cu,a1,spring) if axis=='v' else (a0,cv,spring)
        def G(p):
            x,y=s.T(p[0],p[1]); return [x,p[2],-y]
        for p,q in zip(outer,outer[1:]):
            s.B.g.triangle(mat,G(cen),G(p),G(q))
    for u in (-4.2,-1.4,1.4,4.2):
        s.box(u-0.55,u+0.55,4.15,5.3,4.9,6.9,mat='wall')
        barrel(u,4.72,'v',0.68,4.05,5.42,6.82)
        barrel(u,4.72,'v',0.73,5.28,5.44,6.82,mat='trim')
        W(((u-0.55,5.3),(u+0.55,5.3)),[0.5],0.68,5.25,6.65,'arch')
    for v in (-3.2,0,3.2):
        s.box(-6.3,-5.15,v-0.55,v+0.55,4.9,6.9,mat='wall')
        barrel(-5.72,v,'u',0.68,-6.42,-5.05,6.82)
        barrel(-5.72,v,'u',0.73,-6.44,-6.28,6.82,mat='trim')
        W(((-6.3,v-0.55),(-6.3,v+0.55)),[0.5],0.68,5.25,6.65,'arch')
    s.box(6.65,7.75,-0.55,0.55,4.55,6.15,mat='wall')
    barrel(7.2,0,'v',0.68,-0.65,0.65,6.08)
    barrel(7.2,0,'v',0.73,0.52,0.67,6.08,mat='trim')
    W(((6.65,0.55),(7.75,0.55)),[0.5],0.65,4.85,5.95,'arch')


    s.band(-6,6,-5,5,4.05,4.4,mat='trim',off=0.09)
    # patterned-shingle courses following the concave mansard profile
    s.band(-5.85,5.85,-4.85,4.85,4.92,5.08,mat='accent',off=0.03)
    s.band(-5.55,5.55,-4.55,4.55,5.42,5.6,mat='trim',off=0.04)
    s.band(-4.75,4.75,-3.75,3.75,6.52,6.7,mat='accent',off=0.04)
    s.band(-5.15,5.15,-4.15,4.15,5.95,6.12,mat='accent',off=0.03)
    s.band(-4.3,4.3,-3.3,3.3,7.05,7.2,mat='trim',off=0.04)
    s.band(6.15,8.35,-4.85,-0.15,4.95,5.12,mat='accent',off=0.03)
    s.band(6.55,7.85,-4.3,-0.7,5.95,6.12,mat='trim',off=0.04)
    for u in (-4.8,-2.28,2.28,4.8):
        for du in (-0.72,0.72):
            s.box(u+du-0.2,u+du+0.2,5.0,5.14,1.7,4.0,mat='accent')
        s.box(u-0.72,u+0.72,4.96,5.18,4.0,4.28,mat='trim')
    s.box(-6.25,6.25,6.27,6.57,3.38,3.66,mat='trim')
    for u in range(-6,7,2): s.column(u,6.03,1.45,3.6,r=0.12)
    s.rail(((-5.9,6.11),(5.9,6.11)),1.45,2.32,n=24)
    s.brackets(((-6.1,6.32),(6.1,6.32)),3.38,n=16)
    # widow's walk balustrade
    for seg in [((-2.2,-1.6),(2.2,-1.6)),((2.2,-1.6),(2.2,1.6)),((2.2,1.6),(-2.2,1.6)),((-2.2,1.6),(-2.2,-1.6))]:
        s.rail(seg,9.05,9.85,n=8)
    # paired paneled chimneys between the four front/north dormers
    s.chimney(-2.8,4.3,6.4,9.9,w=0.72); s.chimney(2.8,4.3,6.4,9.9,w=0.72)
    s.steps(((-6,6.25),(6,6.25)),0.5,w=3.0,top=1.45,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4 m first story / total 10.0 m mansard+hip from photo proportion; Overture height 5.21 m not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
