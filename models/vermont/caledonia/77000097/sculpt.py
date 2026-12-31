#!/usr/bin/env python3
"""Stannard Schoolhouse (77000097), Stannard, Caledonia County, VT.
Evidence: Wood-frame 2-story gable-roofed vernacular Greek Revival schoolhouse on granite foundation; south front three bays, 6/6 windows, projecting cornice, Doric corner pilasters painted green against white clapboards (nomination description).
Evidence: Box cornice in gable with overlapping-board entablature simulation, five-point star and 'Stannard' sign between stars; granite steps to double doors.
Evidence: Later additions: woodshed west, rear ell c.1910, east 3-part window bank. Town hall since school closing 1964. Photos show front and additions.
Match: reassigned-confident: chosen named 'Stannard Town Office' 86640e60 (schoolhouse became town hall; nomination itself calls it Town Hall); nearer unnamed dc7780f8 rejected. NRHP point 53.3m from chosen. Chosen 86640e60-d66c-4357-8d2b-237b11cfc84a score 13.8 dist 53.3m.
Footprint problem: footprint merges main block + rear ell/woodshed additions; both modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 16.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement
(judged HELD, stage-4 gate), stage-5 fix of the judge's largest discrepancy
(candidate; awaiting independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="77000097"; NAME='Stannard Schoolhouse'; GERS="86640e60-d66c-4357-8d2b-237b11cfc84a"
ANG=16.0; EAVE=6.2; TOTAL=9.4
WALL=[0.92, 0.9, 0.85]; ROOF=[0.34, 0.33, 0.32]; ACCENT=[0.22, 0.38, 0.28]; TEXTURE="clapboard"
ANCHOR=(-72.21307841666668, 44.54277975)
FOOTPRINTS=[
 {'gersId': '86640e60-d66c-4357-8d2b-237b11cfc84a', 'version': 2, 'outline': [[-72.2130046, 44.5428569], [-72.2132169, 44.5428131], [-72.2131946, 44.5427516], [-72.2130573, 44.5427779], [-72.21304, 44.5427312], [-72.2129571, 44.5427478], [-72.2130046, 44.5428569]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000072b90bdea10d52c037f4bb557c454640171d7f58a50d52c0912b50e67a454640c3abf6faa40d52c004ed69e27845464024eb15bba20d52c0ebbe08bf794546405a2f8672a20d52c06942493778454640ddfcd016a10d52c0ec7c89c27845464072b90bdea10d52c037f4bb557c454640",-72.21307841666668,44.54277975)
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
    # stage-5: narrow green pilasters, star+sign, east window bank+stair, small ell/woodshed
    s.walls(-9.7,1.6,-0.7,6.6,0,6.2); s.roof_gable(-9.7,1.6,-0.7,6.6,6.2,9.4,axis='u')
    s.walls(-7.2,-1.2,6.6,10.6,0,3.4); s.roof_gable(-7.2,-1.2,6.6,10.6,3.4,5.4,axis='v')   # small rear ell
    s.walls(-12.6,-9.7,0.2,5.2,0,2.9); s.roof_shed_u(-12.6,-9.7,0.2,5.2,2.9,3.7)           # woodshed west
    front=((-9.7,-0.7),(1.6,-0.7)); rear=((1.6,6.6),(-9.7,6.6))
    W(front,[0.167,0.833],1.0,1.1,3.1); W(front,[0.167,0.5,0.833],1.0,4.0,5.9)
    s.win(front,0.5,1.7,0.2,2.9,'door')                              # double doors
    W(rear,[0.25,0.75],1.0,1.1,3.1); W(rear,[0.167,0.5,0.833],1.0,4.0,5.9)
    W(((-9.7,6.6),(-9.7,-0.7)),[0.3,0.7],1.0,1.1,3.1); W(((-9.7,6.6),(-9.7,-0.7)),[0.3,0.7],1.0,4.0,5.9)
    east=((1.6,-0.7),(1.6,6.6))
    W(east,[0.36,0.5,0.64],0.78,1.0,3.3)                             # east three-part window bank
    P(east,0.5,3.1,3.35,3.62,mat='trim')
    W(east,[0.28,0.72],0.95,4.0,5.9)
    s.win(east,0.86,1.05,3.3,5.5,'door')                             # upper door to external stair
    for i in range(7):                                               # external stair along east face
        s.box(1.65,2.75,5.9-i*0.62,6.45-i*0.62,3.25-i*0.47,3.42-i*0.47,mat='trim')
    QUAD([(2.72,6.5,4.35),(2.72,2.2,1.15),(2.72,2.2,1.0),(2.72,6.5,4.2)],mat='accent')
    for u in (-9.7,1.6):  # narrow green Doric corner pilasters, front corners only
        s.box(u-0.27,u+0.27,-1.02,-0.62,0,6.2,mat='accent')
        s.box(u-0.4,u+0.4,-1.1,-0.58,5.75,6.2,mat='accent')
        s.box(u-0.38,u+0.38,-1.08,-0.6,0,0.45,mat='accent')
    s.band(-9.7,1.6,-0.7,6.6,5.8,6.2,mat='trim',off=0.1)
    # five-point star + sign board in gable entablature (lettering not modelled)
    import math as _m
    star=[]
    for i in range(10):
        r=0.62 if i%2==0 else 0.26; a=_m.pi/2+i*_m.pi/5
        star.append((0.5*r*_m.cos(a)*2,7.55+r*_m.sin(a)))
    s.B.poly(s.T(-9.7,-0.7),s.T(1.6,-0.7),0.5,1.24,star,'accent',0.1)
    P(front,0.5,3.4,6.35,6.95,mat='trim',off=0.1)                    # 'Stannard' sign board
    P(front,0.5,3.05,6.45,6.85,mat='accent',off=0.12)
    s.steps(front,0.5,w=2.6,top=0.55,n=3)                            # granite steps
    W(((-7.2,10.6),(-1.2,10.6)),[0.3,0.7],0.9,1.0,2.6)
    s.win(((-1.2,6.6),(-1.2,10.6)),0.5,1.05,0.2,2.6,'door')
    s.win(((-12.6,0.2),(-12.6,5.2)),0.5,1.5,0.15,2.5,'door')
    s.chimney(-4.0,3.0,8.4,10.2,w=0.8,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.4m from 2 stories; Overture height null.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
