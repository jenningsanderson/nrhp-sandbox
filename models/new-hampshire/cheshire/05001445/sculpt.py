#!/usr/bin/env python3
"""Bradley, Stephen Rowe, House (05001445), 43 Westminster St., Walpole.
Evidence read/seen: NPS Text Section 7 read + Photos PDF p.1 viewed (portico/Palladian detail): c.1808 Federal 2-story clapboard, nearly square 44x39ft 5x5 bays, broad low slate hip roof 7/12, entries centered each elevation, Doric pilasters segmenting facade, original portico on pairs of Ionic columns, Palladian window above entry, 6/6 sash with shutters, triglyph frieze/deep cornice, large red brick chimneys with black caps piercing side slopes, c.1901 east 1-story extensions, west+south veranda on eight Ionic columns, SE kitchen ell, small south dormer.
MATCH: Chosen nearest e2335970 score31.1 dist8.9m area364m2 (main+ell+veranda merged, bbox20x29m); 214m2 candidate south is the English barn behind house, rejected. identity_held per <34 rule though convergence strong. Identity: assumptive identity_held (nearest <=25m, barn rejected).
Frame: u at 0deg from east, v north-ish; explicit individual dimensions below, no procedural generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="05001445"; NAME='Bradley, Stephen Rowe, House'; GERS="e2335970-2c39-4587-93f8-c99cacb9636b"
ANG=0; EAVE=6.8; TOTAL=9.0
WALL=[0.96, 0.95, 0.92, 1]; ROOF=[0.34, 0.36, 0.39, 1]; ACCENT=[0.55, 0.22, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-72.42986866666666,43.079599308333336)
FOOTPRINTS=[{'gersId': 'e2335970-2c39-4587-93f8-c99cacb9636b', 'version': 4, 'outline': [[-72.4298033, 43.0796197], [-72.4297824, 43.0796172], [-72.4297584, 43.079724], [-72.4299752, 43.07975], [-72.4300043, 43.0796203], [-72.429892, 43.0796068], [-72.4299002, 43.0795706], [-72.4299341, 43.0795746], [-72.4299491, 43.0795079], [-72.4298107, 43.0794913], [-72.4297967, 43.0795534], [-72.4298176, 43.0795559], [-72.4298033, 43.0796197]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000a04db3e5811b52c005cf73fa308a45405e190a8e811b52c07c197be5308a45409a4b6029811b52c0685a6265348a4540d485b3b6841b52c091ed7c3f358a4540eb68c130851b52c0824c7cff308a4540f833bc59831b52c005453d8e308a4540cfe2207c831b52c08e5c925e2f8a4540dabb500a841b52c0d04b20802f8a454075dc3a49841b52c007239b502d8a454023febc04821b52c084e85ac52c8a4540709b04ca811b52c08fa449ce2e8a4540b2cfad21821b52c0185a42e32e8a4540a04db3e5811b52c005cf73fa308a4540",-72.42986866666666,43.079599308333336)
T,_th=uv_transform(ANG)
def massing(s):
 # Stage 5: refit to footprint zones (main north, ell south); SE kitchen ell
 # shrunk to 1 story (3.2m eave, was 4.8m near-2-story hip block).
 s.walls(-6.7,6.7,3.5,15.5,0,EAVE); s.roof_hip(-6.7,6.7,3.5,15.5,EAVE,TOTAL,3.4,over=0.45)
 s.walls(6.7,8.8,5.0,13.0,0,3.4); s.roof_hip(6.7,8.8,5.0,13.0,3.4,4.6,1.2,over=0.25)
 s.walls(0.5,5.8,-11.2,1.0,0,3.2); s.roof_gable(0.5,5.8,-11.2,1.0,3.2,4.9,axis="v",over=0.3)
def openings(s):
 N=((-6.7,15.5),(6.7,15.5)); S=((6.7,3.5),(-6.7,3.5)); E=((6.7,3.5),(6.7,15.5)); W=((-6.7,15.5),(-6.7,3.5))
 s.win(N,0.5,1.3,0.15,3.2,'door'); s.win(S,0.5,1.3,0.15,3.2,'door')
 for t in (0.12,0.3,0.7,0.88):
  s.win(N,t,0.95,1.0,3.4); s.win(S,t,0.95,1.0,3.4); s.win(N,t,0.95,4.3,6.5); s.win(S,t,0.95,4.3,6.5)
 s.win(N,0.5,1.7,4.1,6.7,'arch')
 for t in (0.2,0.5,0.8): s.win(E,t,0.9,4.3,6.5); s.win(W,t,0.9,1.0,3.4); s.win(W,t,0.9,4.3,6.5)
 for t in (0.3,0.7):
  s.win(((5.8,-11.2),(0.5,-11.2)),t,0.9,1.0,2.7); s.win(((5.8,-11.2),(5.8,1.0)),t,0.9,1.0,2.7)
  s.win(((8.8,5.0),(8.8,13.0)),t,0.9,1.0,2.8)
def refine(s):
 for u in (-1.7,-0.9,0.9,1.7): s.column(u,16.4,0,3.9,0.17)
 s.box(-2.3,2.3,15.5,16.7,3.9,4.25,mat='trim'); s.box(-2.3,2.3,15.5,16.7,4.25,4.7,mat='trim')
 s.band(-6.7,6.7,3.5,15.5,6.35,6.8,mat='trim',off=0.12)
 for u in (-6.4,-2.3,2.3,6.4): s.box(u-0.28,u+0.28,15.5,15.68,0.4,6.35,mat='trim')
 # Chimneys pierce hip end slopes (off ridge), red brick, dark caps.
 for u in (-5.0,5.0):
  s.chimney(u,9.5,7.4,10.4,1.2,mat='accent'); s.box(u-0.7,u+0.7,8.8,10.2,10.25,10.45,mat='roof')
 # West+south veranda, stopping clear of the SE ell (separation explicit).
 s.box(-9.2,-6.7,3.5,15.5,3.3,3.6,mat='roof'); s.box(-9.2,0.0,1.2,3.5,3.3,3.6,mat='roof')
 for v in (4.5,8.0,11.5,15.0): s.column(-8.9,v,0,3.3,0.15)
 for u in (-8.0,-5.0,-2.0): s.column(u,1.5,0,3.3,0.15)
 s.dormer(0,4.0,'S',7.0,w=1.0,h=1.2,depth=1.3)
def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/total 9.0m from 44x39ft 2-story form, 7/12 hip + photo proportion; no Overture height used.',photo_credit='NRHP nomination Photos PDF')
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
