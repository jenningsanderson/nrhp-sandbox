#!/usr/bin/env python3
"""Joslin-Faulkner-Putnam House (100006656), 150 Court St., Keene.
Evidence read/seen: NPS Text+Photos NOT digitized (placeholder PNG). Web evidence read: 1889-90 Queen Anne by Frank Leslie Smith, 14 rooms, three-story corner tower, bay windows, wrap-around porch spanning much of first story, turreted/gabled roofline, carriage house west with cupola (separate, not modelled), essentially unaltered since 1913. Wall colour not verified - muted warm gray inferred, flagged.
MATCH: Chosen top 4dcb03d2 score32.4 dist7.6m area363m2 bbox16.7x39.5m east of point; 86744d56 score31.4 dist8.6m west rejected as likely carriage house/neighbour (carriage house documented west of main). Margin tiny - identity_held. Identity: assumptive identity_held (nearest, tiny margin, carriage-house reasoning).
Frame: u at 0deg from east, v north-ish; explicit individual dimensions below, no procedural generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="100006656"; NAME='Joslin-Faulkner-Putnam House'; GERS="4dcb03d2-901d-4e4c-b018-ea7580ad9d7b"
ANG=0; EAVE=7.6; TOTAL=11.2
WALL=[0.62, 0.6, 0.52, 1]; ROOF=[0.28, 0.27, 0.27, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="clapboard"
ANCHOR=(-72.2824396857143,42.93551284285714)
FOOTPRINTS=[{'gersId': '4dcb03d2-901d-4e4c-b018-ea7580ad9d7b', 'version': 2, 'outline': [[-72.2824466, 42.9357032], [-72.282549, 42.9356967], [-72.2825344, 42.9355739], [-72.2824879, 42.9355769], [-72.2824758, 42.9354744], [-72.282509, 42.9354723], [-72.2824942, 42.9353476], [-72.2823731, 42.9353553], [-72.2823797, 42.9354109], [-72.2823451, 42.9354131], [-72.2823532, 42.9354813], [-72.2823798, 42.9354797], [-72.2823939, 42.9355985], [-72.2824339, 42.935596], [-72.2824466, 42.9357032]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000007377e79a131252c09b61591fc57745401fa16648151252c0d1bcd2e8c4774540aeff290b151252c0dfbeb3e2c077454002012148141252c05032defbc077454055ba6015141252c0631f09a0bd774540d8f4a0a0141252c02e686b8ebd774540d2938d62141252c030325c78b97745404a719f66121252c0f4d1f3b8b97745407a234e82121252c035e95b8bbb774540e5ab2ef1111252c0ff5fd09dbb774540f1fa2713121252c081c2ead9bd7745404483b982121252c034c97eccbd774540c145ddbd121252c0e4d70fb1c177454008f2a265131252c05b22179cc17745407377e79a131252c09b61591fc5774540",-72.2824396857143,42.93551284285714)
T,_th=uv_transform(ANG)
def massing(s):
 # Stage 5: refit full 39.3m N-S footprint (was ~27m span); identity margin
 # still tiny/held. Cross-gabled roof (not plain hip), bay windows added.
 s.walls(-6.0,6.0,-2.0,12.0,0,EAVE)
 s.roof_gable(-6.0,6.0,-2.0,12.0,EAVE,TOTAL,axis="v",over=0.4)
 s.roof_gable(-6.0,6.0,-2.0,5.0,EAVE,10.6,axis="u",over=0.35)  # cross gable
 s.cyl(5.5,11.0,2.6,0,10.2,mat='wall',seg=12); s.cone(5.5,11.0,3.0,10.2,13.5,mat='roof',seg=12)
 s.walls(-4.0,3.0,-18.0,-2.0,0,6.2); s.roof_gable(-4.0,3.0,-18.0,-2.0,6.2,8.8,axis="v",over=0.35)  # rear wing to footprint end
 s.walls(-6.5,1.5,12.0,19.5,0,3.8); s.roof_hip(-6.5,1.5,12.0,19.5,3.8,5.4,2.0,over=0.3)  # north 1-story lobe
 s.box(6.0,7.4,1.0,5.0,0,7.0,mat='wall'); s.pyramid(6.7,3.0,0.9,2.2,7.0,8.2,mat='roof')  # east 2-story bay
 s.box(-1.0,3.0,-3.4,-2.0,0,3.6,mat='wall'); s.pyramid(1.0,-2.7,2.2,0.9,3.6,4.7,mat='roof')  # south bay
def openings(s):
 E=((6.0,-2.0),(6.0,12.0)); W=((-6.0,12.0),(-6.0,-2.0)); N=((-6.0,12.0),(6.0,12.0))
 for t in (0.12,0.62,0.85): s.win(E,t,1.0,1.0,3.4); s.win(E,t,1.0,4.6,7.0)
 for t in (0.25,0.55,0.85): s.win(W,t,1.0,1.0,3.4); s.win(W,t,1.0,4.6,7.0)
 s.win(E,0.95,1.25,0.15,3.2,'door'); s.win(N,0.3,1.0,4.6,7.0)
 for h0 in (1.2,4.2): s.win(((7.4,1.0),(7.4,5.0)),0.5,1.4,h0,h0+2.0)
 s.win(((-1.0,-3.4),(3.0,-3.4)),0.5,1.6,1.0,3.0)
 for h0 in (1.2,4.8,8.0): s.win(((2.9,11.0),(8.1,11.0)),0.5,0.95,h0,h0+1.9,'arch')
 # Rear wing: gable end no longer blank; sides sparse regular.
 for t in (0.3,0.7): s.win(((3.0,-18.0),(-4.0,-18.0)),t,1.0,1.0,3.2); s.win(((3.0,-18.0),(-4.0,-18.0)),t,1.0,4.0,5.8)
 for t in (0.25,0.55,0.85): s.win(((3.0,-18.0),(3.0,-2.0)),t,0.95,1.0,3.2); s.win(((-4.0,-2.0),(-4.0,-18.0)),t,0.95,4.0,5.8)
 for t in (0.3,0.7): s.win(((-6.5,19.5),(1.5,19.5)),t,1.0,1.0,3.0)
def refine(s):
 s.box(6.0,8.2,-2.0,12.0,3.55,3.85,mat='roof')  # wrap porch east (bay breaks through)
 for v in (-1.5,6.0,9.0,11.5): s.column(7.95,v,0,3.55,0.14)
 s.chimney(-3.0,7.0,9.5,12.4,0.9,mat='accent'); s.chimney(2.5,-0.5,9.5,12.4,0.9,mat='accent')
 s.dormer(5.2,8.5,'E',8.4,w=1.2,h=1.5,depth=1.4); s.dormer(-5.2,8.5,'W',8.4,w=1.2,h=1.5,depth=1.4)
def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/total 11.2m roof, tower to 13.5m, from 3-story Queen Anne form; no Overture height used.',photo_credit='not digitized; web descriptions (Keene Sentinel/NH Preservation)')
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
