#!/usr/bin/env python3
"""New Avenue Hotel (74000354), St. Johnsbury, Caledonia County, VT.
Evidence: 4-story brick hotel (1896-97), L-shaped plan fronting Railroad St and Eastern Ave, modified Richardson Romanesque district row: denticulated/arcaded cornices, stone lintels/sills (nomination description).
Evidence: Main entrance through semi-cylindrical tower c.30ft diameter recessed at SE corner (tower 5th story + conical roof removed 1950s, now flat at main roof line).
Evidence: Upper windows in bays of four between plain brick pilasters, continuous stone sills/lintels, recessed spandrel panels, arcaded 4th story, recessed oriel in central Railroad St bay; storefronts at grade.
Match: assumptive-nearest (3.2m, commercial class; no name on footprint) — footprint is a 17.0x15.1m rectangle, only part of documented L-plan. Chosen dc768641-9bea-4ff0-91d0-4c113efe5088 score 36.8 dist 3.2m.
Footprint problem: partial footprint: rectangle covers main block/tower corner only; west annex/L arm not in chosen footprint, tower modelled at SE corner of rectangle
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 80.2 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="74000354"; NAME='New Avenue Hotel'; GERS="dc768641-9bea-4ff0-91d0-4c113efe5088"
ANG=80.2; EAVE=12.8; TOTAL=13.4
WALL=[0.58, 0.31, 0.23]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.82, 0.78, 0.7]; TEXTURE="brick"
ANCHOR=(-72.0163661, 44.416951925)
FOOTPRINTS=[
 {'gersId': 'dc768641-9bea-4ff0-91d0-4c113efe5088', 'version': 1, 'outline': [[-72.0162543, 44.4170162], [-72.0164417, 44.417039], [-72.0164779, 44.4168877], [-72.0162905, 44.4168648], [-72.0162543, 44.4170162]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d7ba794f0a0152c07b736ec9603546409af27c610d0152c00a14b18861354640d56652f90d0152c065cd7e935c354640122f4fe70a0152c0426d65d35b354640d7ba794f0a0152c07b736ec960354640",-72.0163661,44.416951925)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(seg,t,w,h0,h1,kind,mat=mat)
    def P(seg,t,w,h0,h1,mat="trim",off=0.1):
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
    def SH(seg,ts,w,h0,h1,mat="accent"):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5; d=(w/2+0.24)/L
        for t in ts:
            P(seg,t-d,0.42,h0,h1,mat=mat,off=0.09); P(seg,t+d,0.42,h0,h1,mat=mat,off=0.09)
    def P3(p):
        q=s.T(p[0],p[1]); return [q[0],p[2],-q[1]]
    def TRI(pts,mat="trim"): s.B.g.triangle(mat,*[P3(p) for p in pts])
    def QUAD(pts,mat="roof"): s.B.g.quad(mat,*[P3(p) for p in pts])
    # stage-5: L-plan west annex, glazed entrance tower, bays of four, arcaded 4th, projecting oriel
    s.walls(-8.5,8.5,-7.6,7.6,0,12.8); s.box(-8.5,8.5,-7.6,7.6,12.8,13.4,mat='roof')
    s.walls(-23.5,-8.5,-7.6,1.0,0,12.8); s.box(-23.5,-8.5,-7.6,1.0,12.8,13.4,mat='roof')  # west annex arm
    def bay4(seg,centres):
        L=((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5
        for c in centres:
            for d in (-1.35,-0.45,0.45,1.35):
                t=c+d/L
                s.win(seg,t,0.72,4.6,7.0,mat='roof'); s.win(seg,t,0.72,8.2,10.6,mat='roof')
                s.win(seg,t,0.68,11.15,12.55,'arch',mat='roof')          # arcaded fourth story
            for h in (4.32,7.05,7.92,10.65):
                P(seg,c,3.9,h,h+0.3,mat='accent',off=0.1)                # stone sills/lintels, spandrels
        for c in centres:
            P(seg,c-2.35/L,0.62,3.9,12.8,mat='wall',off=0.09)            # brick pilasters
        P(seg,centres[-1]+2.35/L,0.62,3.9,12.8,mat='wall',off=0.09)
    south=((-23.5,-7.6),(4.2,-7.6))   # Eastern Ave facade (annex + main, tower at east end)
    bay4(south,[0.13,0.38,0.63,0.88])
    east=((8.5,-3.4),(8.5,7.6))       # Railroad St facade north of tower
    bay4(east,[0.28,0.74])
    for seg,ts in [(((8.5,7.6),(-8.5,7.6)),[0.16,0.38,0.62,0.84]),
                   (((-8.5,7.6),(-8.5,1.0)),[0.3,0.7]),
                   (((-8.5,1.0),(-23.5,1.0)),[0.16,0.38,0.62,0.84]),
                   (((-23.5,1.0),(-23.5,-7.6)),[0.3,0.7])]:
        for h0,h1 in [(4.6,7.0),(8.2,10.6)]: W(seg,ts,0.85,h0,h1,mat='roof')
        W(seg,ts,0.8,11.15,12.55,'arch',mat='roof')
    for t in (0.1,0.32,0.54,0.76): s.win(south,t,2.6,0.5,3.4,mat='roof')  # storefronts
    for t in (0.25,0.6): s.win(east,t,2.4,0.5,3.4,mat='roof')
    # semi-cylindrical entrance tower, SE corner: entrance, plate glass, paired windows, flat cap
    s.cyl(7.2,-6.2,2.6,0,12.8,mat='wall',seg=18)
    s.cyl(7.2,-6.2,2.82,12.55,13.05,mat='accent',seg=18)
    import math as _m
    for a in (-115,-80,-45,-10,25):
        dx,dy=_m.cos(_m.radians(a)),_m.sin(_m.radians(a)); cx,cy=7.2+2.52*dx,-6.2+2.52*dy
        seg=((cx-0.62*dy,cy+0.62*dx),(cx+0.62*dy,cy-0.62*dx))
        if a==-45: s.win(seg,0.5,1.25,0.2,3.3,'arch',mat='roof')          # main entrance
        else: s.win(seg,0.5,1.15,0.5,3.35,mat='roof')                    # plate glass
        for h0,h1 in [(4.6,7.0),(8.2,10.6)]:
            s.win(seg,0.32,0.55,h0,h1,mat='roof'); s.win(seg,0.68,0.55,h0,h1,mat='roof')
        s.win(seg,0.5,0.7,11.15,12.55,'arch',mat='roof')
    for a in (-97,-62,-27,8):
        dx,dy=_m.cos(_m.radians(a)),_m.sin(_m.radians(a))
        s.column(7.2+2.68*dx,-6.2+2.68*dy,0,3.6,r=0.13,mat='accent')     # cast-iron pilasters
    # recessed oriel, central Railroad St bay: projecting glazed bay on corbels
    s.box(8.5,9.35,-1.9,1.9,4.35,10.85,mat='wall')
    for h0,h1 in [(4.7,7.0),(8.3,10.55)]:
        W(((9.35,-1.9),(9.35,1.9)),[0.25,0.5,0.75],0.8,h0,h1,mat='roof')
        s.win(((8.5,-1.9),(9.35,-1.9)),0.5,0.65,h0,h1,mat='roof')
        s.win(((9.35,1.9),(8.5,1.9)),0.5,0.65,h0,h1,mat='roof')
    s.box(8.45,9.5,-2.05,2.05,10.85,11.15,mat='accent')
    for v in (-1.5,-0.5,0.5,1.5): s.box(8.5,9.25,v-0.16,v+0.16,3.85,4.35,mat='accent')
    for h in (3.7,7.3,10.9):
        s.band(-8.5,8.5,-7.6,7.6,h,h+0.35,mat='trim',off=0.09)
        s.band(-23.5,-8.5,-7.6,1.0,h,h+0.35,mat='trim',off=0.09)
    s.band(-8.5,8.5,-7.6,7.6,12.8,13.35,mat='accent',off=0.16)
    s.band(-23.5,-8.5,-7.6,1.0,12.8,13.35,mat='accent',off=0.16)
    s.brackets(((-23.5,-7.6),(4.2,-7.6)),12.7,n=22); s.brackets(((8.5,-3.4),(8.5,7.6)),12.7,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.8m from 4 stories; Overture height 9.4m under-reads.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
