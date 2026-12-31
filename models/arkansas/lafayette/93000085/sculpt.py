#!/usr/bin/env python3
"""Lafayette County Courthouse (93000085), square bounded by Third, Spruce, Fourth and Maple Sts., Lewisville.
Evidence: NPS nomination Text PDF Section 7 read in full; Photos PDF not digitized (placeholder), no Mapillary panoramas within 400m. 1940-42 WPA Art Deco, two-storey buff brick, full basement, ziggurat plan: main 2-storey block, two shorter 2-storey flanks, two 1-storey front projections, flat roofs behind parapets, south front 5 bays, central double-leaf entry in monumental concrete surround with inscription, geometric transom screen, long metal upper windows, blank projection fronts with relief bands, side entrances with chevron bands, rear square brick chimney.
MATCH: score 115.0 point-in-footprint, exact name match, margin 94.9 over next candidate; area 484.0 m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east at -1.5deg, v north; front at south (v=-0.90 main face). No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="93000085"; NAME="Lafayette County Courthouse"; GERS="4148c9ea-db89-4bc9-b2e5-059950118476"
ANG=-1.5; EAVE=9.2; TOTAL=9.6
WALL=[0.76, 0.66, 0.48, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.35, 0.38, 0.4, 1]; TEXTURE="brick"
ANCHOR=(-93.57702803,33.35748168)
FOOTPRINTS=[{'gersId': '4148c9ea-db89-4bc9-b2e5-059950118476', 'version': 2, 'outline': [[-93.5768424, 33.3576063], [-93.5771296, 33.3576124], [-93.5771335, 33.3574832], [-93.5771596, 33.3574837], [-93.5771614, 33.3574265], [-93.5770848, 33.3574249], [-93.5770833, 33.3574747], [-93.5769179, 33.3574712], [-93.5769196, 33.3574177], [-93.5768482, 33.3574162], [-93.5768424, 33.3576063]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000008ebc62fcea6457c0faab110bc6ad40406e63fdb0ef6457c071523d3ec6ad404044fb58c1ef6457c0496f6e02c2ad4040a3a4d12ef06457c0322da006c2ad4040de605e36f06457c0a41ccc26c0ad404032c115f5ee6457c056236019c0ad40405624cbeeee6457c0ded220bbc1ad4040873e0e39ec6457c085a1c49dc1ad4040f89a2f40ec6457c07a41fadcbfad40406a70b614eb6457c0c20765d0bfad40408ebc62fcea6457c0faab110bc6ad4040",-93.57702803,33.35748168)
T,_th=uv_transform(ANG)
def make(): return UVSculptor(PTS,T,_th)

# Footprint uv (u=east along -1.5deg, v=north), from Overture ring:
# main block u-5.12..10.27 v-0.90..14.20; W flank u-9.82..-5.12 v-0.09..14.20;
# E flank u10.27..16.89 v-0.90..14.22; SW 1-storey u-12.24..-5.11 v-6.42..-0.10;
# SE 1-storey u10.26..16.90 v-6.81..-0.89. Front (south) main face v=-0.90.
MAIN=(-5.12,10.27,-0.90,14.20); WF=(-9.82,-5.12,-0.09,14.20); EF=(10.27,16.89,-0.90,14.22)
SW=(-12.24,-5.11,-6.42,-0.10); SE=(10.26,16.90,-6.81,-0.89)
def flat(s,r,h):
    s.walls(r[0],r[1],r[2],r[3],0,h)
    s.box(r[0]+0.25,r[1]-0.25,r[2]+0.25,r[3]-0.25,h-0.35,h-0.18,mat='roof')
    s.band(r[0],r[1],r[2],r[3],h-0.28,h,mat='trim',off=0.05)  # parapet coping
def massing(s):
    flat(s,MAIN,9.6); flat(s,WF,8.4); flat(s,EF,8.4); flat(s,SW,4.6); flat(s,SE,4.6)
def openings(s):
    F=((-5.12,-0.90),(10.27,-0.90))          # south main, 5 bays
    for t in (0.1,0.3,0.7,0.9): s.win(F,t,1.15,2.0,4.1)
    for t,w in ((0.1,1.0),(0.3,1.5),(0.5,1.5),(0.7,1.5),(0.9,1.0)):
        s.win(F,t,w,4.9,8.5)                  # long upper windows, outer narrower
    s.win(F,0.5,1.9,0.9,3.6,'door')           # central double-leaf, raised stoop
    s.win(F,0.5,1.9,3.65,4.35)                # geometric transom screen
    # 1-storey projections: inward-facing window, blank south fronts
    s.win(((-5.11,-6.42),(-5.11,-0.10)),0.5,1.15,1.6,3.7)
    s.win(((10.26,-0.89),(10.26,-6.81)),0.5,1.15,1.6,3.7)
    s.win(((-12.24,-0.10),(-12.24,-6.42)),0.5,1.15,1.6,3.7)   # west face single
    s.win(((16.90,-6.81),(16.90,-0.89)),0.5,1.15,1.6,3.7)     # east mirror
    # shorter 2-storey sections: single south window above projections
    s.win(((-9.82,-0.09),(-5.12,-0.09)),0.5,1.15,5.0,7.4)
    s.win(((10.27,-0.90),(16.89,-0.90)),0.5,1.15,5.0,7.4)
    # west flank elevation: 4 bays, entrance bay 2nd from south + stair window
    W=((-9.82,-0.09),(-9.82,14.20))
    for t in (0.13,0.63,0.88):
        s.win(W,t,1.1,2.0,4.0); s.win(W,t,1.1,5.0,7.4); s.win(W,t,0.9,0.45,1.35)
    s.win(W,0.38,1.7,0.9,3.5,'door'); s.win(W,0.38,1.0,4.2,7.6)
    s.win(W,0.13,1.5,2.0,4.0)                 # paired casements, southern bay
    E=((16.89,14.22),(16.89,-0.90))           # east identical arrangement
    for t in (0.12,0.37,0.87):
        s.win(E,t,1.1,2.0,4.0); s.win(E,t,1.1,5.0,7.4); s.win(E,t,0.9,0.45,1.35)
    s.win(E,0.62,1.7,0.9,3.5,'door'); s.win(E,0.62,1.0,4.2,7.6)
    s.win(E,0.87,1.5,2.0,4.0)
    # rear (north): flanks 1/floor, main 3 bays, upper outer only
    N=((16.89,14.22),(-9.82,14.20))
    for t in (0.06,0.94):
        s.win(N,t,1.1,2.0,4.0); s.win(N,t,1.1,5.0,7.4); s.win(N,t,0.9,0.45,1.35)
    for t,w in ((0.32,1.9),(0.5,2.3),(0.68,1.9)):
        s.win(N,t,w,1.9,4.1)                  # sidelight windows, centre larger
        s.win(N,t-0.035,0.8,0.45,1.35); s.win(N,t+0.035,0.8,0.45,1.35)
    for t in (0.32,0.68): s.win(N,t,1.4,4.9,8.3)
    s.win(N,0.80,1.0,1.2,3.4,'door'); s.win(N,0.80,0.9,4.4,6.2)  # narrow rear projection
def refinement(s):
    # monumental concrete entrance surround + inscription band (lettering not modelled)
    s.box(0.85,4.30,-1.25,-0.88,0.85,4.75,mat='trim')
    s.win(((-5.12,-1.26),(10.27,-1.26)),0.5,1.9,0.9,3.6,'door')
    s.box(0.95,4.20,-1.30,-1.22,4.15,4.62,mat='accent')
    s.steps(((-5.12,-0.90),(10.27,-0.90)),0.5,w=3.4,top=0.9,n=3)
    # relief bands on blank south fronts of 1-storey projections
    for cx,sv in ((-8.68,-6.42),(13.58,-6.81)):
        for dx in (-0.85,0.85): s.box(cx+dx-0.16,cx+dx+0.16,sv-0.17,sv+0.02,1.1,3.5,mat='trim')
        s.box(cx-0.28,cx+0.28,sv-0.17,sv+0.02,3.65,4.2,mat='trim')
        s.box(cx-3.4,cx+3.4,sv-0.14,sv+0.02,3.95,4.18,mat='accent')
    # decorative relief frames around 3 centre front bays (bands between floors)
    for cx in (-0.5,2.57,5.65): s.box(cx-1.0,cx+1.0,-1.02,-0.88,4.25,4.8,mat='trim')
    # square exterior brick chimney at rear, west end of main block
    s.chimney(-4.15,14.55,0,10.3,0.95)
    # side entrance surrounds (smaller, chevron band as accent strip)
    s.box(-10.12,-9.80,4.35,6.45,0.85,3.95,mat='trim')
    s.box(-10.16,-10.08,4.45,6.35,3.55,3.9,mat='accent')
    s.win(((-10.13,-0.09),(-10.13,14.20)),0.38,1.7,0.9,3.5,'door')
    s.box(16.87,17.19,4.35,6.45,0.85,3.95,mat='trim')
    s.win(((17.20,14.22),(17.20,-0.90)),0.62,1.7,0.9,3.5,'door')
    s.box(17.15,17.23,4.45,6.35,3.55,3.9,mat='accent')

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main parapet 9.6m, flanking 2-storey 8.4m, 1-storey projections 4.6m: inferred from 2-storey+basement form in Section 7 (Overture height 6.48m not used as parapet); no measured heights in nomination.',photo_credit="NRHP nomination Text PDF Section 7 (Photos PDF not digitized; no Mapillary panoramas found)")
def build():
    s=make(); massing(s); openings(s); refinement(s); return s
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
