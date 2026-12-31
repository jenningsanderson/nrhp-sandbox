#!/usr/bin/env python3
"""Casa Grande Dispatch (02000747), 109 E. Second St., Casa Grande.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-az4-0). Casa Grande Dispatch: Commercial/Mission Revival brick newspaper office, original 50x100ft lot building doubled by post-1940 side/rear additions, flat parapet roof with pediment-shaped Mission parapet and ornamental brick coping, large brick arch on front facade with display window, exposed brick pilasters, large storefront. Photo: dominant arched brick front, lower side addition right.
MATCH: score 34.1, dist 5.9m, area 918m2 matching original ~465m2 doubled by additions; rival 253m2 at 7.1m rejected as neighbour (size convergence to doubled building). Exact polygon prism, arch on modelled SW front segment. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -32.6deg from footprint longest edge; modelled walls are the
decomposed footprint rectangles/polygon in build(), openings only on those walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000747"; NAME="Casa Grande Dispatch"; GERS="abd3366f-fdbd-4aa5-a9f0-a489f13ad1a4"
ANG=-32.6; EAVE=4.6; TOTAL=5.9
WALL=[0.52, 0.28, 0.2]; ROOF=[0.58, 0.27, 0.17]; ACCENT=[0.14, 0.18, 0.22]; TEXTURE="brick"  # roof palette = red clay tile, addition porch
ANCHOR=(-111.75335999,32.87666011)
FOOTPRINTS=[{'gersId': 'abd3366f-fdbd-4aa5-a9f0-a489f13ad1a4', 'version': 1, 'outline': [[-111.7533896, 32.8768893], [-111.7535439, 32.8766887], [-111.7535934, 32.8766239], [-111.753512, 32.876579], [-111.7534124, 32.8767081], [-111.7533436, 32.8766706], [-111.7533551, 32.8766558], [-111.7532822, 32.8766162], [-111.7532988, 32.8765946], [-111.753181, 32.8765308], [-111.7530479, 32.8767042], [-111.7533896, 32.8768893]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c0000006149038937f05bc02edb98e83d7040406ba631103af05bc0eaa2d75537704040d0decfdf3af05bc02cb24236357040403049658a39f05bc021ae9cbd33704040a899a4e837f05bc0b4d194f837704040a82913c836f05bc0ae2e02be3670404096314ff836f05bc0a36cdb41367040402c6a8bc635f05bc06812abf5347040406d872b0c36f05bc0d36c794034704040fdbd141e34f05bc0e6f747293270404093b4d1ef31f05bc007a2ddd7377040406149038937f05bc02edb98e83d704040",-111.75335999,32.87666011)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def _box(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    s.box=_box  # uv-aligned boxes (lib box yaw misaligns on angled frames)
    def rect(u0,u1,v0,v1,h,cap='accent'):
        s.walls(u0,u1,v0,v1,0,h); s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h-0.02,h,mat='wall',cap=cap)

    POLY=[(-16.0,19.8),(-16.2,-6.6),(-16.2,-15.1),(-7.1,-15.2),(-7.0,1.8),(0.7,1.8),(0.6,-0.2),(8.7,-0.2),(8.7,-3.0),(21.8,-3.0),(21.9,19.8)]
    s.prism(POLY,0,4.6,mat='wall',cap='accent')
#STAGE2
    F=((-16.2,-15.15),(-7.1,-15.15)); Add=((8.7,-3.0),(21.8,-3.0)); Side=((21.9,-3.0),(21.9,19.8)); Bk=((21.9,19.8),(-16.0,19.8))
    s.win(F,0.5,5.9,0.25,4.2,'arch')  # defining large brick arch + display window, fills one-bay front
    s.win(Add,0.5,1.15,0.15,2.7,'door')  # entry moved to side facade, under tile porch
    for t in (0.16,0.84): s.win(Add,t,2.0,0.8,3.2)
    for t in (0.3,0.6,0.85): s.win(Side,t,1.6,1.0,3.2)
    for t in (0.25,0.55,0.85): s.win(Bk,t,1.6,1.2,3.2)
#STAGE3
    s.box(-16.4,-6.9,-15.55,-15.0,4.6,5.55,mat='wall')  # pediment parapet over arch front
    s.box(-13.2,-10.1,-15.55,-15.0,5.55,5.9,mat='wall')  # pediment peak
    s.box(-16.4,-6.9,-15.6,-15.05,4.35,4.6,mat='trim')  # brick coping band
    for u in (-16.0,-7.3): s.box(u-0.35,u+0.35,-15.55,-14.95,0,4.6,mat='wall')  # pilasters
    # Post-1940 addition distinguished: pale stucco concrete-block skin (trim)
    # wrapping side/rear, vs original brick front; stepped parapet; tile porch.
    s.box(8.7,21.8,-3.22,-2.92,0,4.55,mat='trim')      # addition front/side face
    s.box(21.72,22.02,-3.0,19.8,0,4.55,mat='trim')     # addition side
    s.box(-16.0,21.9,19.62,19.92,0,4.55,mat='trim')    # addition rear wrap
    s.box(-7.0,8.7,1.62,1.92,0,4.55,mat='trim')        # narrow side addition notch face
    s.box(0.6,8.7,-0.38,-0.08,0,4.55,mat='trim')
    for a,b,h in ((8.7,13.0,5.05),(13.0,17.4,5.35),(17.4,21.9,5.05)):  # stepped addition parapet
        s.box(a,b,-3.25,-2.9,4.55,h,mat='trim')
    for a,b,h in ((-3.0,4.0,5.05),(4.0,12.0,5.35),(12.0,19.8,5.05)):
        s.box(21.7,22.05,a,b,4.55,h,mat='trim')
    for a,b,h in ((-16.0,-2.0,5.05),(-2.0,10.0,5.35),(10.0,21.9,5.05)):
        s.box(a,b,19.6,19.95,4.55,h,mat='trim')
    s.roof_shed_v(12.6,17.9,-5.1,-3.0,2.85,3.45,over=0.15,mat='roof')  # red clay-tile shed porch
    for u in (12.9,17.6): s.column(u,-4.9,0,2.85,0.1,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.9m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
