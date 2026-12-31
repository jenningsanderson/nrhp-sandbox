#!/usr/bin/env python3
"""St. Pauls's Episcopal Church (01000214), Royalton, Windsor County, VT.
Evidence: 1836 vernacular Gothic Revival church, rectangular front-gable 1.5-story, 3x3 bays, white clapboard, standing-seam metal roof, fieldstone foundation (Section 7).
Evidence: Projecting 3-story central bell tower, flat bracketed roof, trinity window, louvered Gothic arches at bell chamber, entrance in tower.
Evidence: Tall 4x8ft windows, stained glass sides/front, large 6x12ft chancel window rear; brick chimney near south ridge end. Photos viewed.
Match: weak-assumptive defensible: nearest footprint 8.7m, 17.2x8.6m rectangle matching 3x3-bay church; tower modelled projecting from footprint front. Chosen 0b189eac-e409-4545-b5d0-6bc6c9eed921 score 31.3 dist 8.7m.
Footprint problem: assumptive match (score 31.3); footprint excludes projecting tower, added per Section 7 and flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -59.1 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate),
stage-5 fix round (judge HELD; pending re-judge)."""
import sys
from pathlib import Path
REF="01000214"; NAME="St. Pauls's Episcopal Church"; GERS="0b189eac-e409-4545-b5d0-6bc6c9eed921"
ANG=-59.1; EAVE=4.6; TOTAL=7.4
WALL=[0.96, 0.95, 0.92]; ROOF=[0.45, 0.47, 0.46]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-72.54629912499999, 43.8154574)
FOOTPRINTS=[
 {'gersId': '0b189eac-e409-4545-b5d0-6bc6c9eed921', 'version': 2, 'outline': [[-72.546307, 43.8155436], [-72.5464002, 43.8155037], [-72.5462913, 43.8153712], [-72.546198, 43.8154111], [-72.546307, 43.8155436]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000dba4a2b1f62252c0263b91bb63e84540c8618b38f82252c02da2dc6c62e84540b7e5c86ff62252c0d60c5f155ee8454000c974e8f42252c0cfa513645fe84540dba4a2b1f62252c0263b91bb63e84540",-72.54629912499999,43.8154574)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.6,8.6,-4.3,4.3,0,4.6)
    s.roof_gable(-8.6,8.6,-4.3,4.3,4.6,7.4,axis='u')
    # stage-2 identity/openings
    W(((-8.6,-4.3),(8.6,-4.3)),[0.167, 0.5, 0.833],1.05,1.0,3.6)
    W(((8.6,4.3),(-8.6,4.3)),[0.167, 0.5, 0.833],1.05,1.0,3.6)
    W(((-8.6,4.3),(-8.6,-4.3)),[0.167, 0.5, 0.833],1.05,1.0,3.6)
    W(((8.6,-4.3),(8.6,4.3)),[0.167, 0.5, 0.833],1.05,1.0,3.6)
    s.win(((8.6,-4.3),(8.6,4.3)),0.5,1.25,0.25,2.85,'door')
    s.box(8.6,10.6,-1.6,1.6,0,8.6,mat='wall'); s.box(8.4,10.8,-1.8,1.8,8.6,9.0,mat='roof')
    for t in (0.25,0.5,0.75): s.win(((10.6,-1.6),(10.6,1.6)),t,0.7,6.4,8.2,'arch')
    s.win(((10.6,-1.6),(10.6,1.6)),0.5,1.0,4.6,6.0,'arch')
    # stage-3 materials/refinement
    s.band(-8.6,8.6,-4.3,4.3,4.2,4.6,mat='trim',off=0.08); s.chimney(-6,0,6.8,8.2,w=0.6,mat='roof')
    def tri(mat,a,b,c):  # pediment/gable triangle in u/v/h coords
        s.B.g.triangle(mat,P(T(a[0],a[1]),a[2]),P(T(b[0],b[1]),b[2]),P(T(c[0],c[1]),c[2]))
    # stage-5: entrance door in tower + bracketed hood/roof, rear chancel window
    s.win(((10.6,-1.6),(10.6,1.6)),0.5,1.2,0.15,2.7,'door')
    s.box(10.6,11.35,-1.15,1.15,2.85,3.05,mat='roof')
    s.brackets(((10.85,-1.0),(10.85,1.0)),2.85,n=4)
    s.brackets(((10.7,-1.6),(10.7,1.6)),8.6,n=6)
    s.brackets(((8.7,-1.7),(10.5,-1.7)),8.6,n=5); s.brackets(((8.7,1.7),(10.5,1.7)),8.6,n=5)
    s.win(((-8.6,4.3),(-8.6,-4.3)),0.5,1.85,1.0,4.65,'gothic')  # 6x12ft chancel window
    for seg in (((-8.6,-4.3),(8.6,-4.3)),((8.6,4.3),(-8.6,4.3))):
        for t in (0.167,0.5,0.833): s.win(seg,t,1.1,1.0,3.7,'gothic')  # tall stained glass
    s.steps(((10.6,-1.6),(10.6,1.6)),0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/ridge 7.4m, tower 9.0m from 1.5 stories + 3-story tower; Overture height 7.1m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
