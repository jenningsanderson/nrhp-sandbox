#!/usr/bin/env python3
"""Rodney Court (1100 Pennsylvania Ave., Wilmington).
Evidence: "six-story L-shaped apartment building"; "Light-colored tapestry bricks set in common bond"; "Fenestra steel casement multi-paned windows"; "Cast-stone trimmings highlight the central bay section above the marquise"; "elaborate cast-stone classically-styled parapet flanked by large cement urns"; "scalloped marquise with an amber-colored textured-glass awning"; penthouse (former social hall) on flat roof. Photos pp.1-10 viewed: L-plan, ornate central bay in inner corner, regular casement bays, marquee entrance.
MATCH: Top candidate accepted: exact name, point-in-footprint, score 115. L footprint with chamfered inner corner matches text/photos exactly.
Form: L-plan prism from footprint outline, six floors of casement bays on inner and outer faces, central entrance bay on chamfered inner corner with marquee, cast-stone bands, parapet with urns, rooftop penthouse set back. Uncertainties: Penthouse footprint/size inferred from photos; rear bay rhythm follows front; urns simplified to cylinders.
Frame u at 152.7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000938"; NAME='Rodney Court'; GERS="7b1e7317-7112-4720-b8ad-fb36aae7591f"
ANG=152.7; EAVE=18.5; TOTAL=20.4
WALL=[0.74, 0.63, 0.52, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.18, 0.22, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-75.5571552909091, 39.75234821818182)
FOOTPRINTS=[
 {'gersId': '7b1e7317-7112-4720-b8ad-fb36aae7591f', 'version': 2, 'outline': [[-75.5573177, 39.752312], [-75.5573445, 39.752277], [-75.5569985, 39.7521388], [-75.5569314, 39.7522378], [-75.5571246, 39.752312], [-75.5571165, 39.7523368], [-75.5571353, 39.752376], [-75.5571514, 39.7523904], [-75.5570495, 39.7525327], [-75.5571836, 39.7525863], [-75.5573552, 39.7523306], [-75.5573177, 39.752312]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000c000000d8bedb17abe352c0b63176c24be04340c0064488abe352c03944dc9c4ae04340f35a09dda5e352c0be068e1546e04340644799c3a4e352c052e8065449e043400333f0eda7e352c0b63176c24be04340f8e3f6cba7e352c0e5c97f924ce043409e3cd11aa8e352c0cc2555db4de04340eb7a585ea8e352c085e920544ee043403430f2b2a6e352c0d6d5d3fd52e0434086f766e5a8e352c075f574bf54e043405b1025b5abe352c0d9637d5e4ce04340d8bedb17abe352c0b63176c24be04340",-75.5571552909091,39.75234821818182)
T,_th=uv_transform(ANG)
def bx(s,u0,u1,v0,v1,h0,h1,mat='trim'):
    s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)

OUT=[(10.5,9.9),(10.8,14.4),(-22.5,14.4),(-22.6,2.1),(-4.2,2.4),(-3.5,-0.4),(-0.1,-3.5),(1.8,-4.3),(1.3,-22.3),(14.2,-22.3),(14.3,9.6)]
def massing(s):
    s.prism(OUT,0,18.5,mat='wall')
    bx(s,-22.6,14.3,2.2,14.4,18.5,19.2,mat='roof'); bx(s,1.3,14.3,-22.3,14.4,18.5,19.2,mat='roof')  # flat roof/parapet caps per wing
    bx(s,-16,6,5,12,19.2,21.0,mat='wall')  # rooftop penthouse, north wing
    bx(s,4,12,-18,-2,19.2,20.6,mat='wall')  # penthouse, east wing
def openings(s):
    faces=[((-22.6,2.2),(-4.2,2.4)),((1.5,-22.3),(1.8,-4.3)),((-22.6,14.4),(10.8,14.4)),((14.3,-22.3),(14.3,9.6)),((-22.6,2.2),(-22.6,14.4)),((1.3,-22.3),(14.2,-22.3))]
    for a,b in faces:
        L=((b[0]-a[0])**2+(b[1]-a[1])**2)**.5; n=max(2,int(L//3.4))
        for f in range(6):
            z=0.9+f*3.0
            for i in range(n):
                t=(i+0.5)/n
                if f==0 and a[0]==-22.6 and a[1]==2.2 and i>=n-1: continue
                s.win((a,b),t,1.25,z,z+1.75)
    # central bay on chamfered inner corner: door + stacked windows
    seg=((-4.2,2.4),(1.8,-4.3))
    s.win(seg,0.5,2.0,0.1,3.1,"arch")
    for f in range(1,6): s.win(seg,0.5,1.5,0.9+f*3.0,2.65+f*3.0)
def refine(s):
    seg=((-4.2,2.4),(1.8,-4.3))
    # marquee canopy over entrance, projecting SW of chamfer
    bx(s,-4.6,0.8,-4.8,-0.4,3.25,3.55,mat='accent')
    for f in (1,2,3): s.win(seg,0.5,2.3,2.75+f*3.0,3.05+f*3.0,mat='trim')  # cast-stone spandrel bands
    # elaborate central parapet + urns
    bx(s,-4.4,2.0,-4.5,2.6,18.5,19.9,mat='trim')
    bx(s,-3.6,1.2,-3.7,1.8,19.9,20.4,mat='trim')
    for u,v in ((-4.0,2.2),(1.6,-4.1),(-4.0,-4.1),(1.6,2.2)): s.cyl(u,v,0.42,19.9,20.9,mat='trim',seg=10)
    s.steps(seg,0.5,w=2.6,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Six stories: eave/parapet 18.5 m, central-bay parapet 20.4 m (Overture height 12.32 m is well below six stories, not used).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
