#!/usr/bin/env python3
"""Socialist Labor Party Hall (98001267), Barre City, Washington County, VT.
Evidence: Socialist Labor Party Hall 1900: 2.5-story red brick structure 50x108ft rectangular, running bond, exposed half-story brick basement, granite foundation, granite front stairs/sills/carved medallion, corbeled brick cornice/fanlight (Section 7).
Evidence: Two sections: two-story flat-roofed front portion 50x25ft, seven bays, centre entrance up eight granite steps, double-leaf five-panel door with segmental fanlight; single-story gambrel-roofed rear hall projection, asphalt shingles.
Evidence: Wide molded wood cornice; concrete loading dock southwest later. Gambrel approximated as steep gable, flagged.
Match: confident (point-in-footprint + polygon + named, score 145). Chosen 6832a0f8-72c5-4ca6-a3eb-3e615bdc9861 score 145.0 dist 0.0m.
Footprint problem: gambrel roof approximated; footprint exact rectangle
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -50.0 deg.
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent stage-3 judge's largest discrepancy (see JUDGE.md); pending independent re-judge, no score claimed."""
import sys
from pathlib import Path
REF="98001267"; NAME='Socialist Labor Party Hall'; GERS="6832a0f8-72c5-4ca6-a3eb-3e615bdc9861"
ANG=-50.0; EAVE=8.8; TOTAL=9.4
WALL=[0.55, 0.3, 0.22]; ROOF=[0.4, 0.4, 0.42]; ACCENT=[0.18, 0.22, 0.26]; TEXTURE="brick"
ANCHOR=(-72.50679235, 44.198819825)
FOOTPRINTS=[
 {'gersId': '6832a0f8-72c5-4ca6-a3eb-3e615bdc9861', 'version': 1, 'outline': [[-72.5069912, 44.1988889], [-72.5067331, 44.1986672], [-72.5065935, 44.1987507], [-72.5068516, 44.1989725], [-72.5069912, 44.1988889]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
PANEL=[True,1.8]; install_panelization(Builder,PANEL)  # panelized walls/openings: painter renderers mis-sort single-quad walls over windows
PTS=footprint_from_wkb("0103000000010000000500000007d7378b722052c0ca840431751946403f13ab506e2052c0da6443ed6d1946406fb724076c2052c04f47b6a970194640387bb141702052c0d5264eee7719464007d7378b722052c0ca84043175194640",-72.50679235,44.198819825)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-16.1,-8.5,-7.2,7.2,0,8.8)
    s.box(-16.1,-8.5,-7.2,7.2,8.8,9.4,mat='roof')
    s.walls(-8.5,16.1,-7.2,7.2,0,5.2)
    # gambrel rear roof: steep lower slopes, shallow upper slopes, gable ends
    for (v0,h0,v1,h1) in ((-7.45,5.2,-4.7,7.7),(-4.7,7.7,0,8.85),(7.45,5.2,4.7,7.7),(4.7,7.7,0,8.85)):
        s.B.roof_quad('roof',(s.T(-8.7,v0),h0),(s.T(16.3,v0),h0),(s.T(16.3,v1),h1),(s.T(-8.7,v1),h1))
    for u in (-8.5,16.1):
        s.B.g.triangle('wall',__import__('sculpt_lib').P(s.T(u,-7.2),5.2),__import__('sculpt_lib').P(s.T(u,7.2),5.2),__import__('sculpt_lib').P(s.T(u,0),8.85))
    # stage-2 identity/openings
    W(((-16.1,-7.2),(-8.5,-7.2)),[0.167, 0.5, 0.833],1.05,1.4,4.0)
    W(((-8.5,7.2),(-16.1,7.2)),[0.167, 0.5, 0.833],1.05,1.4,4.0)
    W(((-16.1,7.2),(-16.1,-7.2)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.4,4.0)
    W(((-8.5,-7.2),(-8.5,7.2)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,1.4,4.0)
    W(((-16.1,-7.2),(-8.5,-7.2)),[0.167, 0.5, 0.833],1.05,5.4,8.0)
    W(((-8.5,7.2),(-16.1,7.2)),[0.167, 0.5, 0.833],1.05,5.4,8.0)
    W(((-16.1,7.2),(-16.1,-7.2)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,5.4,8.0)
    W(((-8.5,-7.2),(-8.5,7.2)),[0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929],1.05,5.4,8.0)
    W(((-8.5,-7.2),(16.1,-7.2)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,1.2,3.8)
    W(((16.1,7.2),(-8.5,7.2)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.05,1.2,3.8)
    W(((-8.5,7.2),(-8.5,-7.2)),[0.25, 0.75],1.05,1.2,3.8)
    W(((16.1,-7.2),(16.1,7.2)),[0.25, 0.75],1.05,1.2,3.8)
    s.win(((-16.1,7.2),(-16.1,-7.2)),0.5,1.25,0.25,2.85,'door')
    s.steps(((-16.1,7.2),(-16.1,-7.2)),0.5,w=2.6,top=1.1,n=6)
    s.win(((-16.1,7.2),(-16.1,-7.2)),0.5,1.9,1.1,4.2,'door')
    s.win(((-16.1,7.2),(-16.1,-7.2)),0.5,1.7,5.6,8.2)
    s.box(-17.15,-16.1,-1.7,1.7,8.35,9.55,mat='trim')  # cornice cap block
    # stage-3 materials/refinement
    s.band(-16.1,-8.5,-7.2,7.2,8.35,8.8,mat='trim',off=0.12); s.band(-16.1,16.1,-7.2,7.2,0,1.5,mat='trim',off=0.08)
    s.chimney(12,0,7.8,9.6,w=0.85,mat='wall')

    # stage-5: corbeled cornice, medallion, segmental fanlight, granite stair
    s.brackets(((-16.35,7.2),(-16.35,-7.2)),8.3,n=14); s.band(-16.1,-8.5,-7.2,7.2,7.95,8.35,mat='wall',off=0.18)  # corbeled cornice
    s.win(((-16.1,7.2),(-16.1,-7.2)),0.5,1.15,6.9,8.05,'disc')  # carved medallion
    s.win(((-16.1,7.2),(-16.1,-7.2)),0.5,2.1,3.55,4.75,'arch')  # segmental fanlight over doors
    s.steps(((-16.1,7.2),(-16.1,-7.2)),0.5,w=3.4,top=1.15,n=8)  # eight granite steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Front eave 8.8m flat, rear hall ridge 8.6m; Overture height 8.2m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
