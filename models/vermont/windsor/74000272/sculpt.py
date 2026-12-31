#!/usr/bin/env python3
"""Strong, Jedediah II, House (74000272), Hartford, Windsor County, VT.
Evidence: 2.5-story brick house three bays wide/five long, 30x42ft, gable roofs corrugated metal, rubble/granite foundation (Section 7).
Evidence: 1.5-story ell 20ft wide, brick section 28ft + wood-frame section 32ft clapboard/shiplap, full cellar under brick section.
Evidence: Recessed windows with three centered brick relieving arches gable ends + front eaves wall; 16x29ft shed appendage. Photos viewed.
Match: weak-assumptive defensible: nearest footprint 17.2m, 367m2 merged house+ell+shed plan. Chosen 4d90b15b-2198-4ac9-9a08-ad4e66448403 score 22.8 dist 17.2m.
Footprint problem: assumptive match (score 22.8); merged footprint modelled as house+ell sub-blocks, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -34.5 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="74000272"; NAME='Strong, Jedediah II, House'; GERS="4d90b15b-2198-4ac9-9a08-ad4e66448403"
ANG=-34.5; EAVE=6.2; TOTAL=9.4
WALL=[0.55, 0.3, 0.22]; ROOF=[0.45, 0.47, 0.46]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="brick"
ANCHOR=(-72.40028107333335, 43.64565604)
FOOTPRINTS=[
 {'gersId': '4d90b15b-2198-4ac9-9a08-ad4e66448403', 'version': 1, 'outline': [[-72.4002789, 43.6456151], [-72.4002717, 43.6456226], [-72.4002565, 43.6456384], [-72.4002525, 43.6456426], [-72.4002342, 43.6456618], [-72.4002335, 43.6456625], [-72.4002193, 43.6456774], [-72.4002173, 43.6456794], [-72.4001901, 43.6457079], [-72.4001961, 43.6457108], [-72.4002086, 43.6457171], [-72.4002177, 43.6457217], [-72.4002341, 43.6457299], [-72.4002502, 43.6457379], [-72.4002563, 43.645741], [-72.400261, 43.6457433], [-72.4002638, 43.6457447], [-72.4003081, 43.6457669], [-72.4003721, 43.6456999], [-72.4003431, 43.6456849], [-72.4004091, 43.6456169], [-72.4004521, 43.6456389], [-72.4005091, 43.6455799], [-72.4002731, 43.6454619], [-72.4002181, 43.6455189], [-72.4003211, 43.6455709], [-72.4003012, 43.6455917], [-72.4003008, 43.6455921], [-72.4002938, 43.6455995], [-72.4002887, 43.6456047], [-72.4002789, 43.6456151]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000001f000000d931642b9e1952c0e226fe83a3d24540eb40310d9e1952c07d47e8c2a3d24540bb6070cd9d1952c059857247a4d245401a69a9bc9d1952c0c4f3ad6aa4d2454068efe76f9d1952c064a3bd0ba5d24540df50f86c9d1952c076e09c11a5d24540982e69319d1952c016629a8ea5d24540c7b205299d1952c0b759619fa5d24540b6ebefb69c1952c069a2748ea6d24540275f1ad09c1952c04656c8a6a6d24540fd2488049d1952c0e67ba1dba6d24540f131b32a9d1952c0a5e83702a7d245409e8f7c6f9d1952c051460147a7d24540ebcd03b39d1952c0d4241d8aa7d2454026a199cc9d1952c0da571ea4a7d24540503750e09d1952c0398e69b7a7d2454074b10eec9d1952c05d0828c3a7d24540bb74dda59e1952c06e2b627da8d24540c6ee4cb29f1952c0e6c3584ba6d24540796baa389f1952c0b18284cda5d2454055617d4da01952c0599f1793a3d245405447d801a11952c04143a44ba4d245400690ebf0a11952c03cbab65ca2d24540fd7d10139e1952c032a8db7e9ed245401bb1602c9d1952c09639025da0d24540851964dc9e1952c0e95f3711a2d245402ca3ec889e1952c0d608b3bfa2d2454002243f879e1952c02a070ec3a2d24540a9f2e2699e1952c030682101a3d2454056dd7e549e1952c06b52c02ca3d24540d931642b9e1952c0e226fe83a3d24540",-72.40028107333335,43.64565604)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.8,2.8,-0.2,8.9,0,6.2)
    s.roof_gable(-8.8,2.8,-0.2,8.9,6.2,9.4,axis='u')
    s.walls(-10.4,12.8,-17.3,-9.4,0,4.4)
    s.roof_gable(-10.4,12.8,-17.3,-9.4,4.4,6.3,axis='u')
    # stage-2 identity/openings
    W(((-8.8,-0.2),(2.8,-0.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((2.8,8.9),(-8.8,8.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.0)
    W(((-8.8,8.9),(-8.8,-0.2)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((2.8,-0.2),(2.8,8.9)),[0.167, 0.5, 0.833],1.05,1.0,3.0)
    W(((-8.8,-0.2),(2.8,-0.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.9,5.9)
    W(((2.8,8.9),(-8.8,8.9)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,3.9,5.9)
    W(((-8.8,8.9),(-8.8,-0.2)),[0.167, 0.5, 0.833],1.05,3.9,5.9)
    W(((2.8,-0.2),(2.8,8.9)),[0.167, 0.5, 0.833],1.05,3.9,5.9)
    W(((-10.4,-17.3),(12.8,-17.3)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,0.9,2.7)
    W(((12.8,-9.4),(-10.4,-9.4)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,0.9,2.7)
    W(((-10.4,-9.4),(-10.4,-17.3)),[0.25, 0.75],1.05,0.9,2.7)
    W(((12.8,-17.3),(12.8,-9.4)),[0.25, 0.75],1.05,0.9,2.7)
    W(((-10.4,-17.3),(12.8,-17.3)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,3.4,4.2)
    W(((12.8,-9.4),(-10.4,-9.4)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,3.4,4.2)
    W(((-10.4,-9.4),(-10.4,-17.3)),[0.25, 0.75],1.05,3.4,4.2)
    W(((12.8,-17.3),(12.8,-9.4)),[0.25, 0.75],1.05,3.4,4.2)
    s.win(((-8.8,-0.2),(2.8,-0.2)),0.5,1.25,0.25,2.85,'door')
    for u in (-7,1): s.chimney(u,4.3,8.8,10.4,w=0.8,mat='wall')
    # stage-3 materials/refinement
    s.band(-8.8,2.8,-0.2,8.9,5.7,6.2,mat='trim',off=0.09)
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: ell connected by hyphen; mixed brick/wood ell; relieving arches
    s.walls(-6.0,0.5,-9.4,-0.2,0,4.0)  # connecting hyphen (no floating bridge)
    s.roof_gable(-6.0,0.5,-9.4,-0.2,4.0,5.9,axis='v')
    W(((-6.0,-9.4),(-6.0,-0.2)),[0.3,0.7],1.0,0.9,2.8)
    W(((0.5,-0.2),(0.5,-9.4)),[0.3,0.7],1.0,0.9,2.8)
    s.box(2.0,12.8,-17.48,-17.3,0,4.4,mat='trim')  # wood-frame ell section, clapboard
    s.box(2.0,12.8,-9.58,-9.4,0,4.4,mat='trim')
    s.box(12.8,12.98,-17.3,-9.4,0,4.4,mat='trim')
    for t in (0.25,0.5,0.75):
        s.win(((2.0,-17.5),(12.8,-17.5)),t,1.05,0.9,2.7)
        s.win(((12.8,-9.6),(2.0,-9.6)),t,1.05,0.9,2.7)
    s.band(-10.4,12.8,-17.3,-9.4,4.05,4.4,mat='trim',off=0.09)
    for seg in (((-8.8,8.9),(-8.8,-0.2)),((2.8,-0.2),(2.8,8.9))):
        for t in (0.3,0.5,0.7):  # three centered brick relieving arches, gable ends
            s.win(seg,t,1.15,6.3,7.9,'arch',mat='wall')
    for t in (0.3,0.5,0.7):
        s.win(((-8.8,-0.2),(2.8,-0.2)),t,1.15,5.0,6.05,'arch',mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.4m; Overture height 9.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
