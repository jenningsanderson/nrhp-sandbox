#!/usr/bin/env python3
""" Moffatt--Ladd House (68000010), 154 Market St., Portsmouth.
Evidence read/viewed: NPS nomination Text Section 7/description + photos (see README). 1763 Moffatt-Ladd, 3-story late Georgian ~42ft square, wood frame clapboard, quoins, 3 end chimneys, main facade 5 bays, 1st segmental pediments, 2nd swan-neck pediments, 3rd reduced windows against elaborate cornice, hip roof cut flat deck captain's walk balustrade urn finials, garden flat arches rusticated voussoirs, counting house right 1810 (separate candidate, not modelled). Photos viewed front/garden: pale 3-story 5-bay, hip, chimneys, fence.
MATCH: confident: top score93.7 dist1.3 area329.7; footprint main square u-8.5..8.3 v-3..10.3 plus SW rear ell tail v-22.5..-3 modelled lower; counting-house candidate 72.0m2 rejected as separate building. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -45deg, front facade at +v unless noted in dimensions. Stage 3 of 3 in rounds/.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="68000010"; NAME="Moffatt--Ladd House"; GERS="dea37a15-bb9b-483d-b1ed-37e11e658c39"
ANG=-45; EAVE=10.2; TOTAL=13.0
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.45, 0.4, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-70.7585421000,43.0788394000)
FOOTPRINTS=[{'gersId': 'dea37a15-bb9b-483d-b1ed-37e11e658c39', 'version': 3, 'outline': [[-70.7585232, 43.0789579], [-70.7586418, 43.0788749], [-70.7585513, 43.0788059], [-70.758723, 43.0786858], [-70.7586727, 43.0786474], [-70.7583824, 43.0788504], [-70.7584484, 43.0789008], [-70.7584616, 43.0789108], [-70.7584745, 43.0789207], [-70.7585232, 43.0789579]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000007750e4a48bb051c06321df4a1b8a45403b1856968db051c0d6fc9d92188a4540a675c01a8cb051c0ad9dcd4f168a454046eee9ea8eb051c06ed45460128a45408eb7f0178eb051c02d75351e118a45402b77555689b051c065a318c5178a4540076d286b8ab051c06ad0e16b198a454066d185a28ab051c08ea6c4bf198a45406616a1d88ab051c01cbdd0121a8a45407750e4a48bb051c06321df4a1b8a4540",-70.7585421000,43.0788394000)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-6.4,6.4,-2.8,10.1,0,EAVE)  # ~42 ft square main block (stage5; was 15.2 m wide)
    s.roof_hip(-6.4,6.4,-2.8,10.1,EAVE,12.6,4.4,over=0.4)
    s.walls(1.5,6.2,-14.5,-2.8,0,5.6)  # rear ell shrunk so it no longer dominates
    s.roof_gable(1.5,6.2,-14.5,-2.8,5.6,7.6,axis='v',over=0.3)
    s.box(-3.4,3.4,0.2,7.0,12.35,12.65,mat='roof')

    F=((-6.4,10.1),(6.4,10.1)); Bk=((6.2,-14.5),(1.5,-14.5)); E=((6.4,-2.8),(6.4,10.1)); W=((-6.4,10.1),(-6.4,-2.8)); G=((1.5,-2.8),(-6.4,-2.8))
    for t in (0.25,0.55,0.85): s.win(G,t,1.05,0.9,3.4,'arch')  # garden rusticated arches
    s.win(F,0.5,1.5,0.5,3.2,'door')
    for t in (0.1,0.3,0.7,0.9):
        s.win(F,t,1.05,1.0,3.5); s.win(F,t,1.05,4.4,7.1)
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(F,t,0.95,7.9,9.8)
    s.win(F,0.5,1.05,4.4,7.1)
    for t in (0.25,0.55,0.85):
        s.win(E,t,1.0,1.0,3.5); s.win(E,t,1.0,4.4,7.1); s.win(W,t,1.0,1.0,3.5); s.win(W,t,1.0,4.4,7.1)
    for t in (0.3,0.7): s.win(Bk,t,1.0,1.0,3.2); s.win(Bk,t,1.0,3.9,5.9)

    s.band(-6.4,6.4,-2.8,10.1,9.75,10.2,mat='trim',off=0.12)
    s.brackets(((-6.4,10.45),(6.4,10.45)),10.15,n=14)
    for u in (-6.25,6.25):
        for v in (-2.65,9.95): s.box(u-0.28,u+0.28,v-0.28,v+0.28,0,10.2,mat='trim')
    for t in (0.1,0.3,0.7,0.9):
        u=-6.4+12.8*t; s.box(u-0.75,u+0.75,10.1,10.42,3.62,3.9,mat='trim'); s.box(u-0.75,u+0.75,10.1,10.42,7.22,7.55,mat='trim')
    # three end chimneys, all on the main block (third was on the ell)
    s.chimney(-5.6,0.8,9.5,13.4,w=1.0,mat='accent'); s.chimney(-5.6,6.6,9.5,13.4,w=1.0,mat='accent'); s.chimney(5.6,3.6,9.5,13.4,w=1.0,mat='accent')
    s.rail(((-3.4,7.0),(3.4,7.0)),12.65,13.25,n=12); s.rail(((-3.4,0.2),(3.4,0.2)),12.65,13.25,n=12)
    s.rail(((-3.4,0.2),(-3.4,7.0)),12.65,13.25,n=12); s.rail(((3.4,7.0),(3.4,0.2)),12.65,13.25,n=12)
    s.steps(F,0.5,w=2.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.2m/total 13.0m from nomination storeys/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
