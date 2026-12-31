#!/usr/bin/env python3
"""St. James' Episcopal Mission Church (93000387), Reynolds St. (Old Co. Hwy. 91), Dubois.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1905 single-story Gothic Revival frame mission church approx 48x20 ft, fieldstone foundation, steeply pitched gabled nave, gabled transept/vestry projecting southeast with separate entry, articulated gabled chancel, deep soffits/pent extensions, gabled entry with six-part paneled double doors, square bell tower truncated steeple centered on main gable above entry with louvered belfry and bell, square brick chimney. Photos front/side viewed (tower spire in photo).
MATCH: Nearest footprint 26.2 m (just over 25 m assumptive gate), 104.5 m2, 14.0x7.4 m vs stated 14.6x6.1 m church; identity by dimension convergence + Reynolds St/Old Hwy 91 frontage, next candidate 88.8 m2 squarer at 31.6 m rejected. Assumptive flagged; footprint axis E-W modelled as surveyed. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.0m at 0deg, v depth 7.4m.
No procedural generator; explicit dimensions from evidence above.
Stage-6 fix: spire raised/narrowed to tall steep photo silhouette (TOTAL 9.6 m), belfry openings rebuilt as cream louver panels with horizontal slats (not black lancets), chimney seated into roof slope with brick-brown accent, top just above ridge. Stage-5 fix (HELD round): bell tower scaled to photo (1.36 m square louvered belfry, truncated steeple/spire to 8.4 m TOTAL); chimney reduced to simple square stack; pent extensions, chancel three-part window, transept entry, rafter tails. Identity caps in README/JUDGE remain noted, not resolved by geometry."""
import math, sys
from pathlib import Path
REF="93000387"; NAME="St. James' Episcopal Mission Church"; GERS="58feb47f-5732-48d0-8e45-a3f904ce85c0"
ANG=0; EAVE=3.9; TOTAL=9.6; W=13.97; D=7.41  # TOTAL = spire top stage-5 (nave ridge 7.1)
U0=-6.99; U1=6.99; V0=-3.70; V1=3.70
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.38, 0.24, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-112.227601500,44.175243500)
FOOTPRINTS=[
 {'gersId': '58feb47f-5732-48d0-8e45-a3f904ce85c0', 'version': 2, 'outline': [[-112.227514, 44.175277], [-112.227689, 44.175277], [-112.227689, 44.17521], [-112.227514, 44.17521], [-112.227514, 44.175277]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000007558e1968f0e5cc0d95e0b7a6f1646402c2ae274920e5cc0d95e0b7a6f1646402c2ae274920e5cc051f701486d1646407558e1968f0e5cc051f701486d1646407558e1968f0e5cc0d95e0b7a6f164640",-112.227601500,44.175243500)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))

def build():
    s=UVSculptor(PTS,T,_th)
    def pseg(a,b,h0,h1,mat='wall',off=0.0):  # panelized wall segment (~2.8 m panels, renderer sorting)
        n=max(1,int(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5/2.8))
        for i in range(n): s.seg((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n),h0,h1,mat,off)
    def pwalls(u0,u1,v0,v1,h0,h1,mat='wall'):
        for a,b in (((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))): pseg(a,b,h0,h1,mat)
    pwalls(U0+1.2,U1-2.4,-3.05,3.05,0,EAVE)  # nave
    s.roof_gable(U0+1.2,U1-2.4,-3.05,3.05,EAVE,7.1,axis='u',over=0.5)
    s.walls(U1-2.4,U1,-2.2,2.2,0,3.25)  # gabled entry
    s.roof_gable(U1-2.4,U1,-2.2,2.2,3.25,5.15,axis='u',over=0.42)
    s.roof_shed_u(U1-0.75,U1+0.28,-2.45,2.45,3.55,3.18,over=0.1)  # pent roof extension, entry gable
    s.walls(U0,U0+1.6,-2.45,2.45,0,3.35)  # chancel
    s.roof_gable(U0,U0+1.6,-2.45,2.45,3.35,5.35,axis='u',over=0.42)
    s.roof_shed_u(U0-0.28,U0+0.75,-2.7,2.7,3.68,3.3,over=0.1)  # pent extension, chancel gable
    s.walls(1.4,4.4,-3.7,-2.2,0,3.2)  # transept/vestry, southeast
    s.roof_gable(1.4,4.4,-3.7,-2.2,3.2,4.95,axis='v',over=0.38)
    s.win(((1.4,-3.7),(4.4,-3.7)),0.5,1.05,0.3,2.6,'door')  # transept separate entry
    for t in (0.18,0.42,0.66,0.88): s.win(((U0+1.2,3.05),(U1-2.4,3.05)),t,0.85,1.2,3.3,'gothic'); s.win(((U1-2.4,-3.05),(U0+1.2,-3.05)),t,0.85,1.2,3.3,'gothic')  # nave lancets, regular
    s.win(((U1,2.2),(U1,-2.2)),0.5,1.55,0.3,2.85,'door')  # six-part paneled double doors
    s.win(((U1,2.2),(U1,-2.2)),0.14,0.75,1.2,3.0,'gothic'); s.win(((U1,2.2),(U1,-2.2)),0.86,0.75,1.2,3.0,'gothic')
    # chancel three-part window: central lancet flanked by smaller lancets
    s.win(((U0,-2.45),(U0,2.45)),0.5,0.9,1.2,3.25,'gothic')
    s.win(((U0,-2.45),(U0,2.45)),0.24,0.6,1.35,2.85,'gothic'); s.win(((U0,-2.45),(U0,2.45)),0.76,0.6,1.35,2.85,'gothic')
    # square bell tower centred on main gable above entry, scaled to photo: louvered belfry, truncated steeple/spire
    cu=U1-1.7
    s.box(cu-0.85,cu+0.85,-0.85,0.85,4.72,4.95,mat='roof')  # tower base/pent flashing on entry roof
    s.walls(cu-0.68,cu+0.68,-0.68,0.68,4.95,6.9)  # belfry stage, 1.36 m square
    s.band(cu-0.68,cu+0.68,-0.68,0.68,4.95,5.35,mat='accent',off=0.05)  # split-shingle belfry band
    s.band(cu-0.68,cu+0.68,-0.68,0.68,6.62,6.9,mat='trim',off=0.09)  # belfry cornice
    for seg in (((cu+0.68,0.68),(cu+0.68,-0.68)),((cu-0.68,-0.68),(cu+0.68,-0.68)),((cu-0.68,0.68),(cu-0.68,-0.68)),((cu-0.68,-0.68),(cu-0.68,0.68))):
        s.win(seg,0.5,0.7,5.45,6.55,mat='trim')  # louver panel (cream), not a lancet
    for h in (5.68,5.94,6.2,6.44):  # horizontal louver slats, all four faces
        s.box(cu+0.66,cu+0.76,-0.34,0.34,h,h+0.09,mat='accent'); s.box(cu-0.76,cu-0.66,-0.34,0.34,h,h+0.09,mat='accent')
        s.box(cu-0.34,cu+0.34,0.66,0.76,h,h+0.09,mat='accent'); s.box(cu-0.34,cu+0.34,-0.76,-0.66,h,h+0.09,mat='accent')
    s.pyramid(cu,0,0.8,0.8,6.9,9.42)  # tall steep spire (photo governs over text 'truncated')
    s.cyl(cu,0,0.09,9.36,TOTAL,mat='trim')  # finial
    s.chimney(U0+2.6,1.8,4.85,7.35,0.5,mat='accent')  # square brick chimney seated in roof slope, top just above ridge
    s.band(U0+1.2,U1-2.4,-3.05,3.05,0,0.5,mat='accent',off=0.07)  # fieldstone foundation
    s.band(U0+1.2,U1-2.4,-3.05,3.05,0.5,0.95,mat='trim',off=0.05)  # shingle band sill plate to window sill
    s.brackets(((U0+1.2,3.05),(U1-2.4,3.05)),EAVE,n=12)  # exposed rafter tails, open soffits
    s.brackets(((U1-2.4,-3.05),(U0+1.2,-3.05)),EAVE,n=12)
    s.steps(((U1,2.2),(U1,-2.2)),0.5,w=2.2,top=0.3,n=2)  #S3
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/nave ridge 7.1m/spire total 9.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
