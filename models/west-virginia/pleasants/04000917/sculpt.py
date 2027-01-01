#!/usr/bin/env python3
"""Pleasants County Courthouse (301 Court Ln., St. Marys).
Evidence: 1924 Neo-Classical Revival courthouse, 301 Court Lane: two stories, flat roof, brick on sandstone foundation, full-height pedimented front (NW) portico on four tapering fluted Doric columns reached by wide sandstone steps, basement entrances flanking, five 1/1 sash each side of centred entrance and eleven above, brick string/toothed courses at parapet, plain metal parapet cap. Photo 1 viewed: portico left-centre, long brick facade, 3-bay side elevation, basement windows below watertable.
MATCH: Top candidate score 115, point-in-footprint, Overture name exactly 'Pleasants County Courthouse', 544 m2 rectangle 29.1x18.8 m, margin 98 over next. Identity verified vs address/name; no merge (jail annex behind is a separate footprint, noncontributing, not modelled).
Frame u at 56.1 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04000917"; NAME='Pleasants County Courthouse'; GERS="c12f7000-62d1-412b-b6ca-3991369df6cf"
ANG=56.1; EAVE=8.6; TOTAL=10.6
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.14, 0.17, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-81.20444284999999, 39.3887752)
FOOTPRINTS=[
 {'gersId': 'c12f7000-62d1-412b-b6ca-3991369df6cf', 'version': 2, 'outline': [[-81.2044398, 39.388931], [-81.2046277, 39.3887131], [-81.2044459, 39.3886194], [-81.204258, 39.3888373], [-81.2044398, 39.388931]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000dc0ab8a154d54c046b3b27dc8b14340c4d6c79e184d54c06d03d259c1b14340489341a4154d54c0abcbce47beb14340917c2590124d54c0837baf6bc5b143400dc0ab8a154d54c046b3b27dc8b14340",-81.20444284999999,39.3887752)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-14.8,14.8,-9.6,7.4,0,0.9,mat='trim')  # sandstone foundation/basement plinth
    s.walls(-14.6,14.6,-9.4,7.2,0.9,8.6)  # two-story brick rectangle, front wall set back for portico
    s.box(-14.6,14.6,-9.4,7.2,8.45,8.65,mat='roof')  # flat roof
    s.walls(-14.6,14.6,-9.4,7.2,8.6,9.0,sides='EWN')  # parapet (front parapet behind pediment)
    s.box(-4.6,4.6,7.2,9.4,8.6,9.0,mat='trim')  # portico entablature block
    s.roof_gable(-4.6,4.6,7.0,9.6,9.0,10.6,axis='v',over=0.15,mat='trim',gable='trim')  # pediment, ridge front-back
    # openings/features

    for u in (-3.9,-1.3,1.3,3.9): s.column(u,9.0,0.9,8.6,r=0.34)  # four Doric portico columns
    W(((-14.6,7.2),(14.6,7.2)),[0.08,0.16,0.24,0.32,0.40,0.60,0.68,0.76,0.84,0.92],1.05,2.0,4.3)  # five sash each side of entrance, 1st floor
    W(((-14.6,7.2),(14.6,7.2)),[0.06,0.14,0.22,0.30,0.38,0.50,0.62,0.70,0.78,0.86,0.94],1.05,5.2,7.6)  # eleven sash, 2nd floor
    W(((-14.6,7.2),(14.6,7.2)),[0.5],1.9,0.9,3.9,'door')  # centred entrance under portico
    W(((-14.6,-9.4),(14.6,-9.4)),[0.1,0.25,0.4,0.6,0.75,0.9],1.05,2.0,4.3); W(((-14.6,-9.4),(14.6,-9.4)),[0.1,0.25,0.4,0.6,0.75,0.9],1.05,5.2,7.6)  # rear symmetrical sash
    for seg in [((-14.6,-9.4),(-14.6,7.2)),((14.6,7.2),(14.6,-9.4))]:
        W(seg,[0.22,0.5,0.78],1.05,2.0,4.3); W(seg,[0.22,0.5,0.78],1.05,5.2,7.6)  # 3-bay side elevations (photo)
    W(((-14.6,7.2),(14.6,7.2)),[0.14,0.26,0.38,0.62,0.74,0.86],0.9,0.15,0.85)  # basement windows below watertable
    # materials/refinement

    s.band(-14.6,14.6,-9.4,7.2,0.9,1.15,mat='trim',off=0.08)  # watertable
    s.band(-14.6,14.6,-9.4,7.2,8.05,8.35,mat='trim',off=0.07)  # string/toothed brick courses at parapet
    s.band(-14.6,14.6,-9.4,7.2,4.55,4.75,mat='trim',off=0.05)
    s.steps(((-4.6,9.4),(4.6,9.4)),0.5,w=5.5,top=0.9,n=5)  # wide sandstone steps to portico
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6 m / total 10.6 m (portico pediment) from two stories + raised basement in Section 7 and photo proportion; Overture height 6.56 m is below the two-story eave and not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
