#!/usr/bin/env python3
"""Murdock, Joseph S., House (115 E. Three-hundred N, Heber City).
Evidence: Joseph Stacy Murdock House: two-story double-cell vernacular, locally quarried red sandstone random rubble, bush-hammered red sandstone lintels with chiseled margins over 2/2 sash, lime mortar, two red-brick chimneys in backside of clipped jerkin-head gables, asphalt shingle roof, slight cornice with flat fascia, bungalow cornice returns with semi-circle motifs, four bays wide asymmetrical window-window-door-window, second-story windows above each lower opening, twelve-light front door, gable porch on plain wood columns, blank east elevation, offset west windows. Photos p.1 viewed (southeast corner). Section 7 read.
MATCH: Top candidate score 37.8, margin 24.4, 116 m2, 2.2 m. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="87000701"; NAME='Murdock, Joseph S., House'; GERS="b2453dcd-f1c2-4850-ba07-be21a91af615"
ANG=0; EAVE=6.2; TOTAL=8.6
WALL=[0.56, 0.3, 0.22, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="stone"
ANCHOR=(-111.41125937, 40.51178911)
FOOTPRINTS=[
 {'gersId': 'b2453dcd-f1c2-4850-ba07-be21a91af615', 'version': 2, 'outline': [[-111.4112638, 40.5118249], [-111.4112645, 40.5118501], [-111.4113476, 40.5118489], [-111.4113455, 40.5117673], [-111.4112677, 40.5117685], [-111.4112668, 40.5117339], [-111.411232, 40.5117344], [-111.4112329, 40.5117682], [-111.4111857, 40.5117689], [-111.4111872, 40.511826], [-111.4112638, 40.5118249]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000d6c1662552da5bc0a563737a834144405f60562852da5bc027fad74d844144407052e28453da5bc02dffc64384414440d576137c53da5bc0c454449781414440ac59c23552da5bc0be4f55a1814144408ffbfb3152da5bc09560167f8041444065c405a051da5bc07d1e4883804144408322cca351da5bc0ff10d19e814144404e85d3dd50da5bc0114eb0a4814144402a221ee450da5bc00a9fad8383414440d6c1662552da5bc0a563737a83414440",-111.41125937,40.51178911)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.55,mat='trim')
    s.walls(U0,U1,V0,V1,0.55,6.2)
    # stage-5 jerkin-head: gable clipped at both ends
    s.roof_gable(U0+1.7,U1-1.7,V0,V1,6.2,8.75,axis='u',over=0.45)
    s.roof_shed_u(U0-0.35,U0+1.9,CV-2.7,CV+2.7,6.9,7.95,over=0.1)
    s.roof_shed_u(U1-1.9,U1+0.35,CV-2.7,CV+2.7,7.95,6.9,over=0.1)
    s.walls(U0,U0+0.18,V0,V1,6.2,7.15,mat='wall',sides='W')
    s.walls(U1-0.18,U1,V0,V1,6.2,7.15,mat='wall',sides='E')
    W((U0,V0),(U1,V0),[0.62],1.15,0.55,2.95,'door')
    W((U0,V0),(U1,V0),[0.14,0.38,0.86],1.0,1.15,3.1); W((U0,V0),(U1,V0),[0.14,0.38,0.62,0.86],0.95,3.9,5.8)
    W((U0,V0),(U0,V1),[0.3,0.68],0.95,1.15,3.1); W((U0,V0),(U0,V1),[0.42,0.8],0.9,3.9,5.8)
    W((U0,V1),(U1,V1),[0.3,0.7],0.95,1.15,3.1)
    s.roof_gable(CU+0.4,CU+3.4,V0-2.1,V0,3.15,4.15,axis='v',over=0.2)
    for t in (0.1,0.9): s.column(CU+0.4+3.0*t,V0-1.85,0.55,3.2,0.11)
    s.box(CU+0.2,CU+3.6,V0-2.1,V0,0.25,0.57,mat='trim')
    s.chimney(U0+1.1,CV,6.8,9.0,0.8,mat='wall'); s.chimney(U1-1.1,CV,6.8,9.0,0.8,mat='wall')
    s.band(U0,U1,V0,V1,5.92,6.25,mat='trim',off=0.09)

    for t in (0.14,0.38,0.62,0.86):
        u=U0+Wd*t; s.box(u-0.68,u+0.68,V0-0.18,V0+0.02,3.12,3.42,mat='trim')
        s.box(u-0.64,u+0.64,V0-0.16,V0+0.02,5.82,6.08,mat='trim')
    for t in (0.3,0.68):
        v=V0+Dp*t; s.box(U0-0.18,U0+0.02,v-0.65,v+0.65,3.12,3.42,mat='trim')
    for u in (U0+0.55,U1-0.55):
        W((u-0.45,V0),(u+0.45,V0),[0.5],0.8,5.55,6.35,'disc')
        s.box(u-0.55,u+0.55,V0-0.14,V0+0.3,5.95,6.25,mat='trim')
    s.band(U0,U1,V0,V1,0.55,1.1,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2/ridge 8.6 m two-story stone house; Overture height 2.86 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
