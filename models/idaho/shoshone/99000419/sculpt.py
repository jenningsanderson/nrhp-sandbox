#!/usr/bin/env python3
"""St. Andrew's Episcopal Church (99000419), 104 Hunter Ave., Mullan, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-5).
One-story gable-front Gothic church, wood drop siding, steep metal roof, front (north to Hunter Ave) central projecting gable vestibule with round-arched entry, paneled Gothic door, open steps, flanked by single Gothic-arched windows with decorative muntins; east/west sides identical three Gothic windows each; rear unadorned; cross at front gable. Photos from N/NW/W.
MATCH: Chosen 484ce39f v2 (score 37.7, 2.3 m, clean 16.4x6.2 m nave rectangle axis 14deg) over 356949ae (37.4, segmented L strip immediately north) and 2c5169fb/5544cf24 parallel strips — segmented footprint grouping noted, margin is thin so confidence medium. Front taken at west gable end toward Hunter Ave diagonal.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 14deg, model 16.4x6.2 m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99000419"; NAME="St. Andrew's Episcopal Church"; GERS="484ce39f-f414-4f5c-aecf-f089dbb3700e"
ANG=14; EAVE=3.8; TOTAL=6.8; W=16.4; D=6.2
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.95, 0.93, 0.88, 1]; TEXTURE="wood"
ANCHOR=(-115.80127865,47.4696799)
FOOTPRINTS=[
 {'gersId': '484ce39f-f414-4f5c-aecf-f089dbb3700e', 'version': 2, 'outline': [[-115.801163, 47.4696712], [-115.8011831, 47.4697248], [-115.8013943, 47.4696886], [-115.8013742, 47.469635], [-115.801163, 47.4696712]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000faf02c4146f35cc0c1ef952f1ebc4740e8267b9546f35cc0610f37f11fbc4740da6c510b4af35cc0ea268cc11ebc4740ec3603b749f35cc04a07ebff1cbc4740faf02c4146f35cc0c1ef952f1ebc4740",-115.80127865,47.4696799)
T,_th=uv_transform(ANG)
# model centre = footprint uv bbox centre + hand shift (inset for merged footprints)
_uv=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
OX=(max(p[0] for p in _uv)+min(p[0] for p in _uv))/2+(0)
OY=(max(p[1] for p in _uv)+min(p[1] for p in _uv))/2+(0)
U0,U1,V0,V1=OX-W/2,OX+W/2,OY-D/2,OY+D/2
CX,CY=OX,OY
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); E=((U1,V0),(U1,V1)); Wd=((U0,V1),(U0,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    def WIN(seg,ts,w,h0,h1,kind='rect'):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(U0-1.7,U0,CY-1.3,CY+1.3,0,3.1); s.roof_gable(U0-1.7,U0,CY-1.3,CY+1.3,3.1,4.6,axis='u',over=0.25)
    s.win(((U0-1.7,CY-1.3),(U0-1.7,CY+1.3)),0.5,1.2,0.3,2.9,'gothic')
    s.win(Wd,0.16,0.8,1.3,3.2,'gothic'); s.win(Wd,0.84,0.8,1.3,3.2,'gothic')
    WIN(S,[0.28,0.55,0.82],0.85,1.3,3.3,'gothic'); WIN(N,[0.28,0.55,0.82],0.85,1.3,3.3,'gothic')
    s.box(U0-0.08,U0+0.08,CY-0.08,CY+0.08,TOTAL,TOTAL+0.9,mat='accent')
    s.box(U0-0.08,U0+0.08,CY-0.45,CY+0.45,TOTAL+0.55,TOTAL+0.72,mat='accent')
    s.steps(((U0-1.7,CY-1.3),(U0-1.7,CY+1.3)),0.5,w=1.8,top=0.5,n=3); s.band(U0,U1,V0,V1,3.55,3.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
