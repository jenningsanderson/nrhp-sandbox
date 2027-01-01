#!/usr/bin/env python3
"""Cities Service Station (95000039), Jct. of First St. and Central Ave., Afton, Oklahoma.
Evidence: Section 7 + Photo 1 viewed: Mission/Spanish Colonial Revival Cities Service Station, house-with-canopy type, rough stucco, flat roof with galvanized tin pent roofs imitating Spanish tile either side of canopy, widely overhanging eaves exposed stucco beams, stucco canopy open arches three sides on two thick piers over pump bay, storefront two center entrances flanked display windows under canopy, side fixed windows, square restroom extensions protruding both sides with low hipped pent roofs.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 139.5m2, margin 66.3; footprint 15.9x8.9m station+canopy. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 29.9deg, modelled rect u[-7.9,7.9] v[-4.4,4.4] (footprint u[-7.9,7.9] v[-4.4,4.4]), eave 4.1m total 5.3m.
Held: awaiting independent judge; canopy arches simplified. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="95000039"; NAME='Cities Service Station'; GERS="4914eed0-5110-48d3-b0e9-7127d2eb0ade"
ANG=29.9; EAVE=4.1; TOTAL=5.3
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.55, 0.32, 0.24, 1]; ACCENT=[0.4, 0.3, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-94.960646,36.694829)
FOOTPRINTS=[{'gersId': '4914eed0-5110-48d3-b0e9-7127d2eb0ade', 'version': 1, 'outline': [[-94.9605445, 36.6948303], [-94.9605955, 36.6948991], [-94.9607484, 36.6948281], [-94.9606974, 36.6947593], [-94.9605445, 36.6948303]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009276a38f79bd57c08b620333f0584240d34b8c657abd57c08a422674f2584240cc6bdbe67cbd57c0c1eb8e20f05842408b96f2107cbd57c0c20b6cdfed5842409276a38f79bd57c08b620333f0584240",-94.960646,36.694829)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-7.9,7.9,-4.4,4.4
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1-4.2,V0,V1,0,EAVE)  # station house
    s.box(U0,U1-4.2,V0,V1,EAVE,EAVE+0.4,mat='wall')  # parapet/flat roof
    s.roof_shed_u(U0,U0+3.2,V0-0.5,V1+0.5,4.9,4.35,over=0.15); s.roof_shed_u(U1-7.4,U1-4.2,V0-0.5,V1+0.5,4.35,4.9,over=0.15)  # tile pent roofs
    # Stage 2: openings/features
    s.win(R,0.42,1.1,0.2,2.8,'door'); s.win(R,0.6,1.1,0.2,2.8,'door')  # storefront entrances under canopy (R=+u)
    s.win(R,0.2,1.7,0.7,2.8); s.win(R,0.82,1.7,0.7,2.8)
    for t in (0.3,0.7): s.win(F,t,1.2,1.0,2.7); s.win(B,t,1.2,1.0,2.7)
    # Stage 3: materials/refinement
    s.box(U1-4.2,U1,V0-0.4,V1+0.4,3.75,4.25,mat='wall')  # canopy slab
    s.roof_shed_u(U1-4.4,U1+0.2,V0-0.6,V1+0.6,4.25,4.75,over=0.1)
    for v in (V0+0.5,V1-0.5): s.box(U1-0.75,U1-0.05,v-0.35,v+0.35,0,3.8,mat='wall')  # thick stucco piers
    s.win(((U1,V0),(U1,V1)),0.5,3.4,0.4,3.6,'arch',mat='trim')  # canopy arch (applied)
    s.box(U0+1.5,U0+4.2,V1,V1+1.5,0,3.3,mat='wall'); s.roof_hip(U0+1.5,U0+4.2,V1,V1+1.5,3.3,4.2,inset=1.1,over=0.3)  # restroom extension
    s.box(U0+1.5,U0+4.2,V0-1.5,V0,0,3.3,mat='wall'); s.roof_hip(U0+1.5,U0+4.2,V0-1.5,V0,3.3,4.2,inset=1.1,over=0.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.1m/total 5.3m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
