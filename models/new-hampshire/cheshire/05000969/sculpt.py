#!/usr/bin/env python3
"""Colony House (05000969), 104 West St., Keene.
Evidence read/seen: NPS Text Section 7 read + Photos PDF p.1 viewed: 1819 Federal 2-story brick hip-roof, 3x3-bay main block, north 3-bay sidehall front entry in eastern bay with fanlight/sidelights under shallow Doric portico with triglyphs, Palladian window above entry, 6/6 sash sandstone sills, slate roofs copper porch roofs, two tall interior end chimneys at rear corners of main block, 1819 kitchen wing rear (south) + c.1900 brick service wing, hipped dormer rear slope. Main block about 30x40ft (SAH).
MATCH: Chosen nearest 108a2d44 score27.2 dist12.8m area235m2 at SE corner West/School; 400m2 candidate north and 202m2 candidate south rejected as farther/larger-or-split neighbours, but OSM split of main/wings unresolved - identity_held. Model compressed into chosen E-W footprint: main block east, wings west (rear compressed). Identity: assumptive identity_held (nearest <=25m, split-footprint ambiguity).
Frame: u at 0deg from east, v north-ish; explicit individual dimensions below, no procedural generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="05000969"; NAME='Colony House'; GERS="108a2d44-4d3a-42b0-ae78-72e67e87f9cb"
ANG=0; EAVE=6.6; TOTAL=8.8
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.32, 0.34, 0.37, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-72.28146699999999,42.93488295)
FOOTPRINTS=[{'gersId': '108a2d44-4d3a-42b0-ae78-72e67e87f9cb', 'version': 2, 'outline': [[-72.2816327, 42.9348033], [-72.2813156, 42.9348318], [-72.2813292, 42.934913], [-72.2814111, 42.9349056], [-72.2814147, 42.9349269], [-72.2814966, 42.9349196], [-72.2814914, 42.9348886], [-72.2816447, 42.9348748], [-72.2816327, 42.9348033]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000fdfe2845061252c0b0d870a2a7774540b2762513011252c062218491a87745403b5a304c011252c079cdab3aab774540cfceb3a3021252c0736c98fcaa7745404647cdb2021252c049d345afab774540dabb500a041252c0d8310972ab774540bc4681f4031252c09d33fd6daa774540dfe57d77061252c062ed39faa9774540fdfe2845061252c0b0d870a2a7774540",-72.28146699999999,42.93488295)
T,_th=uv_transform(ANG)
def massing(s):
 # Stage 5: main block at nomination size (11.5x9.4m ~ 38x31ft) at east/north;
 # kitchen wing steps SOUTH (rear) from main, service wing lower/further west --
 # no longer an equal-height E-W bar. Footprint split remains identity_held.
 s.walls(0.5,12.0,-4.8,4.6,0,EAVE); s.roof_hip(0.5,12.0,-4.8,4.6,EAVE,TOTAL,3.0,over=0.35)
 s.walls(-6.0,2.5,-8.2,-1.2,0,5.0); s.roof_gable(-6.0,2.5,-8.2,-1.2,5.0,6.7,axis="u",over=0.3)
 s.walls(-13.2,-6.0,-7.6,-0.8,0,3.6); s.roof_hip(-13.2,-6.0,-7.6,-0.8,3.6,4.9,2.2,over=0.25)
def openings(s):
 N=((0.5,4.6),(12.0,4.6)); S=((12.0,-4.8),(0.5,-4.8)); E=((12.0,-4.8),(12.0,4.6))
 s.win(N,0.82,1.2,0.15,3.1,'door')
 for t in (0.18,0.5): s.win(N,t,0.95,1.0,3.4); s.win(N,t,0.95,4.2,6.2)
 s.win(N,0.82,1.5,4.0,6.4,'arch')
 for t in (0.3,0.7): s.win(E,t,0.95,1.0,3.4); s.win(E,t,0.95,4.2,6.2)
 for t in (0.25,0.55,0.85): s.win(S,t,0.95,4.2,6.2)
 s.win(S,0.8,0.95,1.0,3.4)
 # Wing windows sparse, north/west only; south (rear) wing elevations blind.
 for t in (0.3,0.65): s.win(((-6.0,-1.2),(2.5,-1.2)),t,0.9,1.0,3.0); s.win(((-6.0,-1.2),(2.5,-1.2)),t,0.9,3.7,4.8)
 s.win(((-6.0,-1.2),(-6.0,-8.2)),0.5,0.9,1.0,3.0)
 for t in (0.3,0.7): s.win(((-13.2,-0.8),(-6.0,-0.8)),t,0.9,1.0,2.9)
 s.win(((-13.2,-0.8),(-13.2,-7.6)),0.5,1.1,0.15,2.7,'door')
def refine(s):
 # Tall brick chimneys at main-block rear (south) corners.
 s.chimney(1.6,-3.7,7.2,10.4,0.95,mat='wall'); s.chimney(11.0,-3.7,7.2,10.4,0.95,mat='wall')
 s.chimney(-3.0,-4.7,6.0,8.6,0.8,mat='wall')
 s.box(8.7,11.2,4.6,6.0,3.35,3.6,mat='roof')  # copper porch roof approx.
 for u in (9.0,10.9): s.column(u,5.8,0,3.35,0.13)
 # East two-bay porch.
 s.box(12.0,13.1,-3.8,3.8,0,0.25,mat='trim'); s.box(12.0,13.1,-3.8,3.8,3.3,3.55,mat='roof')
 for v in (-3.4,0.0,3.4): s.column(12.9,v,0.25,3.3,0.12)
 s.band(0.5,12.0,-4.8,4.6,6.25,6.6,mat='trim',off=0.09)
 s.dormer(6.0,-4.2,'S',6.9,w=1.1,h=1.2,depth=1.2)
 s.steps(((0.5,4.6),(12.0,4.6)),0.82,w=1.8,top=0.4,n=2)
def build():
 s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/total 8.8m from 2-story Federal form + photo proportion; no Overture height used.',photo_credit='NRHP nomination Photos PDF')
def main():
 print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
 main()
