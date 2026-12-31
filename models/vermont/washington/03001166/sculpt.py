#!/usr/bin/env python3
"""Union Co-operative Store Bakery (03001166), Barre, Washington County, VT.
Evidence: 1913 1.5-story 3x3-bay gable-front brick bakery, c.38x48ft overall, asphalt roof, concrete foundation, shed canopy on ornate wooden brackets across front (Section 7).
Evidence: Flat-roof 2x3-bay brick side addition (1916-25) with canted rear corner; splayed-arch lintels; boarded single-pane/double-hung windows; small square louvered vent in front gable.
Evidence: Southwest side later 10x10ft overhead garage door flanked by elevated windows. Photos viewed.
Match: confident (nearest footprint 3.3m; adjacent named Socialist Labor Party Hall footprint rejected). Chosen 8a70d909-33d9-4837-84f3-e39a88c4a674 score 36.7 dist 3.3m.
Footprint problem: none major: footprint L-plan matches main block + flat-roof addition
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -45.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="03001166"; NAME='Union Co-operative Store Bakery'; GERS="8a70d909-33d9-4837-84f3-e39a88c4a674"
ANG=-45.7; EAVE=4.6; TOTAL=7.0
WALL=[0.47, 0.24, 0.18]; ROOF=[0.32, 0.31, 0.3]; ACCENT=[0.14, 0.17, 0.2]; TEXTURE="brick"
ANCHOR=(-72.50659221818182, 44.19851553636364)
FOOTPRINTS=[
 {'gersId': '8a70d909-33d9-4837-84f3-e39a88c4a674', 'version': 1, 'outline': [[-72.5064552, 44.1984861], [-72.5065137, 44.1985292], [-72.506469, 44.1985603], [-72.5065477, 44.1986183], [-72.5066491, 44.1985476], [-72.5066603, 44.1985559], [-72.5067042, 44.1985253], [-72.5066905, 44.1985152], [-72.5066977, 44.1985102], [-72.5065643, 44.1984116], [-72.5065627, 44.1984112], [-72.5064552, 44.1984861]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000e83812c3692052c0f41a16fe67194640761e70b86a2052c089a6a2676919464005dcf3fc692052c05864856c6a1946404c570b476b2052c08d710f536c19464010c358f06c2052c08259fc016a1946409eab521f6d2052c0c4769c476a194640bcef73d76d2052c0dc76eb466919464069acfd9d6d2052c024e131f268194640579d30bc6d2052c0127640c8681946408d74ab8c6b2052c0d292228d65194640e777f5856b2052c07f94c78965194640e83812c3692052c0f41a16fe67194640",-72.50659221818182,44.19851553636364)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="arch"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-5.6,3.3,-6.4,10.5,0,4.6)
    s.roof_gable(-5.6,3.3,-6.4,10.5,4.6,7.0,axis='v')
    s.walls(3.3,10,-6.4,5.5,0,3.6)
    BX(3.3,10,-6.4,5.5,3.6,3.9,mat='roof')
    # stage-2 identity/openings
    W(((-5.6,-6.4),(3.3,-6.4)),[0.167, 0.5, 0.833],1.3,1.2,3.4)
    W(((3.3,10.5),(-5.6,10.5)),[0.167, 0.5, 0.833],1.3,1.2,3.4)
    W(((-5.6,10.5),(-5.6,-6.4)),[0.167, 0.5, 0.833],1.3,1.2,3.4)
    W(((3.3,-6.4),(3.3,10.5)),[0.167, 0.5, 0.833],1.3,1.2,3.4)
    W(((3.3,-6.4),(10,-6.4)),[0.167, 0.45],1.3,1.0,3.0)
    W(((10,5.5),(3.3,5.5)),[0.167, 0.5, 0.833],1.3,1.0,3.0)
    W(((3.3,5.5),(3.3,-6.4)),[0.25, 0.75],1.3,1.0,3.0)
    W(((10,-6.4),(10,5.5)),[0.25, 0.75],1.3,1.0,3.0)
    s.win(((-5.6,-6.4),(3.3,-6.4)),0.45,1.25,0.25,2.85,'door')
    BX(-4.5,2.2,-7.6,-6.4,3.1,3.35,mat='roof')
    s.brackets(((-4.5,-7.45),(2.2,-7.45)),3.12,n=7)
    s.win(((-5.6,-6.4),(3.3,-6.4)),0.5,1.15,5.0,6.25)
    s.win(((3.3,-6.4),(10,-6.4)),0.72,2.0,0.15,2.9,'door')
    # stage-3 materials/refinement
    s.band(-5.6,3.3,-6.4,10.5,4.25,4.6,mat='trim',off=0.08); s.chimney(0,8,6.2,7.8,w=0.7,mat='wall')
    # stage-5 judge fix: bracketed shed canopy (no posts), flat-roof addition
    # parapet, splayed-arch sash throughout, garage door clear of windows
    s.band(3.3,10,-6.4,5.5,3.5,3.95,mat='trim',off=0.1)
    BX(-4.7,2.4,-7.75,-6.35,3.08,3.34,mat='roof')
    for u in (-4.3,-2.6,-0.9,0.8,2.1):
        BX(u-0.09,u+0.09,-7.7,-6.45,2.62,3.1,mat='trim')
    s.steps(((-5.6,-6.4),(3.3,-6.4)),0.45,w=1.8,top=0.35,n=2)
    s.band(-5.6,3.3,-6.4,10.5,0,0.55,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/ridge 7.0m from 1.5 stories + photos; Overture height 5.5m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
