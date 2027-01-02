#!/usr/bin/env python3
"""Lucas Mansion (82001279), Church St., Hiddenite.
Evidence: NPS Text/Photos in cache-shared are not-digitized placeholders. Substitute NC HPO nomination AX0001 Section 7 read in full via web, no photos viewed: ca.1900-1928 three-story frame Queen Anne house, irregular/cruciform plan, plain weatherboards, brick piers with lattice, two-story wraparound porch completely enveloping all sides (turned posts, scroll brackets, turned-baluster balustrades both levels, spindle frieze first level), complex projecting gables intersecting central hip roof, standing-seam tin roof / tin-shingle porch roof, major 1st + all 3rd windows 1/1 sash with louvered shutters, 2nd + secondary 1st small square high casements shuttered, double French doors centered north and south first level (+ identical above on north), tall interior chimney corbeled cap west hip slope + smaller kitchen flue east. White/light paint inferred (not stated in text extract); core inset from porch footprint and gable positions approximated; SW footprint notch respected with two-block core.
MATCH: score 35.6, dist 4.4m, area 504.5m2, margin 14.5 over next (21.1, 218.2m2 at 18.9m, rejected: too small for 3-story mansion + enveloping porch, likely neighbouring house). Score>=34 with margin so sculpted; identity confidence moderate (unnamed ML footprint), not flagged identity_held under score rule, judge to verify. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 29.7m at 1.1deg, v depth 24.5m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001279"; NAME='Lucas Mansion'; GERS="4f11f915-6e8f-492d-97dc-bd23bd105107"
ANG=1.1; EAVE=9.6; TOTAL=12.9; W=29.7; D=24.5
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.22, 0.26, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-81.09150136666666,35.90700585)
FOOTPRINTS=[
 {'gersId': '4f11f915-6e8f-492d-97dc-bd23bd105107', 'version': 4, 'outline': [[-81.0915445, 35.9069933], [-81.0913149, 35.9069969], [-81.091318, 35.9071229], [-81.0916468, 35.9071177], [-81.0916416, 35.9069014], [-81.0915424, 35.9069029], [-81.0915445, 35.9069933]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003c6876dddb4554c07798405b18f44140cd48731ad84554c06589737918f4414050e27327d84554c0f1796a9a1cf441401e328a8add4554c0b68fcb6e1cf4414000bdba74dd4554c02bd9565815f44140a18ca7d4db4554c0e312ec6415f441403c6876dddb4554c07798405b18f44140",-81.09150136666666,35.90700585)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def massing(s):
    # core inset ~2.4m inside porch footprint; two blocks respect SW notch
    s.walls(-10.6,14.3,-1.0,10.4,0.5,EAVE)
    s.walls(-1.5,14.3,-9.1,-1.0,0.5,EAVE)
    s.roof_hip(-10.6,14.3,-9.1,10.4,EAVE,TOTAL,8.5,over=0.4)  # central hip
    # projecting gables N/S/E/W intersecting hip
    s.box(-1.8,4.6,8.2,11.0,EAVE-0.3,EAVE+0.9,mat='wall'); s.roof_gable(-1.8,4.6,8.2,11.0,EAVE+0.9,TOTAL+0.2,axis='v',over=0.25)
    s.box(2.6,9.0,-9.7,-6.9,EAVE-0.3,EAVE+0.9,mat='wall'); s.roof_gable(2.6,9.0,-9.7,-6.9,EAVE+0.9,TOTAL+0.2,axis='v',over=0.25)
    s.box(12.1,15.0,-1.2,4.4,EAVE-0.3,EAVE+0.9,mat='wall'); s.roof_gable(12.1,15.0,-1.2,4.4,EAVE+0.9,TOTAL+0.2,axis='u',over=0.25)
    s.box(-11.3,-8.4,1.8,7.4,EAVE-0.3,EAVE+0.9,mat='wall'); s.roof_gable(-11.3,-8.4,1.8,7.4,EAVE+0.9,TOTAL+0.2,axis='u',over=0.25)
    # two-story wraparound porch decks/roofs (outer footprint edge)
    for (a,b,c,d) in [(-13.0,16.7,10.4,12.8),(-3.9,16.7,-11.5,-9.1),(14.3,16.7,-11.5,12.8),(-13.0,-10.6,-1.0,12.8),(-13.0,-3.9,-1.0,1.4)]:
        s.box(a,b,c,d,0.35,0.55,mat='trim'); s.box(a,b,c,d,3.15,3.38,mat='roof'); s.box(a,b,c,d,6.35,6.6,mat='roof')
def openings(s):
    N=((-10.6,10.4),(14.3,10.4)); S=((14.3,-9.1),(-1.5,-9.1)); E=((14.3,-9.1),(14.3,10.4)); Wd=((-10.6,10.4),(-10.6,-1.0))
    for seg,n in [(N,7),(S,5),(E,6),(Wd,4)]:
        for i in range(n):
            t=(i+0.5)/n; s.win(seg,t,1.05,1.15,2.95); s.win(seg,t,0.72,4.85,5.75); s.win(seg,t,1.05,7.35,9.15)
    s.win(N,0.46,1.9,0.55,2.95,'door'); s.win(N,0.46,1.9,3.75,6.15,'door')  # French doors N, both levels
    s.win(S,0.55,1.9,0.55,2.95,'door')  # French doors S
def refine(s):
    per=[((-13.0,12.8),(16.7,12.8)),((16.7,12.8),(16.7,-11.5)),((16.7,-11.5),(-3.9,-11.5)),((-3.9,-11.5),(-3.9,-1.0)),((-3.9,-1.0),(-13.0,-1.0)),((-13.0,-1.0),(-13.0,12.8))]
    for a,b in per:
        L=((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5; n=max(2,int(L/2.6))
        for i in range(n+1):
            u=a[0]+(b[0]-a[0])*i/n; v=a[1]+(b[1]-a[1])*i/n
            s.column(u,v,0.55,3.15,0.13); s.column(u,v,3.38,6.35,0.13)
        s.rail((a,b),0.55,1.45,n=max(4,int(L/0.9))); s.rail((a,b),3.38,4.28,n=max(4,int(L/0.9)))
    s.chimney(-4.5,1.0,10.8,13.6,1.0)  # tall west-slope chimney
    s.chimney(8.5,1.0,10.8,12.9,0.75)  # smaller east kitchen flue
    s.band(-10.6,14.3,-1.0,10.4,0,0.5,mat='trim',off=0.08)
def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.6m, hip ridge 12.9m inferred three stories + hip/gables; porch levels ~3.2/6.4m. Overture height 4.32m not used.',photo_credit="NRHP nomination substitute text (see README); NPS PDFs placeholder/not digitized except where noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
