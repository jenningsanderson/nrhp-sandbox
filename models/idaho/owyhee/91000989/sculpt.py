#!/usr/bin/env python3
"""Noble Horse Barn (91000989), Reynolds Cr. 12 mi. SW of Murphy, Murphy.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Pre-1898 rectangular two-story braced-frame horse barn 75x65x40 ft, gable roof central block, symmetrical dropped shed-roof lean-tos each side, stone foundation, wood shingles, square cupola with gable roof at ridge center, barn-red shiplap white trim, double hay doors upper each gable end with hay track and flanking four-light windows parallel to roof, central track doors lower gable ends, lean-to doors/windows, six rectangular windows each side. Photo gable end viewed.
MATCH: Rejected nearer small ranch buildings (120.9 m2 at 31.8 m, 312.5 at 52.1 m): too small for 75x65 ft barn. Chosen 515.8 m2, 24.8x20.6 m at 71.5 m is only footprint matching barn proportions (453 m2 nominal); identity by size convergence, assumptive flagged. NRHP point offset in ranch complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.8m at 14deg, v depth 24.9m.
No procedural generator; explicit dimensions from evidence above.
Stage-6 fix: heights rescaled so TOTAL incl. cupola = 12.2 m (40 ft stated; ridge 10.6 m), cupola centred on ridge at plan centre, wall deepened to barn-red, glazing dark (roof) with white trim, red X-braced track doors, stone-grey foundation. Stage-5 fix (HELD round): lean-to shed roofs continuous into central wall under eave; cupola enlarged square/gabled/louvered at ridge; white X-braced hay doors with frame rails; four-light flank windows enlarged. Identity caps in README/JUDGE remain noted, not resolved by geometry."""
import math, sys
from pathlib import Path
REF="91000989"; NAME="Noble Horse Barn"; GERS="52e32da9-3f78-4412-ae78-a2a5a3c5e941"
ANG=14; EAVE=6.6; TOTAL=12.2; W=20.78; D=24.86
U0=-10.38; U1=10.40; V0=-12.45; V1=12.40
WALL=[0.48, 0.14, 0.1, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.93, 0.92, 0.88, 1]; TEXTURE="clapboard"
ANCHOR=(-116.753712500,43.217809750)
FOOTPRINTS=[
 {'gersId': '52e32da9-3f78-4412-ae78-a2a5a3c5e941', 'version': 2, 'outline': [[-116.7538, 43.217679], [-116.753552, 43.217723], [-116.753625, 43.217941], [-116.753873, 43.217896], [-116.7538, 43.217679]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000063ee5a423e305dc05303cde7dc9b454077f52a323a305dc0234be658de9b4540ac1c5a643b305dc091ba9d7de59b454098158a743f305dc0f1f62004e49b454063ee5a423e305dc05303cde7dc9b4540",-116.753712500,43.217809750)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    def pseg(a,b,h0,h1,mat='wall',off=0.0):  # panelized wall segment (~2.8 m panels, renderer sorting)
        n=max(1,int(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5/2.8))
        for i in range(n): s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat,off)
    def pwalls(u0,u1,v0,v1,h0,h1,mat='wall'):
        for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))): pseg(a,b,h0,h1,mat)
    def quad(mat,a,b,c,d): s.B.g.quad(mat,P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),P(s.T(c[0],c[1]),c[2]),P(s.T(d[0],d[1]),d[2]))
    def xbrace(v,u0,u1,h0,h1):
        # white X on a gable-end door plane (accent is white trim on this barn)
        for (a,b) in (((u0,h0),(u1,h1)),((u0,h1),(u1,h0))):
            du,dh=b[0]-a[0],b[1]-a[1]; L=(du*du+dh*dh)**0.5; pu,ph=-dh/L*0.11,du/L*0.11
            quad('accent',(a[0]+pu,v,a[1]+ph),(a[0]-pu,v,a[1]-ph),(b[0]-pu,v,b[1]-ph),(b[0]+pu,v,b[1]+ph))
    pwalls(-6.2,6.2,V0,V1,0,EAVE)
    s.roof_gable(-6.2,6.2,V0,V1,EAVE,10.6,axis='v',over=0.4)  # ridge 10.6 m
    pwalls(U0,-6.2,V0,V1,0,4.6); pwalls(6.2,U1,V0,V1,0,4.6)  # lean-tos
    # continuous dropped shed roofs: outer eave 4.4 rising into the central wall just under its eave, no step/gap
    s.roof_shed_u(U0-0.25,-5.85,V0,V1,4.4,6.55,over=0.08)
    s.roof_shed_u(5.85,U1+0.25,V0,V1,6.55,4.4,over=0.08)
    for v,sgn in ((V1,1),(V0,-1)):
        s.win(((U0,v),(U1,v)),0.5,3.4,7.0,9.6,'door')  # hay door
        s.box(-1.7,1.7,v+sgn*0.02,v+sgn*0.1,7.0,9.6,mat='wall')  # red hay-door leaf
        xbrace(v+sgn*0.14,-1.62,1.62,7.08,9.52)  # white X-bracing
        s.box(-1.78,1.78,v+sgn*0.1,v+sgn*0.16,9.52,9.68,mat='accent'); s.box(-1.78,1.78,v+sgn*0.1,v+sgn*0.16,6.92,7.08,mat='accent')  # white frame rails
        s.win(((U0,v),(U1,v)),0.5,3.2,0.2,3.6,'door')  # track door
        s.box(-1.6,1.6,v+sgn*0.02,v+sgn*0.1,0.2,3.6,mat='wall')  # red track-door leaf
        xbrace(v+sgn*0.14,-1.52,1.52,0.28,3.52)
        for t in (0.3,0.7): s.win(((U0,v),(U1,v)),t,1.0,7.6,8.8,mat='roof')  # four-light windows flanking hay door, dark glass
        for t in (0.12,0.88): s.win(((U0,v),(U1,v)),t,1.5,0.2,3.0,'door'); s.win(((U0,v),(U1,v)),t,0.9,3.7,4.5,mat='roof')  # lean-to end doors/windows
    for t in (0.14,0.28,0.42,0.58,0.72,0.86): s.win(Lf,t,0.9,1.6,3.1,mat='roof'); s.win(Rt,t,0.9,1.6,3.1,mat='roof')  # six side windows/side, regular
    # square gabled cupola at ridge centre, sized to read in silhouette, louvered faces
    s.walls(-1.5,1.5,-1.5,1.5,9.9,11.15)  # cupola centred on ridge (u=0) at plan centre (v=0)
    s.band(-1.5,1.5,-1.5,1.5,10.98,11.18,mat='accent',off=0.09)  # white cupola cornice
    s.roof_gable(-1.5,1.5,-1.5,1.5,11.15,TOTAL,axis='v',over=0.38)  # cupola top = 12.2 m total
    for seg in (((-1.5,1.5),(1.5,1.5)),((1.5,-1.5),(-1.5,-1.5)),((1.5,1.5),(1.5,-1.5)),((-1.5,-1.5),(-1.5,1.5))):
        s.win(seg,0.5,1.15,10.25,11.0,mat='roof')  # cupola louvers, dark
    s.band(U0,U1,V0,V1,0,0.55,mat='roof',off=0.07)  # stone foundation band, grey
    s.box(-0.1,0.1,V0-0.9,V0,9.72,9.92,mat='accent'); s.box(-0.1,0.1,V1,V1+0.9,9.72,9.92,mat='accent')  # hay tracks
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/ridge 10.6m/total incl. cupola 12.2m = stated 40 ft; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
