#!/usr/bin/env python3
"""Robinson Hall (1937 WPA Rustic), 118 Main St, Robinson. Photos not digitized;
Section 7 + Text-PDF photos/sketch viewed: ashlar granite fieldstone auditorium
40x90ft clear span, bowstring truss roof, facade on east end, centered entry
(former French doors), boarded multi-lite wood windows in concrete frames,
concrete vertical stripes in sets of three above front windows, centered 1936
sandstone block; fire hall/jail block west end 1937 (garage door west, barred
jail window south), stage addition 1942 north side shed roof four multi-lite
windows, Senior Center 1983 NW concrete block shed roof. South windows grouped
singly/pairs/even three.
Match: certain: point-in-footprint 709m2, four-block plan matches sketch map (auditorium E, stage N, fire hall/jail W, senior NW). Chosen deccd7ad-bbe5-45df-b900-c41d965aff0d v4 score 90.0 0.0m 709.4m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate
(no stage-4; judge HELD). Stage-5 fix: granite fieldstone colour/texture + wall factor, 6-facet bowstring roof with stepped stone gable ends, boarded multi-lite front windows in concrete frames, south single/pair/three grouping, larger concrete stripes + 1936 block."""
import sys
from pathlib import Path
REF="100002253"; NAME='Robinson Hall'; GERS="deccd7ad-bbe5-45df-b900-c41d965aff0d"
ANG=0; EAVE=6.4; TOTAL=8.2
WALL=[0.5, 0.44, 0.38, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.26, 0.22, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-99.7816667,47.1429202)
FOOTPRINTS=[
 {"gersId": "deccd7ad-bbe5-45df-b900-c41d965aff0d", "version": 4, "outline": [[-99.781371, 47.142954], [-99.781457, 47.142953], [-99.781458, 47.143024], [-99.781847, 47.143021], [-99.781846, 47.142924], [-99.781905, 47.142924], [-99.781903, 47.142867], [-99.781756, 47.142868], [-99.781755, 47.142832], [-99.781369, 47.142835], [-99.781371, 47.142954]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000bdc282fb01f258c08c6a11514c924740bd8e386403f258c0bbeead484c924740a54c6a6803f258c08445459c4e92474072deffc709f258c013d21a834e9247408a20cec309f258c021e868554b9247400ce544bb0af258c021e868554b9247403c69e1b20af258c0bd56427749924740ea5c514a08f258c08dd2a57f49924740029f1f4608f258c04069a85148924740ed461ff301f258c0b1dcd26a48924740bdc282fb01f258c08c6a11514c924740",-99.7816667,47.1429202)
T,_th=uv_transform(ANG)
def make():
    s=UVSculptor(PTS,T,_th)
    if ANG:
        def _box(u0,u1,v0,v1,h0,h1,mat="trim"):
            s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
        s.box=_box
    return s
def massing(s):
    s.walls(-6.7,22.5,-9.7,3.7,0,6.4)                   # auditorium block, facade E
    for _i in range(6):                                   # bowstring-truss curved roof, 6 facets
        _v0=-9.7+13.4*_i/6; _v1=-9.7+13.4*(_i+1)/6
        _h=lambda v: 6.4+1.8*(1-((v+3.0)/6.7)**2)
        s.roof_shed_v(-6.7,22.5,_v0,_v1,_h(_v0),_h(_v1),over=0.25)
    for _u in (-6.7,22.5):                              # stepped stone gable ends under arc
        for _v,_h in ((-8.6,7.15),(-6.4,7.75),(-4.2,8.1),(-2.0,8.15),(0.2,7.9),(2.4,7.3)):
            s.box(_u-0.18,_u+0.18,_v-1.15,_v+1.15,6.35,_h,mat="wall")
    s.walls(-13.7,15.8,3.7,11.5,0,5.2)                  # 1942 stage addition, N
    s.roof_shed_v(-13.7,15.8,3.7,11.5,6.0,5.2,over=0.25)
    s.walls(-18.0,-6.7,-5.9,0.4,0,4.6)                  # fire hall/jail, W end
    s.roof_shed_u(-18.0,-6.7,-5.9,0.4,5.2,4.6,over=0.25)
    s.walls(-13.6,-6.7,0.4,11.1,0,3.8)                  # 1983 Senior Center, NW
    s.roof_shed_v(-13.6,-6.7,0.4,11.1,4.4,3.8,over=0.2)

def identity(s):
    s.win(((22.5,-9.7),(22.5,3.7)),0.5,1.9,0.2,3.2,"door")   # centered E entry
    for v in (-7.6,-3.8,1.8):                           # front boarded multi-lite, concrete frames
        s.box(22.48,22.68,v-1.0,v+1.0,0.55,6.15,mat="trim")
        s.win(((22.5,-9.7),(22.5,3.7)),(v+9.7)/13.4,1.7,3.9,6.0,mat="trim")
        s.win(((22.5,-9.7),(22.5,3.7)),(v+9.7)/13.4,1.7,0.7,2.6,mat="trim")
    for u in (-4.0,2.6,4.3,10.0,11.7,13.4,19.0):       # south single/pair/even-three/single
        s.win(((22.5,-9.7),(-6.7,-9.7)),(22.5-u)/29.2,1.35,2.6,5.2,mat="trim")
    for u in (-8,0,8):                                  # stage addition N windows
        s.win(((-13.7,11.5),(15.8,11.5)),(u+13.7)/29.5,1.6,2.2,4.4)
    s.win(((-18.0,0.4),(-18.0,-5.9)),0.5,3.2,0.2,3.4,"door") # fire hall garage door W
    s.win(((-6.7,-5.9),(-18.0,-5.9)),0.45,1.8,1.8,3.8)      # jail window S
    s.win(((-13.6,11.1),(-6.7,11.1)),0.5,1.6,1.4,2.8)       # senior center N
    s.win(((-13.6,0.4),(-13.6,11.1)),0.5,1.4,1.4,2.8)

def finish(s):
    for v in (-7.6,-3.8,1.8):                           # concrete stripes sets of three
        for d in (-0.55,0,0.55):
            s.box(22.5,22.85,v+d-0.16,v+d+0.16,6.0,7.65,mat="trim")
    s.box(22.5,22.9,-4.1,-1.9,6.85,7.85,mat="trim")      # centered 1936 sandstone block (no lettering)
    s.band(-6.7,22.5,-9.7,3.7,6.15,6.45,mat="trim",off=0.07)
    s.steps(((22.5,-9.7),(22.5,3.7)),0.5,w=2.6,top=0.3,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Auditorium eave 6.4m/bowstring crown 8.2m from photos; Overture height 3.34m is mean. Clear span 40x90ft in 29x13.4m main block.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
