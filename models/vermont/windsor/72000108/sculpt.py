#!/usr/bin/env python3
"""Black River Academy (72000108), Ludlow, Windsor County, VT.
Evidence: Black River Academy: three stories + basement + four-story tower, load-bearing brick masonry, combination gable-hip slate roof (Section 7).
Evidence: Corbeled brick cornice bracketed motif, gabled dormer each wing third story, recessed entrance framed by brick round arch on massive carved stone columns.
Evidence: Small rectangular wooden addition south wing. Photos viewed.
Match: reassigned by name/height: 4907730a 'Black River Academy Museum' h17.5 tower footprint; top candidate 128m2 is neighbour, NRHP point c.197m off / points swapped with Graded School lot. Chosen 4907730a-903f-43cc-a699-0ccbfc94abae score 21.1 dist 197.0m.
Footprint problem: assumptive-flagged reassignment, name+height converge; tower position inferred, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 75.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="72000108"; NAME='Black River Academy'; GERS="4907730a-903f-43cc-a699-0ccbfc94abae"
ANG=75.7; EAVE=10.8; TOTAL=14.2
WALL=[0.55, 0.3, 0.22]; ROOF=[0.42, 0.44, 0.48]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="brick"
ANCHOR=(-72.69781665000001, 43.39701311)
FOOTPRINTS=[
 {'gersId': '4907730a-903f-43cc-a699-0ccbfc94abae', 'version': 1, 'outline': [[-72.6978816, 43.3970685], [-72.6979273, 43.3970769], [-72.6979751, 43.3969392], [-72.6978093, 43.3969088], [-72.6978028, 43.3969276], [-72.6977252, 43.3969134], [-72.6976793, 43.3970456], [-72.6977533, 43.3970591], [-72.6977444, 43.3970847], [-72.6978682, 43.3971073], [-72.6978816, 43.3970685]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000bb1e9617aa2c52c0cae2fe23d3b24540141f44d7aa2c52c0a0bf756ad3b2454007fbc09fab2c52c00d4059e7ceb245400f9656e8a82c52c04fbf55e8cdb24540aa4313cda82c52c09c700a86ceb2454015e69887a72c52c00e2cec0eceb24540282614c7a62c52c0a682e563d2b24540450b75fda72c52c0238a24d5d2b24540e6bd20d8a72c52c0f91ee4abd3b24540c7fa61dfa92c52c05e407969d4b24540bb1e9617aa2c52c0cae2fe23d3b24540",-72.69781665000001,43.39701311)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-11.1,6.2,-9.9,10.4,0,10.8)
    s.roof_hip(-11.1,6.2,-9.9,10.4,10.8,14.2,5.5)
    s.walls(6.2,9.1,-3.7,6.6,0,6.4)
    s.roof_gable(6.2,9.1,-3.7,6.6,6.4,8.8,axis='v')
    # stage-2 identity/openings
    W(((-11.1,-9.9),(6.2,-9.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,3.8)
    W(((6.2,10.4),(-11.1,10.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,3.8)
    W(((-11.1,10.4),(-11.1,-9.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,3.8)
    W(((6.2,-9.9),(6.2,10.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,3.8)
    W(((-11.1,-9.9),(6.2,-9.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,5.2,7.8)
    W(((6.2,10.4),(-11.1,10.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,5.2,7.8)
    W(((-11.1,10.4),(-11.1,-9.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,5.2,7.8)
    W(((6.2,-9.9),(6.2,10.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,5.2,7.8)
    W(((-11.1,-9.9),(6.2,-9.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,8.8,10.6)
    W(((6.2,10.4),(-11.1,10.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,8.8,10.6)
    W(((-11.1,10.4),(-11.1,-9.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,8.8,10.6)
    W(((6.2,-9.9),(6.2,10.4)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,8.8,10.6)
    W(((6.2,-3.7),(9.1,-3.7)),[0.25, 0.75],1.05,1.0,3.2)
    W(((9.1,6.6),(6.2,6.6)),[0.25, 0.75],1.05,1.0,3.2)
    W(((6.2,6.6),(6.2,-3.7)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((9.1,-3.7),(9.1,6.6)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((6.2,-3.7),(9.1,-3.7)),[0.25, 0.75],1.05,4.2,6.2)
    W(((9.1,6.6),(6.2,6.6)),[0.25, 0.75],1.05,4.2,6.2)
    W(((6.2,6.6),(6.2,-3.7)),[0.167, 0.5, 0.833],1.05,4.2,6.2)
    W(((9.1,-3.7),(9.1,6.6)),[0.167, 0.5, 0.833],1.05,4.2,6.2)
    s.win(((6.2,-9.9),(6.2,10.4)),0.5,1.25,0.25,2.85,'door')
    s.box(2.6,6.6,-2.2,1.8,0,19.6,mat='wall'); s.pyramid(4.6,-0.2,2.6,2.6,19.6,22.9,mat='roof')
    for t in (0.3,0.7): s.win(((6.6,-2.2),(6.6,1.8)),t,0.9,15.8,18.8,'arch')
    s.win(((9.1,-3.7),(9.1,6.6)),0.5,1.8,0.3,4.0,'arch')
    for u in (-7,0): s.dormer(u,-9.4,'S',11.5,w=1.6,h=1.9,depth=1.6)
    # stage-3 materials/refinement
    s.band(-11.1,6.2,-9.9,10.4,10.1,10.8,mat='trim',off=0.14)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: tall four-story tower, recessed arch entrance, corbeled cornice
    for h0 in (4.6,8.6,12.4):
        s.win(((6.6,-2.2),(6.6,1.8)),0.5,1.0,h0,h0+2.4,'arch')
        s.win(((2.6,-2.2),(6.6,-2.2)),0.5,1.0,h0,h0+2.4,'arch')
    s.band(2.6,6.6,-2.2,1.8,19.05,19.6,mat='trim',off=0.16)
    s.win(((9.1,-3.7),(9.1,6.6)),0.5,2.3,0.15,4.7,'arch',mat='roof')  # recessed round arch
    for v in (0.1,2.8):  # massive carved stone columns
        s.column(9.55,v,0,4.3,r=0.32,mat='trim')
        s.box(9.2,9.9,v-0.42,v+0.42,3.85,4.3,mat='trim')
    s.box(9.05,9.35,0.15,2.75,4.7,5.05,mat='trim')  # arch impost band
    u=-10.7
    while u<5.9:  # corbeled brick cornice dentils, front
        s.box(u,u+0.34,-10.18,-9.9,10.15,10.75,mat='trim'); u+=0.68
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.8m/hip 14.2m, tower 19.6m; Overture height 17.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
