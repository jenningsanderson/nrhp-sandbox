#!/usr/bin/env python3
"""Tonapah Public Library (171 Central, Tonopah).
Evidence: 1906 single-story stone low hipped roof rectangular 38x28ft, shed roof front porch four box columns low frame walls screened/infilled, coursed dressed stone front random ashlar sides/rear, 'library' stone lintel tablet over entry (lettering not modelled), stone lintels/sills, pair tall double-hung flanking entry, half windows side walls for shelving, stone chimney south slope eave, cornerstones 1906/builder (survey+photo front looking west viewed).
MATCH: REASSIGNED by shape: top 89m2 thin 19x4.7m implausible; chosen 68m2 8.9x7.6m at 8.3m vs documented 99m2, assumptive.
Frame u at -162.66 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -4.23..4.70 m, V -4.55..3.09 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003252"; NAME='Tonapah Public Library'; GERS="29153368-76f2-43ae-8284-6c36a23f5d2b"
ANG=-162.66; EAVE=4.2; TOTAL=6.0
U0,U1,V0,V1=-4.23,4.70,-4.55,3.09
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="stone"
ANCHOR=(-117.23251528, 38.068664379999994)
FOOTPRINTS=[
 {'gersId': '29153368-76f2-43ae-8284-6c36a23f5d2b', 'version': 1, 'outline': [[-117.232485, 38.068715], [-117.232582, 38.068691], [-117.232556, 38.068625], [-117.2324944, 38.0686409], [-117.232459, 38.06865], [-117.232485, 38.068715]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000e0f3c308e14e5dc050df32a7cb084340d9e89c9fe24e5dc0c843dfddca084340459f8f32e24e5dc0105839b4c808434033203130e14e5dc081559a39c90843404caab69be04e5dc0696ff085c9084340e0f3c308e14e5dc050df32a7cb084340",-117.23251528,38.068664379999994)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.walls(U0,U1,V0+1.8,V1,0,EAVE); s.roof_hip(U0,U1,V0+1.8,V1,EAVE,TOTAL,2.4,over=0.45)
    #2
    W(((U0,V0+1.8),(U1,V0+1.8)),[0.22,0.78],1.05,1.2,3.6); W(((U0,V0+1.8),(U1,V0+1.8)),[0.5],1.3,0.4,3.1,'door')
    W(B,[0.3,0.7],1.0,1.6,3.6); W(L,[0.35,0.7],1.0,2.2,3.7); W(R,[0.35,0.7],1.0,2.2,3.7)
    s.box(U0,U1,V0,V0+1.8,0.15,0.4,mat='trim')
    for u in (U0+0.5,-1.6,1.6,U1-0.5): s.column(u,V0+0.35,0.4,3.4,0.18)
    s.roof_shed_v(U0-0.2,U1+0.2,V0-0.2,V0+2.0,3.4,4.15,over=0.15); s.steps(((U0,V0),(U1,V0)),0.5,w=2.2,top=0.4,n=3)
    #3
    s.box(-1.7,1.7,V0+1.55,V0+1.95,3.25,3.75,mat='trim'); s.band(U0,U1,V0+1.8,V1,EAVE-0.3,EAVE-0.02); s.chimney(U1-1.2,V0+2.6,EAVE+0.6,TOTAL+0.5,0.75)

    #5 judge fix: shed porch columns/screening, half windows, stone chimney,
    # lintel tablet (no lettering); too-small trace flagged in README
    for u in (U0+0.5,-1.6,1.6,U1-0.5): s.box(u-0.24,u+0.24,V0+0.12,V0+0.6,0.38,3.42,mat='trim')
    s.box(U0,U0+2.6,V0+0.08,V0+0.34,0.4,1.35,mat='trim'); s.box(U1-2.6,U1,V0+0.08,V0+0.34,0.4,1.35,mat='trim')
    s.box(U0,U0+2.6,V0+0.08,V0+0.34,2.55,3.35,mat='accent'); s.box(U1-2.6,U1,V0+0.08,V0+0.34,2.55,3.35,mat='accent')
    for seg in (L,R):
     for t in (0.35,0.7):
      v=V0+(V1-V0)*t; u=U0 if seg is L else U1
      s.box(u-0.24,u+0.24,v-0.72,v+0.72,3.68,3.94,mat='trim')
    s.chimney(U1-1.2,V0+2.6,EAVE+0.4,TOTAL+0.85,0.95,mat='wall')
    s.box(-2.05,2.05,V0+1.48,V0+1.98,3.18,3.88,mat='trim'); s.box(-1.75,1.75,V0+1.42,V0+1.62,3.32,3.74,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1 story; heights inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
