#!/usr/bin/env python3
"""New Hampshire Bank Building (79000207), 22--26 Market Sq., Portsmouth.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-rockingham-6).
1803 Federal bank, present form two halves: No.22 (left/north) Greek-derived Neoclassic limestone facade, pediment on unfluted engaged Ionic columns in antis, central doorway with console cornice/cartouche, second-story window above, flanking first-story windows (1903); No.26 (right/south) asymmetrical Beaux-Arts Conway granite facade, sheet-metal cornice, entrance right raised six steps with console cornice/cartouche dated 1803/1904, large first-floor window left below paired second-story openings (1904). South brick elevation ~80ft incl. one-story rear ell projecting ~13ft.
MATCH: Chosen 0e3e5e2e score44.3 dist12.3m area483.2m2 named New Hampshire National Bank; 16.6m Market Sq frontage x ~30m depth incl. rear ell converges. Rejected 4bf912c1 (5.0m, 855.9m2 retail block north-west) and 54d51b31 (1579m2 office block east) as neighbouring Market Square buildings.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -71deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000207"; NAME="New Hampshire Bank Building"; GERS="0e3e5e2e-8c6f-4d39-8125-d6f22005bc38"
ANG=-71; EAVE=8.5; TOTAL=10.2
WALL=[0.78, 0.76, 0.72, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.52, 0.32, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-70.7570471,43.0767352)
FOOTPRINTS=[{'gersId': '0e3e5e2e-8c6f-4d39-8125-d6f22005bc38', 'version': 1, 'outline': [[-70.757335, 43.0767425], [-70.7572709, 43.0766027], [-70.7569348, 43.0766849], [-70.756939, 43.076694], [-70.7569238, 43.0766978], [-70.7569795, 43.0768193], [-70.7569947, 43.0768156], [-70.7569989, 43.0768247], [-70.757335, 43.0767425]]}]
UVPTS=[(-8.39, -21.87), (7.92, -21.98), (8.23, 6.82), (7.17, 6.83), (7.17, 8.13), (-7.0, 8.22), (-7.02, 6.92), (-8.08, 6.93)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006f47382d78b051c04ddbbfb2d2894540996d5d2077b051c085a4051ece89454013cda89e71b051c06bcc90cfd0894540498446b071b051c054e6e61bd189454019a4857071b051c06b56c73bd1894540840f255a72b051c0ce99fe36d5894540b4efe59972b051c04ce9f417d5894540e9a683ab72b051c034034b64d58945406f47382d78b051c04ddbbfb2d2894540",-70.7570471,43.0767352)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: two-building split restored -- No.22 limestone (trim)
    # with enlarged pediment/Ionic antis and flat roof behind, No.26
    # Conway granite (wall, stone texture) with hip roof and sheet-
    # metal cornice; brick (accent) south/rear + half-width rear ell;
    # depth at documented ~80ft (24.4m incl. ~13ft ell) inside the
    # too-deep footprint. Windows dark 'roof'.
    s.walls(-8.2,0,-12.2,8.2,0,8.5,mat='trim')
    s.box(-8.35,0.1,-12.35,8.35,8.5,8.85,mat='roof')  # No.22 flat roof
    s.walls(0,8.2,-12.2,8.2,0,8.5)
    s.roof_hip(0,8.2,-12.2,8.2,8.5,10.2,5.0,over=0.25)  # No.26 hip roof
    # brick south elevation panel (u=8.2) + brick rear wall
    s.box(8.2,8.34,-12.2,8.2,0,8.5,mat='accent')
    s.box(-8.2,8.2,-12.34,-12.2,0,8.5,mat='accent')
    # shrunk half-width brick rear ell (south half only)
    s.walls(1.0,8.2,-16.2,-12.2,0,4.0,mat='accent')
    s.box(0.85,8.35,-16.35,-12.05,4.0,4.3,mat='roof')
    for t in (0.3,0.7): s.win(((8.34,-16.2),(8.34,-12.2)),t,0.9,1.2,3.2,mat='roof')
    # enlarged No.22 pediment + entablature
    s.roof_gable(-8.6,0.4,6.2,9.2,7.8,10.0,axis='v',over=0.15)
    s.box(-8.6,0.4,8.15,9.05,7.2,7.85,mat='trim')
    F=((-8.2,8.2),(8.2,8.2))
    s.win(F,0.25,1.5,0.4,3.6,'door')
    s.win(F,0.25,1.2,4.6,7.0,mat='roof')
    for t in (0.07,0.43): s.win(F,t,1.25,1.1,4.1,mat='roof')
    s.win(F,0.65,2.5,1.5,4.6,mat='roof')
    s.win(F,0.9,1.45,1.5,4.4,'door')
    for t in (0.58,0.72): s.win(F,t,1.05,5.3,7.6,mat='roof')
    s.win(F,0.9,0.95,5.5,7.4,mat='roof')
    # south brick side: few irregular windows, not regular bays
    for t,h0 in ((0.18,1.5),(0.42,5.3),(0.68,1.5),(0.85,5.3)):
        s.win(((8.34,8.2),(8.34,-12.2)),t,1.0,h0,h0+2.4,mat='roof')
    for u in (-7.6,-5.4,-2.8,-0.6): s.column(u,8.75,0.4,7.2,0.34)
    s.band(0.0,8.2,7.9,8.2,7.9,8.5,mat='trim',off=0.14)
    s.box(-5.15,-3.05,8.2,8.55,3.85,4.25,mat='trim')
    s.win(F,0.25,0.8,4.35,5.05,'disc',mat='roof')
    s.box(5.55,7.85,8.2,8.6,4.65,5.1,mat='trim')
    s.steps(F,0.9,w=2.4,top=1.5,n=6)
    s.band(-8.2,8.2,-12.2,8.2,0,0.8,mat='accent',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 10.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
