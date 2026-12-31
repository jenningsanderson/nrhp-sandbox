#!/usr/bin/env python3
"""Kootenai Inn (79000774), 130 N. 9th St., St. Maries.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1910 three-story Tudor-emulating inn, rectangular with east side addition (1920s, same style), gabled roof overhanging eaves exposed rafters, brick veneer first two stories (first painted white), half-timber-and-stucco third-story facade, veranda wraps north/east/west with low hipped roof on square columns, paired double-hung windows first two stories, wider single third-story windows, lobby entered north side of east addition. Photo from north viewed.
MATCH: Nearest footprint 2.6 m, 568.5 m2, 16.2x35.0 m N-S; fits inn+veranda+east wing. Next candidate is Masonic temple footprint east, rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.8m at 0deg, v depth 35.0m.
No procedural generator; explicit dimensions from evidence above.
Stage-6 fix: veranda decks added under columns (were floating from 0.35 m), east columns only within east veranda roof (south pair was detached), veranda hip raised with fasciae all round, first-storey doors/taller windows under veranda. Stage-5 fix (HELD round): low hipped veranda roof wrapping north/east/west on square columns with capitals; white first storey; stucco + half-timber third storey and gable on all faces; exposed rafter tails. Identity caps in README/JUDGE remain noted, not resolved by geometry."""
import math, sys
from pathlib import Path
REF="79000774"; NAME="Kootenai Inn"; GERS="70422949-3847-4397-8ba9-f434bb6d21d3"
ANG=0; EAVE=9.6; TOTAL=13.2; W=16.79; D=35.02
U0=-8.40; U1=8.39; V0=-17.51; V1=17.51
WALL=[0.62, 0.45, 0.36, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.28, 0.22, 0.17, 1]; TEXTURE="brick"
ANCHOR=(-116.569132225,47.316987800)
FOOTPRINTS=[
 {'gersId': '70422949-3847-4397-8ba9-f434bb6d21d3', 'version': 2, 'outline': [[-116.5690283, 47.3171462], [-116.5692435, 47.3171439], [-116.5692361, 47.3168294], [-116.569021, 47.3168317], [-116.5690283, 47.3171462]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000e7bfacf56a245dc07d86263f98a847407afd497c6e245dc01d50db2b98a84740f74c405d6e245dc0a6b4a3dd8da847402f6f0ed76a245dc005ebeef08da84740e7bfacf56a245dc07d86263f98a84740",-116.569132225,47.316987800)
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
    pwalls(U0+0.6,3.4,V0+0.6,V1-2.4,0,EAVE)
    s.roof_gable(U0+0.6,3.4,V0+0.6,V1-2.4,EAVE,TOTAL,axis='v',over=0.55)
    pwalls(3.4,U1-0.4,-3,V1-2.4,0,7.2)  # east addition
    s.roof_gable(3.4,U1-0.4,-3,V1-2.4,7.2,9.8,axis='v',over=0.45)
    # storey palettes before openings so windows overlay: white-painted first storey,
    # stucco third storey (half-timber studs added after windows, all sides)
    s.band(U0+0.6,3.4,V0+0.6,V1-2.4,0.5,3.3,mat='trim',off=0.05)  # white first storey
    s.band(3.4,U1-0.4,-3,V1-2.4,0.5,3.3,mat='trim',off=0.05)
    s.band(U0+0.6,3.4,V0+0.6,V1-2.4,7.05,9.6,mat='trim',off=0.05)  # stucco third storey
    s.band(U0+0.6,3.4,V0+0.6,V1-2.4,6.85,7.12,mat='accent',off=0.09)  # half-timber sill rail
    s.band(U0+0.6,3.4,V0+0.6,V1-2.4,0,0.5,mat='accent',off=0.07)  # foundation
    # low hipped veranda roof wrapping north/east/west (east interrupted by east wing), square columns
    s.roof_hip(U0,U1-0.2,V1-2.7,V1+0.15,3.3,4.6,1.7,over=0.28)  # north veranda hip, raised ridge
    s.roof_hip(U0,U0+1.95,V0+1.0,V1-2.4,3.3,4.6,1.6,over=0.28)  # west veranda hip
    s.roof_hip(U1-2.15,U1-0.2,-3,V1-2.4,3.3,4.6,1.6,over=0.28)  # east veranda hip (addition length only)
    s.box(U0,U1-0.2,V1-0.05,V1+0.2,3.02,3.3,mat='trim')  # veranda fascia, north
    s.box(U0-0.2,U0+0.05,V0+1.0,V1-2.4,3.02,3.3,mat='trim')  # fascia, west
    s.box(U1-0.45,U1-0.2,-3,V1-2.4,3.02,3.3,mat='trim')  # fascia, east
    s.box(U0,U1-0.2,V1-2.7,V1+0.15,0,0.35,mat='accent')  # north veranda deck under columns
    s.box(U0,U0+1.95,V0+1.0,V1-2.4,0,0.35,mat='accent')  # west deck
    s.box(U1-2.15,U1-0.2,-3,V1-2.4,0,0.35,mat='accent')  # east deck
    for u in (U0+0.5,-3.5,0.5,4.5,U1-0.7):
        s.box(u-0.19,u+0.19,V1-0.64,V1-0.26,0.35,3.3,mat='trim')  # square veranda columns
        s.box(u-0.3,u+0.3,V1-0.75,V1-0.15,2.92,3.3,mat='trim')  # geometric capitals
    for v in (-14,-8,-2,4,10,14.3):  # west columns, all under west veranda roof/deck
        u=U0+0.45
        s.box(u-0.19,u+0.19,v-0.19,v+0.19,0.35,3.3,mat='trim')
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,2.92,3.3,mat='trim')
    for v in (-1.5,4.5,10.5,14.3):  # east columns ONLY where east roof/deck exist (addition length)
        u=U1-0.65
        s.box(u-0.19,u+0.19,v-0.19,v+0.19,0.35,3.3,mat='trim')
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,2.92,3.3,mat='trim')
    for fl in range(2):  # paired windows front; first storey taller so it reads under veranda
        for t in (0.18,0.42,0.66,0.88): s.win(((U0+0.6,V1-2.4),(3.4,V1-2.4)),t,1.45,(0.7 if fl==0 else 4.1),(2.95 if fl==0 else 5.8))
    s.win(((U0+0.6,V1-2.4),(3.4,V1-2.4)),0.55,1.35,0.35,2.9,'door')  # main north door under veranda
    for t in (0.2,0.45,0.7,0.9): s.win(((U0+0.6,V1-2.4),(3.4,V1-2.4)),t,1.15,7.35,9.05)  #S2 third storey single wider
    for fl in range(3):  # west side regular; first storey taller under veranda
        for t in (0.14,0.3,0.46,0.62,0.78,0.92): s.win(((U0+0.6,V0+0.6),(U0+0.6,V1-2.4)),t,1.25,(0.7 if fl==0 else 1.05+fl*3.05),(2.95 if fl==0 else 2.75+fl*3.05))
    for v in (-8.0,6.0): s.win(((U0+0.6,V0+0.6),(U0+0.6,V1-2.4)),(v-(V0+0.6))/32.02,1.25,0.35,2.9,'door')  # west veranda doors
    for fl in range(2):  # east addition single windows, regular
        for t in (0.25,0.55,0.85): s.win(((U1-0.4,-3),(U1-0.4,V1-2.4)),t,1.05,(0.7 if fl==0 else 4.1),(2.95 if fl==0 else 5.8))
    s.win(((3.4,V1-2.4),(U1-0.4,V1-2.4)),0.42,1.7,0.35,2.95,'door')  # lobby entry, north of east addition
    s.win(((U1-0.4,-3),(U1-0.4,V1-2.4)),0.4,1.3,0.35,2.9,'door')  # east veranda door
    s.win(((3.4,V1-2.4),(U1-0.4,V1-2.4)),0.85,1.1,4.1,5.8)  # east addition mullioned window
    # half-timber studs/rails/diagonals on stucco third storey: front, west and east faces
    for u in (-6.9,-4.7,-2.5,-0.3,1.9,3.25): s.box(u-0.13,u+0.13,V1-2.56,V1-2.32,7.12,9.6,mat='accent')
    s.box(U0+0.6,3.4,V1-2.56,V1-2.32,8.28,8.52,mat='accent')  # front mid rail
    for v in (-14,-9,-4,1,6,11,14.6): s.box(U0+0.44,U0+0.68,v-0.13,v+0.13,7.12,9.6,mat='accent')  # west studs
    s.box(U0+0.44,U0+0.68,V0+0.6,V1-2.4,8.28,8.52,mat='accent')  # west mid rail
    for v in (-14,-9,-4,1,6,11,14.6): s.box(3.24,3.48,v-0.13,v+0.13,7.12,9.6,mat='accent')  # east studs of main block
    # half-timber gable front: studs rising into the gable, sill rail at eave
    s.box(U0+0.6,3.4,V1-2.56,V1-2.32,9.6,9.84,mat='accent')
    for u,h in ((-5.8,10.9),(-3.7,12.15),(-1.6,12.9),(0.5,12.15),(2.6,10.9)):
        s.box(u-0.13,u+0.13,V1-2.56,V1-2.32,9.6,h,mat='accent')
    s.win(((U0+0.6,V1-2.4),(3.4,V1-2.4)),0.5,0.95,10.15,11.55)  # gable window
    s.brackets(((U0+0.6,V1-2.4),(3.4,V1-2.4)),EAVE,n=11)  # exposed rafter tails, front eave
    s.brackets(((U0+0.6,V0+0.6),(U0+0.6,V1-2.4)),EAVE,n=16)  # rafter tails, west eave
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6m/total 13.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
