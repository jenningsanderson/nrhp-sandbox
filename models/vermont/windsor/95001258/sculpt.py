#!/usr/bin/env python3
"""Johnson, Wales N., House (95001258), Woodstock, Windsor County, VT.
Evidence: 2.5-story 5x2-bay vernacular Queen Anne/Italianate house, attached 1.5-story wing/ell/former carriage barn + new one-story ell/garage (Section 7).
Evidence: Balloon frame ashlar foundation clapboard, decorative shingles/vergeboards gables, wood shingle gable roof center front peaked dormer twin brick ridge chimneys.
Evidence: Italianate porch chamfered bracketed posts scroll balustrade pedimented central entrance wrapping flank/gable. Photos viewed.
Match: confident-ish (named, 6.7m, score 48.8) but footprint 812m2 merged house+wings+garage. Chosen 035c04b2-8635-4e32-b1e6-1686ae1dc02d score 48.8 dist 6.7m.
Footprint problem: merged/complex footprint; main + wing sub-blocks inside footprint, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -8.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings,
stage-3 candidate judged HELD; stage-5 fix round applied
(pending independent re-judge, no self-score)."""
import sys
from pathlib import Path
REF="95001258"; NAME='Johnson, Wales N., House'; GERS="035c04b2-8635-4e32-b1e6-1686ae1dc02d"
ANG=-8.6; EAVE=7.0; TOTAL=10.6
WALL=[0.92, 0.9, 0.85]; ROOF=[0.52, 0.46, 0.4]; ACCENT=[0.42, 0.52, 0.48]; TEXTURE="clapboard"
ANCHOR=(-72.54956962, 43.612161029999996)
FOOTPRINTS=[
 {'gersId': '035c04b2-8635-4e32-b1e6-1686ae1dc02d', 'version': 1, 'outline': [[-72.5493524, 43.6123516], [-72.5495243, 43.6123705], [-72.5495699, 43.6121523], [-72.5498846, 43.6121868], [-72.5499112, 43.6120597], [-72.5495985, 43.6120254], [-72.5495912, 43.6120603], [-72.5494519, 43.6120451], [-72.5494234, 43.6121812], [-72.5493888, 43.6121774], [-72.5493524, 43.6123516]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000aafef796282352c09ed3878961ce4540de36f8672b2352c08044132862ce45406cd73a272c2352c0e955ae015bce4540bd642d4f312352c07e8516235cce454010edbebe312352c08c59e5f857ce454090db2f9f2c2352c021a92ad956ce4540d78a91802c2352c009d7edfd57ce4540674e4d382a2352c0aa166c7e57ce45400eaac3c0292352c0ef9c1cf45bce45407a32a42f292352c0d72c3cd45bce4540aafef796282352c09ed3878961ce4540",-72.54956962,43.612161029999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing (footprint-rooted)
    s.walls(-25.6,0.1,-15.2,-1.0,0,7.0)
    s.roof_gable(-25.6,0.1,-15.2,-1.0,7.0,10.6,axis='u')
    s.walls(0.1,14.2,-11.3,23.4,0,5.8)
    s.roof_gable(0.1,14.2,-11.3,23.4,5.8,8.8,axis='v')
    # openings / identity features
    W(((-25.6,-15.2),(0.1,-15.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((0.1,-1.0),(-25.6,-1.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.0,3.2)
    W(((-25.6,-1.0),(-25.6,-15.2)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((0.1,-15.2),(0.1,-1.0)),[0.167, 0.5, 0.833],1.05,1.0,3.2)
    W(((-25.6,-15.2),(0.1,-15.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.7)
    W(((0.1,-1.0),(-25.6,-1.0)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.2,6.7)
    W(((-25.6,-1.0),(-25.6,-15.2)),[0.167, 0.5, 0.833],1.05,4.2,6.7)
    W(((0.1,-15.2),(0.1,-1.0)),[0.167, 0.5, 0.833],1.05,4.2,6.7)
    W(((0.1,-11.3),(14.2,-11.3)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((14.2,23.4),(0.1,23.4)),[0.125, 0.375, 0.625, 0.875],1.05,1.0,3.0)
    W(((0.1,23.4),(0.1,-11.3)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.0,3.0)
    W(((14.2,-11.3),(14.2,23.4)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,1.0,3.0)
    W(((0.1,-11.3),(14.2,-11.3)),[0.125, 0.375, 0.625, 0.875],1.05,3.9,5.6)
    W(((14.2,23.4),(0.1,23.4)),[0.125, 0.375, 0.625, 0.875],1.05,3.9,5.6)
    W(((0.1,23.4),(0.1,-11.3)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,3.9,5.6)
    W(((14.2,-11.3),(14.2,23.4)),[0.083, 0.25, 0.417, 0.583, 0.75, 0.917],1.05,3.9,5.6)
    s.win(((-25.6,-15.2),(0.1,-15.2)),0.5,1.25,0.25,2.85,'door')
    # materials / refinement
    s.band(-25.6,0.1,-15.2,-1.0,6.5,7.0,mat='trim',off=0.1)

    # stage-5 fix: house partition, wraparound porch, dormer, barn wing
    s.walls(-19.2,-6.4,-15.35,-7.0,0,7.0)
    s.roof_gable(-19.2,-6.4,-15.35,-7.0,7.0,10.6,axis='u',over=0.24)
    for t in (0.12,0.31,0.69,0.88):
        for h0,h1 in ((1.0,3.2),(4.2,6.7)):
            s.win(((-19.2,-15.38),(-6.4,-15.38)),t,0.98,h0,h1)
    s.win(((-19.2,-15.38),(-6.4,-15.38)),0.5,1.3,0.2,3.15,'door')
    s.win(((-19.2,-15.38),(-6.4,-15.38)),0.5,1.0,4.2,6.7)
    s.box(-20.9,-4.7,-17.15,-15.35,3.35,3.65,mat='roof')
    s.box(-20.9,-19.2,-15.35,-7.0,3.35,3.65,mat='roof')
    s.box(-6.4,-4.7,-15.35,-7.0,3.35,3.65,mat='roof')
    for i in range(7):
        u=-20.4+i*2.55
        s.box(u-0.16,u+0.16,-17.05,-16.73,0,3.35,mat='trim')
    for v in (-13.5,-10.5,-7.6):
        s.box(-20.75,-20.43,v-0.16,v+0.16,0,3.35,mat='trim')
        s.box(-5.05,-4.73,v-0.16,v+0.16,0,3.35,mat='trim')
    s.rail(((-20.7,-16.95),(-4.9,-16.95)),0.15,1.05,n=30)
    s.rail(((-20.6,-15.2),(-20.6,-7.3)),0.15,1.05,n=14)
    s.rail(((-4.9,-15.2),(-4.9,-7.3)),0.15,1.05,n=14)
    s.brackets(((-20.7,-17.1),(-4.9,-17.1)),3.35,n=24)
    s.roof_gable(-14.6,-11.0,-17.5,-15.35,3.65,5.35,axis='v',gable='trim',over=0.14)
    s.win(((-14.6,-17.58),(-11.0,-17.58)),0.5,0.85,4.05,4.9,'disc')
    s.dormer(-12.8,-15.0,'S',7.55,w=1.9,h=2.3,depth=1.9)
    for u in (-19.22,-6.38):
        s.box(u-0.1,u+0.1,-13.6,-8.8,6.85,9.7,mat='accent')
        s.brackets(((u,-13.5),(u,-8.9)),6.85,n=8)
    for u in (-16.4,-9.2): s.chimney(u,-11.15,9.9,11.9,w=0.85,mat='accent')
    s.box(0.1,14.2,-11.45,23.55,0,5.8,mat='trim')
    s.roof_gable(0.1,14.2,-11.3,23.4,5.8,8.8,axis='v',gable='trim')
    for t in (0.16,0.38,0.62,0.84):
        s.win(((0.1,-11.5),(14.2,-11.5)),t,0.95,1.0,3.0)
        s.win(((14.24,-11.3),(14.24,23.4)),t,0.95,1.0,3.0)
    s.box(5.2,9.1,-11.62,-11.42,0.2,3.9,mat='accent')
    for i in range(4):
        s.box(5.2+i*0.95,5.52+i*0.95,-11.7,-11.6,0.5+i*0.82,0.78+i*0.82,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.6m; Overture height 2.4m ML error ignored.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
