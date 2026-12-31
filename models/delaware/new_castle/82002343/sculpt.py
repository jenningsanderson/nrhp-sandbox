#!/usr/bin/env python3
"""Exchange Building (154-158 E. Main St., Newark).
Evidence: NPS Text Sec.7 + Photo 56 viewed. Three-story rectangular five-bay Second Empire, deep
mansard roof enclosing third floor, patterned slate, brick stuccoed mustard yellow with gray trim,
segmental-arched 2/2 sash, panelled shutters 1st+2nd south facade, third-floor dormer windows with
heavy pedimented cornices, molded cornice with notched brackets at roof base, narrow exterior
chimney centre of main facade, three E. Main entrances, double doors NE rear. Parcel 70 ft frontage
x 91 ft depth on Choate St. MATCH REASSIGNED: matches-file top candidate 7e6ddc90 'Willard Hall
Education Building' (score 90, point-in-footprint, 2304 m2) is ~720 m west of 154-158 E. Main --
NRHP point (-75.75530,39.68358) contradicts the E. Main/Choate address. Chosen 63498f48 'Klondike
Kate's' v2, 444 m2, 23.0x25.2 m at 39.68361,-75.74694 (Klondike Kate's occupies the Exchange
Building ground floor). Identity confident by occupant/address/size (frontage ~21 m vs 70 ft
parcel). Anchor unverified.
Frame u at 7 deg from east, v 90 deg CCW; anchor = primary footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import sys
from pathlib import Path
REF="82002343"; NAME='Exchange Building'; GERS="63498f48-fe3d-4617-92c8-a649fb10f6cd"
ANG=7; EAVE=7.0; TOTAL=11.4
WALL=[0.78, 0.62, 0.28, 1]; ROOF=[0.36, 0.38, 0.44, 1]; ACCENT=[0.42, 0.44, 0.46, 1]; TEXTURE="stucco"
ANCHOR=(-75.74692420000001, 39.68375234444444)
FOOTPRINTS=[
 {'gersId': '63498f48-fe3d-4617-92c8-a649fb10f6cd', 'version': 2, 'outline': [[-75.7468202, 39.6836441], [-75.7468343, 39.6837618], [-75.7468465, 39.6838361], [-75.7468969, 39.6838334], [-75.7469055, 39.6838557], [-75.7470887, 39.683822], [-75.7470598, 39.6837458], [-75.7470457, 39.6836281], [-75.7468202, 39.6836441]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000080bff3e6cbef52c03bcd5da681d74340fd811722ccef52c086a0b48185d7434074284355ccef52c07fa9faf087d74340f6bea728cdef52c0cc7454da87d74340f6ecb94ccdef52c07357659588d74340846d1f4dd0ef52c08524b37a87d74340014ae8d3cfef52c080e37cfb84d743408487c498cfef52c03510262081d7434080bff3e6cbef52c03bcd5da681d74340',-75.74692420000001,39.68375234444444)
T,_th=uv_transform(ANG)

def massing(s):
    # u ENE along E. Main (south facade v=-13), v NNE depth to rear; west side on Choate St
    s.box(-12.2,8.0,-13.2,10.6,0,0.35,mat='accent')
    s.walls(-12.0,7.8,-13.0,9.6,0,7.0)  # two stuccoed stories below mansard
    # Deep steep mansard enclosing 3rd floor (Photo 56): near-vertical slate
    # frustum inset only 1.7 m over 4.05 m rise (~67 deg), not a shallow hip;
    # shallow upper slope to a flat crown. Patterned-slate courses as thin
    # accent bands following the slope.
    def frustum(r0,h0,r1,h1,mat='roof'):
        a=[(r0[0],r0[2]),(r0[1],r0[2]),(r0[1],r0[3]),(r0[0],r0[3])]
        b=[(r1[0],r1[2]),(r1[1],r1[2]),(r1[1],r1[3]),(r1[0],r1[3])]
        for k in range(4):
            s.B.roof_quad(mat,(s.T(*a[k]),h0),(s.T(*a[(k+1)%4]),h0),
                          (s.T(*b[(k+1)%4]),h1),(s.T(*b[k]),h1))
    base=(-12.35,8.15,-13.35,9.95); top=(-10.65,6.45,-11.65,8.25)
    frustum(base,7.0,top,11.05)
    for f in (0.28,0.52,0.76):  # slate course bands, slightly proud of slope
        r=tuple(base[i]+(top[i]-base[i])*f+( -0.035 if i%2==0 else 0.035) for i in range(4))
        r2=tuple(base[i]+(top[i]-base[i])*(f+0.035)+(-0.035 if i%2==0 else 0.035) for i in range(4))
        frustum(r,7.0+4.05*f,r2,7.0+4.05*(f+0.035),mat='accent')
    frustum(top,11.05,(-9.5,5.3,-10.5,7.1),11.4)  # shallow upper slope
    s.box(-9.5,5.3,-10.5,7.1,11.32,11.4,mat='roof')  # flat mansard crown
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    bays=[-9.6+3.9*i for i in range(5)]  # five-bay south facade
    for u in bays:
        W(((u,-13.0),(u+0.9,-13.0)),[0.5],1.05,3.9,6.3,"arch")  # segmental-arched 2/2, second story
    for u in (bays[0],bays[2]):  # ground windows only where no door bay
        W(((u,-13.0),(u+0.9,-13.0)),[0.5],1.05,0.9,3.1,"arch")
    s.win(((-6.2,-13.0),(-5.0,-13.0)),0.5,1.2,0.15,3.0,"door")  # single door
    s.win(((0.4,-13.0),(2.0,-13.0)),0.5,1.6,0.15,3.2,"door")  # double doors, stained-glass transom
    s.win(((5.2,-13.0),(6.8,-13.0)),0.5,1.6,0.15,3.0,"door")  # modern plate-glass doors
    for v in (-9.5,-5.5,-1.5,2.5,6.0):  # west (Choate) side, Photo 56 left
        W(((-12.0,v),(-12.0,v+0.9)),[0.5],1.0,0.9,3.1,"arch"); W(((-12.0,v),(-12.0,v+0.9)),[0.5],1.0,3.9,6.3,"arch")
    for v in (-9.5,-5.5,-1.5,2.5):  # east side
        W(((7.8,v),(7.8,v+0.9)),[0.5],1.0,0.9,3.1,"arch"); W(((7.8,v),(7.8,v+0.9)),[0.5],1.0,3.9,6.3,"arch")
    for u in (-8.0,-3.5,1.0,5.0):  # rear
        W(((u,9.6),(u+0.9,9.6)),[0.5],1.0,3.9,6.3,"arch")
    s.win(((5.6,9.6),(7.2,9.6)),0.5,1.6,0.15,3.1,"door")  # original double doors NE rear (text)
def refine(s):
    # mansard dormers with heavy pedimented cornices: 5 south, 4 west, 3 east (Photo 56)
    # Smaller tall narrow dormers set into the steep slope, heavy pediment cap
    for u in (-9.15,-5.25,-1.35,2.55,6.45):
        s.dormer(u,-13.25,"S",7.55,w=0.92,h=2.0,depth=0.95)
        s.box(u-0.62,u+0.62,-13.32,-12.95,9.62,9.82,mat='accent')
    for v in (-8.5,-4.5,-0.5,3.5):
        s.dormer(-12.25,v,"W",7.55,w=0.92,h=2.0,depth=0.95)
        s.box(-12.32,-11.95,v-0.62,v+0.62,9.62,9.82,mat='accent')
    for v in (-8.5,-4.5,-0.5):
        s.dormer(8.05,v,"E",7.55,w=0.92,h=2.0,depth=0.95)
        s.box(7.75,8.12,v-0.62,v+0.62,9.62,9.82,mat='accent')
    s.band(-12.0,7.8,-13.0,9.6,6.65,7.0,mat='accent',off=0.14)  # grey molded cornice at mansard base
    s.brackets(((-12.0,-13.15),(7.8,-13.15)),6.65,n=13)  # notched brackets
    for i,u in enumerate(-9.6+3.9*i for i in range(5)):  # panelled shutters (text); ground only at window bays
        for h0,h1 in (((0.9,3.1),(3.9,6.3)) if i in (0,2) else ((3.9,6.3),)):
            s.box(u-0.45,u-0.08,-13.12,-13.0,h0,h1,mat='accent'); s.box(u+0.98,u+1.35,-13.12,-13.0,h0,h1,mat='accent')
    s.box(-2.35,-1.65,-13.45,-12.95,0,11.9,mat='wall')  # narrow exterior chimney centre of main facade (text/Photo 56)
    s.box(-2.5,-1.5,-13.55,-12.9,11.7,11.95,mat='accent')
    s.roof_shed_v(-7.5,3.5,-14.6,-13.0,3.15,3.55,over=0.1)  # storefront awning (Photo 56)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Cornice 7.0 m (2 stories below mansard), mansard top 11.4 m (3rd floor in roof) from Photo 56; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
