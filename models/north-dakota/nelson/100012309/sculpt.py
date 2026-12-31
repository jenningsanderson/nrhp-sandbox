#!/usr/bin/env python3
"""Petersburg Auditorium (100012309), 116 5th Street, Petersburg.
Evidence read/viewed 2026-12-30: Text and Photos PDFs not digitized (labelled); Mapillary 300m none. ND SHPO page/photo viewed 2026-12-30: PWA-funded 1934, Art Moderne; tan/orange/brown brick front, flat roof/parapet, stepped central raised bay/pilasters, vertical recessed brick strips, two dark double windows flanking, central double door with lanterns, roughly two-story auditorium scale. Photo credit Hepper Olson Architects via ND SHPO.
Match: held assumptive nearest: 346.9m2 irregular auditorium footprint 7.9m from NRHP point. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging). Stage-5 fix round 2026-12-30 addressing the independent judge's largest discrepancy (see README stage-5 note); regression-checked, regular openings kept."""
import math, sys
from pathlib import Path
REF='100012309'; NAME='Petersburg Auditorium'; GERS='b51acd16-562a-4661-954f-6c45f8e60cbc'
ANG=-13; EAVE=6.4; TOTAL=7.6
WALL=[0.72, 0.52, 0.36, 1]; ROOF=[0.35, 0.33, 0.31, 1]; ACCENT=[0.16, 0.15, 0.14, 1]; TEXTURE='brick'
ANCHOR=(-98.00101299,48.012314520000004)
FOOTPRINTS=[
 {"gersId": 'b51acd16-562a-4661-954f-6c45f8e60cbc', "version": 4, "outline": [[-98.0012144, 48.0123566], [-98.0012462, 48.0122799], [-98.0008203, 48.0122009], [-98.0007775, 48.0123042], [-98.0008945, 48.0123259], [-98.0009001, 48.0123126], [-98.0010171, 48.0123343], [-98.0010164, 48.012336], [-98.0011186, 48.0123549], [-98.0011248, 48.0123399], [-98.0012144, 48.0123566]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000311290e5138058c0e371ace694014840a20ff16a148058c0f772446392014840116b96700d8058c0ab3d91cc8f014840a64412bd0c8058c03e4d1c2f93014840c30fcea70e8058c067b224e5930148400a044bbf0e8058c0142a93759301484027cf06aa108058c03d8f9b2b940148409e3017a7108058c01f48de3994014840b59abf53128058c001b969d894014840bbcdc06d128058c0cc77955a94014840311290e5138058c0e371ace694014840',-98.00101299,48.012314520000004)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1))
SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def make():
    return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.35,mat="roof")  # flat roof/parapet cap
    s.walls(CU-3.4,CU+3.4,V1-0.7,V1+0.55,0,7.2)  # stepped central raised front bay (north)
    s.box(CU-3.55,CU+3.55,V1-0.7,V1+0.7,7.2,TOTAL,mat="trim")
    s.box(CU-2.2,CU+2.2,V1-0.5,V1+0.75,TOTAL,TOTAL+0.45,mat="wall")  # upper parapet step
    s.walls(CU-5.4,CU-3.4,V1-0.5,V1+0.35,0,6.85)
    s.walls(CU+3.4,CU+5.4,V1-0.5,V1+0.35,0,6.85)
    s.box(CU-5.55,CU-3.25,V1-0.5,V1+0.5,6.85,7.12,mat="trim")
    s.box(CU+3.25,CU+5.55,V1-0.5,V1+0.5,6.85,7.12,mat="trim")

def identity(s):
    s.win(((CU-3.4,V1+0.35),(CU+3.4,V1+0.35)),0.5,2.0,0.1,3.0,"door")
    for du in (-7.6,-6.0,6.0,7.6):  # flanking double windows
        s.win(((U0,V1),(U1,V1)),(CU+du-U0)/WD,1.25,1.5,4.7)
    for du in (-1.9,1.9):
        s.win(((CU-3.4,V1+0.35),(CU+3.4,V1+0.35)),0.5+du/6.8,0.85,3.7,6.2)
    for t in (0.14,0.3,0.7,0.86):
        s.win(SEG_S,t,1.4,1.8,4.4); s.win(SEG_N,t,1.1,4.9,6.0)
    s.win(SEG_E,0.5,1.4,1.8,4.4); s.win(SEG_W,0.5,1.4,1.8,4.4)

def finish(s):
    for du in (-5.15,-4.35,-3.55,3.55,4.35,5.15):  # vertical recessed brick strips
        s.box(CU+du-0.17,CU+du+0.17,V1+0.28,V1+0.5,0.4,6.95,mat="accent")
    for du in (-3.35,3.35):  # stepped-bay pilasters with caps
        s.box(CU+du-0.34,CU+du+0.34,V1+0.4,V1+0.78,0,7.25,mat="wall")
        s.box(CU+du-0.44,CU+du+0.44,V1+0.36,V1+0.86,6.9,7.28,mat="trim")
    s.band(U0,U1,V0,V1,6.05,6.42,mat="trim",off=0.07)
    s.box(CU-1.85,CU+1.85,V1+0.5,V1+0.72,3.3,4.05,mat="trim")  # sign/date panel
    for du in (-1.7,1.7):
        s.box(CU+du-0.2,CU+du+0.2,V1+0.62,V1+1.0,2.55,3.35,mat="accent")  # lanterns
        s.box(CU+du-0.3,CU+du+0.3,V1+0.55,V1+1.08,3.35,3.52,mat="trim")
    s.steps(SEG_N,0.5,w=2.6,top=0.3,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m / stepped parapet 7.6m from SHPO photo scale; Overture height 3.804m is a mean.',photo_credit='ND SHPO photo (Hepper Olson Architects); NPS Text/Photos not digitized')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
