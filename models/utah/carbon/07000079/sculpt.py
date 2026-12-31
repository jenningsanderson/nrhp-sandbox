#!/usr/bin/env python3
"""Verde Homestead (233 200 East, Helper).
Evidence: 1907 single-story buff-brick gable-end side-passage house on raised coursed-rubble sandstone foundation; long rectangular form recessing east from street, gable perpendicular to street; asymmetrical west facade with recessed porch/entry in corner notch and projecting semi-octagonal bay under pedimented gable, shingled gable with central attic window, 1/1 double-hung windows. Photos pp.1-4 viewed.
MATCH: Top candidate, 8.1 m, score 31.9, 146 m2 16.1x9.1 m E-W rectangle east of NRHP point: size/orientation converge with side-passage house (west facade to 200 East, long axis east). Nearest <=25 m rule; margin over next (5.9) large.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="07000079"; NAME='Verde Homestead'; GERS="b0ca71cf-16f3-4809-bdbe-6c051adaecfe"
ANG=0; EAVE=3.7; TOTAL=6.1
WALL=[0.82, 0.66, 0.42, 1]; ROOF=[0.32, 0.27, 0.23, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-110.85105, 39.684846)
FOOTPRINTS=[
 {'gersId': 'b0ca71cf-16f3-4809-bdbe-6c051adaecfe', 'version': 1, 'outline': [[-110.850956, 39.684805], [-110.850956, 39.684887], [-110.851144, 39.684887], [-110.851144, 39.684805], [-110.850956, 39.684805]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007095271076b65bc09291b3b0a7d743407095271076b65bc0503a9160aad74340f20baf2479b65bc0503a9160aad74340f20baf2479b65bc09291b3b0a7d743407095271076b65bc09291b3b0a7d74340",-110.85105,39.684846)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.8,mat='trim')  # raised sandstone foundation
    s.walls(U0+1.2,U1,V0,V1,0.8,3.7)
    s.cyl(U0+1.0,CV+1.6,1.7,0.8,3.5,seg=8)  # semi-octagonal west bay
    s.roof_gable(U0+1.2,U1,V0,V1,3.7,6.1,axis='u',over=0.5)
    s.cone(U0+1.0,CV+1.6,1.95,3.5,4.3,seg=8)  # bay hipped roof
    s.roof_shed_u(U0,U0+2.6,V0,V0+3.4,3.0,3.5)  # recessed porch roof SW notch
    W((U0+1.2,V0),(U0+1.2,V1),[0.22],1.0,0.9,3.0,'door')
    W((U0+1.2,V0),(U0+1.2,V1),[0.72],0.9,1.3,3.1)
    W((U0-0.6,CV+0.2),(U0-0.6,CV+3.0),[0.5],1.0,1.3,3.1)  # bay window
    W((U0+1.2,V0),(U1,V0),[0.25,0.55,0.85],0.9,1.3,3.1)
    W((U0+1.2,V1),(U1,V1),[0.3,0.65,0.9],0.9,1.3,3.1)
    W((U1,V0),(U1,V1),[0.5],0.9,1.3,3.1)
    W((U0+1.2,V0),(U0+1.2,V1),[0.5],0.7,4.2,5.2)  # attic gable window
    for v in (V0+0.4,V0+3.0): s.column(U0+0.4,v,0.8,3.0,0.12)
    s.steps(((U0,V0),(U0,V0+3.4)),0.5,w=1.4,top=0.8,n=4)
    s.band(U0+1.2,U1,V0,V1,3.45,3.7,mat='trim',off=0.08)  # cornice
    s.chimney(CU+2,CV,5.2,6.6,0.7,mat='wall')
    s.rail(((U0+0.4,V0+0.4),(U0+0.4,V0+3.0)),0.8,1.7,n=7)
    # stage-5 fix: bay glazing on 3 bay faces, porch depth, side rhythm, rubble band
    W((U0-0.7,CV-0.1),(U0-0.7,CV+3.3),[0.5],1.5,1.15,3.25)
    W((U0-0.2,CV-0.6),(U0+1.2,CV+0.6),[0.5],0.95,1.15,3.25)
    W((U0-0.2,CV+3.8),(U0+1.2,CV+2.6),[0.5],0.95,1.15,3.25)
    for v in (V0+0.35,V0+1.7,V0+3.05): s.column(U0+0.25,v,0.8,3.0,0.15)
    s.rail(((U0+0.25,V0+0.35),(U0+0.25,V0+3.05)),0.8,1.75,n=8)
    s.box(U0,U0+2.4,V0,V0+3.4,0.72,0.85,mat='trim')
    for t in (0.12,0.4,0.68,0.92):
     W((U0+1.2,V0),(U1,V0),[t],0.95,1.2,3.2); W((U0+1.2,V1),(U1,V1),[t],0.95,1.2,3.2)
    for h in (0.18,0.42,0.66): s.band(U0,U1,V0,V1,h,h+0.09,mat='roof',off=0.05)
    s.band(U0+1.2,U1,V0,V1,0.8,1.05,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.7/ridge 6.1 m from photo proportion (1 story on raised foundation); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
