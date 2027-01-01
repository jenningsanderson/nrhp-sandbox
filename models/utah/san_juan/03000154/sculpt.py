#!/usr/bin/env python3
"""Jones, Frederick Issac and Mary M., House (117 E 200 S, Monticello).
Evidence: Jones House c.1896, 117 E 200 S Monticello: 1.5-story adobe-brick cross-wing house, sandstone foundation, cross-gabled asphalt-shingle roof, south facade wrap porch to east with chamfered posts/brackets and porch-roof landing, central door flanked by windows, two gabled dormers + central dormer door above, 4/4 arched-top double-hung windows, corbelled brick chimney, rear ell with semi-octagonal bay; bishop's storehouse behind not modelled (Section 7; Photos pp.1-4 viewed).
MATCH: Top f88d4080 score 34.0, 6.0 m, 281 m2, margin 8.8 over fa835704 (134 m2 east); trace likely merges house+porch/ell (and possibly storehouse edge), identity held, anchor unverified.
Frame u at 86 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="03000154"; NAME='Jones, Frederick Issac and Mary M., House'; GERS="f88d4080-4b48-45e3-976d-813e38a969b2"
ANG=86; EAVE=4.6; TOTAL=7.6
WALL=[0.72, 0.58, 0.44, 1]; ROOF=[0.3, 0.26, 0.24, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="stucco"
ANCHOR=(-109.34068871666666, 37.8700607)
FOOTPRINTS=[
 {'gersId': 'f88d4080-4b48-45e3-976d-813e38a969b2', 'version': 2, 'outline': [[-109.3407708, 37.8700879], [-109.3407679, 37.8699419], [-109.3406049, 37.8699439], [-109.3406079, 37.8701508], [-109.3406909, 37.8701508], [-109.3406899, 37.8700889], [-109.3407708, 37.8700879]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a25b5430cf555bc09a92510a5fef4240b4812a24cf555bc0c6f594415aef4240df967e78cc555bc067ed5b525aef424097d01385cc555bc04b4bf61961ef4240de6234e1cd555bc04b4bf61961ef4240f6a402ddcd555bc06a0eb5125fef4240a25b5430cf555bc09a92510a5fef4240",-109.34068871666666,37.8700607)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def tri(p,q,r,mat="roof"):
        def P(z):
            x,y=s.T(z[0],z[1]); return [x,z[2],-y]
        s.B.g.triangle(mat,P(p),P(q),P(r))

    # subdivide merged 281 m2 trace to house+porch/ell only, centred in trace
    a,b,c0,d0=CU-Wd*0.27,CU+Wd*0.27,CV-Dp*0.34,CV+Dp*0.34
    s.box(a-0.15,b+0.15,c0-0.15,d0+0.15,0,0.5,mat='trim')  # sandstone foundation
    s.walls(a,b,c0,d0,0.5,EAVE)
    s.roof_gable(a,b,c0,d0,EAVE,TOTAL,axis='u',over=0.5)
    s.roof_gable(CU-Wd*0.13,CU+Wd*0.13,c0,d0,EAVE,TOTAL-0.5,axis='v',over=0.4)  # cross gable
    # rear ell with semi-octagonal bay
    s.walls(CU-2.2,CU+2.2,d0,d0+1.6,0.5,3.4)
    s.roof_shed_v(CU-2.2,CU+2.2,d0,d0+1.6,3.9,3.4,over=0.3)
    bay=[(CU-1.8,d0+1.6),(CU-1.27,d0+2.87),(CU,d0+3.4),(CU+1.27,d0+2.87),(CU+1.8,d0+1.6)]
    s.prism(bay,0.5,3.2,mat='wall',cap='roof')
    W(((CU-1.27,d0+2.87),(CU,d0+3.4)),[0.5],0.8,1.1,2.6,'arch')
    W(((CU,d0+3.4),(CU+1.27,d0+2.87)),[0.5],0.8,1.1,2.6,'arch')
    # arched 4/4 rhythm; central door flanked by windows on south front
    W(((a,c0),(b,c0)),[0.14,0.32,0.68,0.86],0.95,1.1,2.7,'arch')
    W(((a,d0),(b,d0)),[0.16,0.84],0.95,1.1,2.7,'arch')
    W(((b,c0),(b,d0)),[0.3,0.7],0.95,1.1,2.7,'arch')
    W(((a,c0),(a,d0)),[0.3,0.7],0.95,1.1,2.7,'arch')
    W(((a,c0),(b,c0)),[0.5],1.1,0.5,2.6,'door')
    s.steps(((a,c0-2.2),(b,c0-2.2)),0.5,w=1.8,top=0.45,n=3)
    # south wrap porch to east, open, with porch-roof landing + railing
    s.roof_shed_v(a,b,c0-2.2,c0,3.15,3.65,over=0.3)
    s.box(a,b,c0-2.2,c0,0.25,0.45,mat='trim')
    for t in (0.06,0.3,0.7,0.94): s.column(a+(b-a)*t,c0-2.0,0.45,3.15,0.12)
    s.rail(((a,c0-2.0),(b,c0-2.0)),0.45,1.3,n=12)
    s.roof_shed_u(b,b+2.2,c0,d0,3.65,3.15,over=0.3)
    s.box(b,b+2.2,c0,d0,0.25,0.45,mat='trim')
    for t in (0.1,0.5,0.9): s.column(b+2.0,c0+(d0-c0)*t,0.45,3.15,0.11)
    s.rail(((b+2.0,c0),(b+2.0,d0)),0.45,1.3,n=8)
    s.rail(((a,c0-2.0),(b,c0-2.0)),3.35,4.25,n=12)  # landing railing on porch roof
    s.chimney(CU+Wd*0.08,CV,EAVE-0.5,TOTAL+0.7,0.75,mat='wall')  # corbelled brick chimney
    s.dormer(CU-3.4,c0,'S',EAVE-0.6,w=1.4,h=1.5,depth=1.4)
    s.dormer(CU+3.4,c0,'S',EAVE-0.6,w=1.4,h=1.5,depth=1.4)
    s.dormer(CU,c0,'S',EAVE-0.6,w=1.1,h=1.9,depth=1.2)  # central dormer door to landing
    s.band(a,b,c0,d0,EAVE-0.35,EAVE-0.05,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6 m, total 7.6 m from Section 7/photo proportion and footprint scale; Overture height 3.468169689178467 noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
