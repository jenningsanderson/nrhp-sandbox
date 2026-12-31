#!/usr/bin/env python3
"""St. Marks P. E. Church (210 University Ave., Tonopah).
Evidence: 1907 single-story stone full basement sloping site 33x60ft stands 40ft high, random ashlar/rough foundation, steep gabled roof two parallel sections bellcast eaves asphalt (orig wood) shingles, Victorian/Gothic eaves/gables/windows/entry, gabled entry overhang Gothic arches in heavy-timber matrix collar-beam/king-post trim diagonal braces/purlins, crosses on entry+main gables, Gothic front windows stone sills/radiating voussoirs, flat-arch side/foundation windows, Gothic double-door tracery entry, belt course, capped stone chimneys both slopes, west bell timber frame (survey+photo front facing NE viewed).
MATCH: REASSIGNED by size: nearest 100m2 too small; chosen 252m2 21.2x11.9m at 24.7m vs documented 18.3x10.1m/184m2+basement.
Frame u at -130.33 deg from east (footprint long edge), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. Explicit dimensions
U -10.62..10.62 m, V -5.93..5.94 m from the Overture footprint extents in that
frame; unseen elevations follow the documented bay rhythm. No procedural
generator; form/features hand-specified from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82003246"; NAME='St. Marks P. E. Church'; GERS="4601641f-9f94-4c3a-9dab-ca170a977f90"
ANG=-130.33; EAVE=6.5; TOTAL=12.2
U0,U1,V0,V1=-10.62,10.62,-5.93,5.94
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.74, 0.68, 0.6, 1]; TEXTURE="stone"
ANCHOR=(-117.231440725, 38.0652657)
FOOTPRINTS=[
 {'gersId': '4601641f-9f94-4c3a-9dab-ca170a977f90', 'version': 2, 'outline': [[-117.2313107, 38.0653042], [-117.2314145, 38.0653731], [-117.2315708, 38.0652272], [-117.2314669, 38.0651583], [-117.2313107, 38.0653042]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c0ed64cbcd4e5dc04ea555e35b0843407e54c37ecf4e5dc0e2444f255e084340592d550ed24e5dc0a367695d59084340d1668b5ad04e5dc00fc86f1b57084340c0ed64cbcd4e5dc04ea555e35b084340",-117.231440725,38.0652657)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    F=((U0,V0),(U1,V0)); B=((U1,V1),(U0,V1)); L=((U0,V1),(U0,V0)); R=((U1,V0),(U1,V1))
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage 1: footprint lock + massing
    s.box(U0,U1,V0,V1,0,1.6,mat='accent'); s.walls(U0,U1,V0,V1,1.6,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL-0.8,axis='u',over=0.55)
    #2
    W(F,[0.2,0.4,0.6,0.8],1.1,2.6,5.6,'gothic'); W(B,[0.2,0.4,0.6,0.8],1.1,2.6,5.6,'gothic')
    W(L,[0.5],1.8,2.4,5.8,'gothic'); W(R,[0.5],1.5,2.6,5.4,'gothic'); W(L,[0.5],1.7,1.6,4.2,'door')
    W(F,[0.2,0.4,0.6,0.8],0.9,0.4,1.3); W(B,[0.3,0.7],0.9,0.4,1.3)
    s.roof_gable(U0-2.2,U0+0.4,-2.0,2.0,4.6,7.0,axis='u',over=0.35)
    for v in (-1.8,1.8): s.column(U0-1.9,v,0,4.6,0.16,mat='accent')
    #3
    s.band(U0,U1,V0,V1,2.15,2.4); s.chimney(-4,2.2,EAVE+1.6,TOTAL-0.4,0.85); s.chimney(4,-2.2,EAVE+1.6,TOTAL-0.4,0.85)
    s.box(U0-0.12,U0+0.12,-0.12,0.12,TOTAL-0.8,TOTAL+0.5,mat='trim'); s.box(U0-0.45,U0+0.45,-0.09,0.09,TOTAL-0.05,TOTAL+0.15,mat='trim')
    s.box(U0-2.0,U0-1.8,-0.1,0.1,6.6,7.7,mat='trim'); s.box(U0-2.25,U0-1.55,-0.08,0.08,7.25,7.45,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Documented total 40ft=12.2m; eave inferred.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
