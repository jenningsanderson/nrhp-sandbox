#!/usr/bin/env python3
"""Methodist-Episcopal Church (78000229), Stannard, Caledonia County, VT.
Evidence: 1.5-story post-and-beam clapboard church (1888), granite foundation, double-leaf panelled door under blind pointed arch in steep gable projection, flanked by tall 4/4 lancet windows with pointed drip mouldings (nomination description).
Evidence: Three-tier engaged tower at east end of facade: two tiers with truncated pyramidal imbricated-shingle roofs, belfry tier with paired louver openings, steep pyramidal shingle roof, blind gable dormers, weathervane.
Evidence: Sides three bays 4/4 pointed-arch windows; rear blank; originally red body/green roof, repainted white; standing-seam metal roof. Photos show tower and lancets.
Match: reassigned-confident: chosen named 'Stannard-Greensboro Bend Methodist Church' 6eabd950 (45.6m); nearer 'Stannard Town Office' candidate is the schoolhouse/town hall, rejected. Chosen 6eabd950-0a65-4181-a577-eba8928c0886 score 0.0 dist 45.6m.
Footprint problem: none: footprint 12.4x10.7m; engaged tower modelled at facade corner
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -78.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="78000229"; NAME='Methodist-Episcopal Church'; GERS="6eabd950-0a65-4181-a577-eba8928c0886"
ANG=-78.6; EAVE=4.8; TOTAL=17.3
WALL=[0.94, 0.93, 0.9]; ROOF=[0.34, 0.4, 0.36]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.21234465, 44.5424241)
FOOTPRINTS=[
 {'gersId': '6eabd950-0a65-4181-a577-eba8928c0886', 'version': 1, 'outline': [[-72.2122961, 44.5424886], [-72.2124268, 44.5424647], [-72.2123894, 44.5423609], [-72.2122663, 44.5423822], [-72.2122961, 44.5424886]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000060a46142960d52c0f6b9354470454640d0b29366980d52c002deb87b6f45464018c1b5c9970d52c08710fc146c454640bf2264c5950d52c05d77a9c76c45464060a46142960d52c0f6b9354470454640",-72.21234465,44.5424241)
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
    # stage-5: three-tier tower, lancets with drip mouldings, blank rear, no chimney
    s.walls(-6.2,6.1,-5.5,5.2,0,4.8); s.roof_gable(-6.2,6.1,-5.5,5.2,4.8,8.6,axis='u')
    s.box(-6.35,6.25,-5.65,5.35,0,0.5,mat='roof')  # granite foundation
    for seg in [((-6.2,-5.5),(6.1,-5.5)),((6.1,5.2),(-6.2,5.2))]:   # three-bay lancet sides
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.3,1.25,4.45,'gothic',mat='trim')           # drip moulding
            s.win(seg,t,1.02,1.35,4.35,'gothic')
    # rear blank: no openings
    front=((6.1,-5.5),(6.1,5.2))
    for t in (0.24,0.76):
        s.win(front,t,1.28,1.15,4.55,'gothic',mat='trim')
        s.win(front,t,1.0,1.25,4.45,'gothic')
    s.win(front,0.5,1.85,0.25,3.6,'gothic',mat='trim')               # blind pointed arch
    s.win(front,0.5,1.5,0.25,3.05,'door')                            # double-leaf door
    TRI([(6.28,-1.05,3.62),(6.28,1.05,3.62),(6.28,0,4.75)],mat='trim')  # steep gable projection
    # three-tier engaged tower at east end of facade
    s.box(3.4,6.4,2.6,5.6,0,5.9,mat='wall')
    W(((6.4,2.6),(6.4,5.6)),[0.5],0.9,1.4,4.2,'gothic')
    s.pyramid(4.9,4.1,1.72,1.72,5.9,7.15); s.box(3.95,5.85,3.15,5.05,7.0,7.3,mat='trim')  # truncated roof
    s.box(3.95,5.85,3.15,5.05,7.3,9.7,mat='wall')
    for seg in [((5.85,3.15),(5.85,5.05)),((3.95,5.05),(3.95,3.15)),
                ((3.95,3.15),(5.85,3.15)),((5.85,5.05),(3.95,5.05))]:
        s.win(seg,0.5,0.8,7.9,9.3,'gothic')
    s.pyramid(4.9,4.1,1.32,1.32,9.7,10.95); s.box(4.15,5.65,3.35,4.85,10.8,11.05,mat='trim')
    s.box(4.15,5.65,3.35,4.85,11.05,13.5,mat='wall')                 # belfry tier
    for seg in [((5.65,3.35),(5.65,4.85)),((4.15,4.85),(4.15,3.35)),
                ((4.15,3.35),(5.65,3.35)),((5.65,4.85),(4.15,4.85))]:
        for t in (0.32,0.68): s.win(seg,t,0.5,11.5,13.1,'arch')      # paired louver openings
    s.band(4.15,5.65,3.35,4.85,13.3,13.6,mat='trim',off=0.12)
    s.pyramid(4.9,4.1,1.12,1.12,13.6,16.9)                           # steep pyramidal shingle roof
    for a in (0,90,180,270):                                         # blind gable dormers
        import math as _m; dx,dy=_m.cos(_m.radians(a)),_m.sin(_m.radians(a))
        cx,cy=4.9+0.78*dx,4.1+0.78*dy
        TRI([(cx-0.42*dy,cy+0.42*dx,14.15),(cx+0.42*dy,cy-0.42*dx,14.15),(cx,cy,15.05)],mat='trim')
    s.column(4.9,4.1,16.85,17.3,r=0.05,mat='accent')                 # weathervane staff
    s.box(4.55,5.25,4.04,4.16,17.12,17.24,mat='accent')
    s.band(-6.2,6.1,-5.5,5.2,4.45,4.8,mat='trim',off=0.09)
    s.steps(front,0.5,w=2.1,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m/ridge 8.6m, tower to 15.5m; Overture height 10.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
