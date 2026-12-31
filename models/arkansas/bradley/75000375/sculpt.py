#!/usr/bin/env python3
"""Bailey House (75000375), 302 Chestnut St., Warren.
Evidence: NPS nomination Section 7 read; Photos PDF not digitized (placeholder), nomination photos in Text PDF viewed where noted. Late-19th-c. 2.5-storey white clapboard frame house, brick foundation, two facades south+east meeting at SE corner, dominant two-storey angular porch at SE corner (three bays each storey, turned balusters/posts, spindlework below, bargeboard above, brackets), four entries off porch with coloured-glass doors/transoms, octagonal coloured-glass window ground floor and tall arched window above between entries, triangular dormer in sloping octagonal porch roof rising to octagonal cupola with conical roof on eight turned columns, cross-gabled main roof, flat roof rear/west 1973 two-storey addition, one-storey east window bay with bell-cast roof, two-storey three-sided north bay with six windows and sunburst gable, sunburst gable ends south/east with double windows. Ceilings 11 ft + 10 ft. Photo viewed.
MATCH: score 36.2, dist 3.8 m, margin 7.2 over 127.2 m2 neighbour west; OSM outline 15.9x15.3 m with north bay projection matches house+porch+bays. Identity moderate-high; margin modest, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0 deg, v perpendicular. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="75000375"; NAME="Bailey House"; GERS="046601be-2f55-4bbc-b6b5-e31795c7e842"
ANG=0; EAVE=7.0; TOTAL=12.5
WALL=[0.92, 0.9, 0.86, 1]; ROOF=[0.3, 0.3, 0.33, 1]; ACCENT=[0.35, 0.3, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-92.06214702,33.61601043)
FOOTPRINTS=[
 {'gersId': '046601be-2f55-4bbc-b6b5-e31795c7e842', 'version': 1, 'outline': [[-92.0621035, 33.616041], [-92.062103, 33.6160882], [-92.0621963, 33.6160888], [-92.0621966, 33.6160617], [-92.0622253, 33.6160619], [-92.0622263, 33.6159605], [-92.0621976, 33.6159603], [-92.0621977, 33.6159509], [-92.0621044, 33.6159503], [-92.0621043, 33.6159606], [-92.062055, 33.6159603], [-92.0620542, 33.6160407], [-92.0621035, 33.616041]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000e65df580f90357c061ff756edace4040f17edc7ef90357c0cb3967fadbce4040a99b3006fb0357c048b76fffdbce404008bb7207fb0357c0bae81a1cdbce4040f61ed37ffb0357c0e367c81ddbce4040dfdc0484fb0357c05c902dcbd7ce4040f178a40bfb0357c0321180c9d7ce4040bbd80f0cfb0357c08cb8a57ad7ce404003bcbb84f90357c00f3b9d75d7ce4040395c5084f90357c0f14f04ccd7ce404069e388b5f80357c0321180c9d7ce404016e52db2f80357c0a2c0f16bdace4040e65df580f90357c061ff756edace4040",-92.06214702,33.61601043)
T,_th=uv_transform(ANG)
def seg(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: main block cross-gable + north bay + SE porch massing
    s.walls(-7.3,4,-6.6,5.7,0,7.0); s.roof_gable(-7.3,4,-6.6,5.7,7.0,9.6,axis='u',over=0.4)
    s.roof_gable(-4,4,-6.6,5.7,7.0,9.4,axis='v',over=0.3)
    s.walls(-4.6,4,5.7,8.7,0,6.6); s.roof_gable(-4.6,4,5.7,8.7,6.6,8.2,axis='v',over=0.3)
    s.box(4,8.6,-6.6,3.4,0,0.5,mat='trim')
    # Stage 2: openings
    S=seg(4,-6.6,-7.3,-6.6); E=seg(4,-6.6,4,5.7); N=seg(-4.6,8.7,4,8.7); W=seg(-7.3,5.7,-7.3,-6.6)
    for t in (0.25,0.55,0.85): s.win(S,t,1.0,1.2,3.4); s.win(S,t,1.0,4.4,6.6)
    for t in (0.3,0.65): s.win(E,t,1.1,1.2,3.4); s.win(E,t,1.1,4.4,6.6)
    s.win(seg(8.6,-6.6,8.6,3.4),0.5,1.0,1.2,3.2)
    for t in (0.2,0.5,0.8): s.win(N,t,1.0,1.2,3.3); s.win(N,t,1.0,4.3,6.3)
    for t in (0.3,0.7): s.win(W,t,1.0,1.2,3.3); s.win(W,t,1.0,4.3,6.3)
    s.win(S,0.12,1.1,0.5,3.0,'door'); s.win(E,0.12,1.1,0.5,3.0,'door')
    # Stage 3: two-storey angular porch, cupola, dormer, rails
    for (u,v) in ((8.4,-6.4),(8.4,-1.5),(8.4,3.2),(6.2,-6.4),(4.2,-6.4)):
        s.column(u,v,0.5,3.6,0.11,mat='trim'); s.column(u,v,3.8,6.8,0.11,mat='trim')
    s.box(4,8.6,-6.6,3.4,3.6,3.85,mat='trim')
    s.rail(seg(8.5,-6.5,8.5,3.3),3.85,4.7,n=12); s.rail(seg(4.1,-6.5,8.5,-6.5),3.85,4.7,n=9)
    s.rail(seg(8.5,-6.5,8.5,3.3),0.5,1.35,n=12); s.rail(seg(4.1,-6.5,8.5,-6.5),0.5,1.35,n=9)
    s.pyramid(6.3,-1.6,2.6,5.2,6.9,9.2,mat='roof')
    s.cyl(6.3,-1.6,1.35,9.6,11.0,mat='trim',seg=8)
    s.cone(6.3,-1.6,1.7,11.0,12.5,mat='roof',seg=8)
    s.dormer(6.3,-5.2,'S',7.4,w=1.1,h=1.3,depth=1.2)
    s.chimney(-5,0,8.2,10.0,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 12.5m inferred from nomination form, storeys and photo proportion; Overture height None not used directly.",photo_credit="NRHP nomination Text PDF photos (Photos PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
