#!/usr/bin/env python3
"""El Cortez Hotel (239 W. 2nd St., Reno).
Evidence: 1931 seven-story steel-frame brick Art Deco hotel, originally square plan west/south facades five bays (north additions nine bays west, two-story east addition), three horizontal sections: two-story storefront, guest floors recessed window strips/narrow brick pilasters metal 6-light casements, terra-cotta foliated ornament storefront+roofline, Art Moderne ground floor rounded corners (Section 7; photo looking north).
MATCH: ACCEPT top: score 105, point-in, name 'Hotel El Cortez', 1056 m2.
Frame u at 93 deg from east (facade-parallel), v 90 deg CCW, front -v;
anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above.
Stage 3 of 3 (1 massing, 2 openings/features, 3 materials candidate)."""
import math, sys
from pathlib import Path
REF="84002078"; NAME="El Cortez Hotel"; GERS="ff34e620-32f6-4a8a-95ee-562a9a5bc8c5"
ANG=93; EAVE=21.0; TOTAL=22.2
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.16, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-119.81699139166666, 39.52652725)
FOOTPRINTS=[
 {'gersId': 'ff34e620-32f6-4a8a-95ee-562a9a5bc8c5', 'version': 1, 'outline': [[-119.8170468, 39.5267793], [-119.8170046, 39.5266476], [-119.817207, 39.5266091], [-119.8171132, 39.5263161], [-119.8170825, 39.5263219], [-119.8170092, 39.5263359], [-119.8169407, 39.5263495], [-119.8168589, 39.5263644], [-119.8168048, 39.5263748], [-119.8168899, 39.5266403], [-119.816941, 39.5267995], [-119.8169981, 39.5267886], [-119.8170468, 39.5267793]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000004b53a97e4af45dc0dada0c816dc343409f6ba9cd49f45dc02942453069c34340fcc3961e4df45dc054234fed67c3434050c829954bf45dc0dc6d72535ec3434092e865144bf45dc094d519845ec34340fea1f4e049f45dc0f99a8af95ec343405e51a5c148f45dc00b62a06b5fc34340943c8d6a47f45dc0abe39de85fc34340d0cda38746f45dc022b8db3f60c34340b23b93ec47f45dc0b8a008f368c34340bd70e7c248f45dc04b06802a6ec343403a1966b249f45dc0ec7310cf6dc343404b53a97e4af45dc0dada0c816dc34340",-119.81699139166666,39.52652725)
T,_th=uv_transform(ANG)
# Stage-5 fix (5772031a-b432-4d3e-9e80-e8765ca1ca58): Shrunk 36x29m, 9 front bays with brick pilasters, 2-story storefront vs recessed guest strips, terra-cotta bands, rounded Moderne corner, 2-story east addition; generic sign/brackets/quoins removed.

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,k='rect'):
        for t in ts: s.win((p,q),t,w,h0,h1,k)

    # shrunk to ~36x29 in 1056m2 fp (was 49x31 slab); 9-bay west, storefront base
    s.box(-18.2,18.2,-14.7,14.7,0,.45,mat='trim')
    s.walls(-18,18,-14.5,14.5,.45,21.0); s.box(-18.2,18.2,-14.7,14.7,21,21.7,mat='trim')  # parapet
    s.band(-18,18,-14.5,14.5,20.2,20.9,mat='trim',off=.12)  # terra-cotta roofline ornament band
    s.band(-18,18,-14.5,14.5,6.2,6.9,mat='trim',off=.12)  # storefront/guest-floor division
    s.cyl(-18,-14.5,1.6,.45,6.9,mat='wall',seg=12)  # Art Moderne rounded corner, ground floors
    for i in range(9):  # nine bays west/front, narrow pilasters between
        t=.06+i*.11
        W((-18,-14.5),(18,-14.5),[t],1.7,.9,2.9); W((-18,-14.5),(18,-14.5),[t],1.7,3.6,5.9)  # 2-story storefront
        for f in range(5): W((-18,-14.5),(18,-14.5),[t],1.25,7.6+f*2.75,9.2+f*2.75)  # recessed guest strips, metal casements
    for u in [x*4-16 for x in range(9)]: s.box(u-.22,u+.22,-14.68,-14.42,6.9,21,mat='wall')  # brick pilasters
    for seg in [((18,-14.5),(18,14.5)),((-18,14.5),(-18,-14.5)),((18,14.5),(-18,14.5))]:
        for t in (.15,.35,.55,.75,.92):
            W(seg[0],seg[1],[t],1.4,.9,2.9)
            for f in range(5): W(seg[0],seg[1],[t],1.2,7.6+f*2.75,9.2+f*2.75)
    s.walls(18,24,-8,8,.45,6.9); s.box(17.8,24.2,-8.2,8.2,6.9,7.4,mat='trim')  # two-story east addition
    W((18,-8),(24,-8),[.3,.7],1.6,.9,2.9); W((18,-8),(24,-8),[.3,.7],1.6,3.9,6.0)
    W((-18,-14.5),(18,-14.5),[.5],2.2,.45,3.4,'door')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 21.0 m, total 22.2 m from Section 7 story count/dimensions + photo proportion; Overture height None (ML, checked not blindly used).",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge","judgeScores":[2.5, 2.5, 2.5, 3, 2],"stage":5}))
if __name__=="__main__":
    main()
