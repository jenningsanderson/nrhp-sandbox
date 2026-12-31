#!/usr/bin/env python3
"""Lake Hotel, Yellowstone National Park (91000637).
Evidence read/seen: NPS nomination Section 7 + continuation sheets and
photos (dining portico from the south, facade from the southwest; rest
interiors) in the shared Wyoming NPS cache. Three-and-a-half-storey
Colonial Revival hotel facing south over Lake Yellowstone, ~700 ft
facade: 1891 main block, 1903 full-height Roman Ionic porticoes (four
fluted columns, full entablature, tall equilateral pediment, clapboard
tympanum with lunette, third-floor balconies), 1922-23 flat-roofed East
Wing angling southeast (25 alternating wide/narrow bays, full
entablature with widely projecting cornice, parapet with cornice,
wood-shingle pent roof, continuous beltcourse at third-floor sills,
semicircular three-storey Tuscan portico with two fluted columns and
two pilasters), 1928 one-storey semi-octagonal Solarium (five
plate-glass planes) and two-storey semi-octagonal Dining/West Wing
(projecting bay windows), one-storey porte cochere on square columns,
kitchen wing north, semi-octagonal lobby extension, tall brick lobby
chimney extending well above the roof. Bright yellow narrow clapboard
(wall texture carries the colour), white Colonial Revival trim, black
sash, wood-shingle roofs, plate-glass first floor, 18/18 upper sash,
bull's-eye windows, pedimented dormers.
Match: candidate 4bae4796 v2 named "Lake Yellowstone Hotel" (5032.5 m2,
3.1 m from NRHP point); bbox 220.7x77.8 m tracks the 213 m facade,
solarium/porte-cochere projections, kitchen wing and angled East Wing.
footprintProblem: none. Stage-5 fix (independent stage-3 judge, mean
3.20): taller portico pediments with legible lunettes/balconies, East
Wing entablature/parapet/pent roof/beltcourse/alternating bays and a
massed Tuscan portico, solarium and dining semi-octagon glazing,
brighter yellow, larger plate glass, pedimented dormers, taller
chimney, square-column porte cochere. Local frame u east / v north;
origin = footprint ring vertex-mean, never NRHP point.
No arguments; writes candidate.gltf beside itself. No generic
generator, no photo textures, no Mapillary. Held, pending re-judge."""
FOOTPRINTS=[{'gersId': '4bae4796-29ff-468e-8cb8-15af014eba8d', 'version': 2, 'outline': [[-110.4008416, 44.5503199], [-110.4009569, 44.5503237], [-110.4009542, 44.550295], [-110.4009972, 44.550295], [-110.4010025, 44.5502052], [-110.4011179, 44.550209], [-110.4011232, 44.5501287], [-110.4011608, 44.5501268], [-110.4011715, 44.5499816], [-110.4012037, 44.5499816], [-110.4012439, 44.5499471], [-110.4012573, 44.5498669], [-110.4012117, 44.5498267], [-110.4010382, 44.549827], [-110.4009926, 44.549827], [-110.4009945, 44.5497828], [-110.4008102, 44.5497754], [-110.4008014, 44.5498344], [-110.4007289, 44.5498305], [-110.400737, 44.5496872], [-110.400711, 44.5496416], [-110.4006833, 44.5496241], [-110.4006082, 44.5496203], [-110.4005492, 44.5496451], [-110.4005439, 44.5497675], [-110.4004025, 44.5497639], [-110.4004017, 44.549735], [-110.4003569, 44.5497334], [-110.4003534, 44.5497063], [-110.3999994, 44.5496872], [-110.3999913, 44.5498095], [-110.3998626, 44.5498095], [-110.3998634, 44.549762], [-110.3996998, 44.5497486], [-110.3996882, 44.5498133], [-110.3992644, 44.5497675], [-110.3992028, 44.5497636], [-110.3985027, 44.5496891], [-110.3984759, 44.5498133], [-110.3996373, 44.549928], [-110.3997446, 44.5499319], [-110.3998894, 44.5499414], [-110.3998921, 44.5499223], [-110.4002622, 44.5499338], [-110.4002649, 44.5499529], [-110.4004902, 44.5499548], [-110.4004661, 44.5500523], [-110.4006082, 44.550058], [-110.4006117, 44.5499723], [-110.4008389, 44.5499835], [-110.4008416, 44.5503199]]}]
import math, sys
from pathlib import Path
REF="91000637"; NAME="Lake Hotel"
GERS="4bae4796-29ff-468e-8cb8-15af014eba8d"
ANG=0; EAVE=11.0; TOTAL=19.4
WALL=[1.0,0.86,0.30,1]; ROOF=[0.31,0.27,0.24,1]; ACCENT=[0.07,0.08,0.09,1]; TEXTURE="clapboard"
ANCHOR=(-110.4004442, 44.5498921)
WKB="0103000000010000003300000016b88663a7995bc0436beae170464640c1262147a9995bc05bdbca0171464640680cce3ba9995bc07f130a117046464068f228f0a9995bc07f130a117046464050c76306aa995bc0690bbe1f6d464640c69569eaab995bc0817b9e3f6d464640ae6aa400ac995bc0a68b039e6a464640fb1b599eac995bc09a53138e6a46464096253acbac995bc06db30ccc6546464030a24852ad995bc06db30ccc654646400c0ee5faad995bc0d883a4aa6446464000321933ae995bc09253e009624646407291d673ad995bc0da7ba7b860464640975c209caa995bc099ba2bbb6046464008bcdddca9995bc099ba2bbb604646400ed8d5e4a9995bc0a0f364485f464640ce39d3dfa6995bc09a92510a5f4646403a4ceabaa6995bc09f1b3ff960464640f903d48aa5995bc0f2eb87d8604646400553cdaca5995bc0d18371265c4646407009c03fa5995bc0b442eca75a4646406a6391cba4995bc0f64b1f155a4646409a609390a3995bc0dedb3ef559464640189c1c99a2995bc00d7448c55a46464030c7e182a2995bc0ac730cc85e46464025afce31a0995bc0be82d9a95e464640d2b0732ea0995bc0b83b6bb75d464640970e8c729f995bc06b42ffa95d464640eaf5dd639f995bc0dc73aac65c464640db5a159799995bc0d18371265c464640cf0b1c7599995bc0dbc35e286046464030794d5997995bc0dbc35e28604646408377a85c97995bc0b24ae9995e464640ef4d78ae94995bc0ca0281295e46464037e6d07d94995bc0f2333f4860464640411d458c8d995bc0ac730cc85e4646402f9ee6898c995bc0ff4355a75e46464088f7771181995bc0ddbb61365c464640a0af0fa180995bc0f2333f4860464640c07053a893995bc0cd936b0a644646402bf05f6a95995bc079c3222b6446464018c1b5c997995bc0b5dbd37a6446464071db08d597995bc0a9eb9ada63464640cdb458e59d995bc085fb123b6446464026cfabf09d995bc091eb4bdb6446464095d7a5a1a1995bc09d233ceb6446464007aa903ca1995bc077cb1f1d684646409a609390a3995bc09b73f04c684646404779419fa3995bc05b1a097e65464640bc9d3358a7995bc079ebfcdb6546464016b88663a7995bc0436beae170464640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder, P
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def balcony(s,u,v):
    """Third-floor balcony: slab, consoles, baluster rail (white trim)."""
    s.box(u-1.05,u+1.05,v-1.15,v,8.30,8.52,"trim")
    for dx in (-0.8,0.8):
        s.box(u+dx-0.16,u+dx+0.16,v-0.95,v,7.85,8.30,"trim")
    s.rail(((u-1.05,v-1.12),(u+1.05,v-1.12)),8.52,9.50,n=8)

def portico(s,cx,vfront,vback,top=11.0,ped=17.8):
    """Full-height Roman Ionic portico: 4 columns, deep entablature,
    tall pediment, yellow tympanum with white rake, lunette, terrace."""
    for dx in (-5.4,-1.8,1.8,5.4):
        s.column(cx+dx,vfront,0.65,top-0.85,r=0.52,mat="trim")
        s.box(cx+dx-0.70,cx+dx+0.70,vfront-0.70,vfront+0.70,0,0.65,"trim")
    s.box(cx-7.3,cx+7.3,vfront-0.65,vback,top-0.85,top,"trim")
    s.box(cx-7.55,cx+7.55,vfront-0.85,vback,top-0.28,top,"trim")
    s.roof_gable(cx-7.3,cx+7.3,vfront-0.65,vback,top,ped,axis="v",
                 over=0.35,mat="roof",gable="wall")
    # White rake trim up both pediment slopes on the front tympanum.
    vf=vfront-0.72  # south of the tympanum plane
    for sgn in (-1,1):
        a=(cx+sgn*7.45,vf); b=(cx,vf)
        s.B.g.quad("trim",P(T(*a),top-0.05),P(T(a[0]-sgn*0.55,a[1]),top+0.55),
                   P(T(b[0]-sgn*0.55,b[1]),ped-0.55),P(T(*b),ped+0.05))
    # Lunette window centred in the tympanum.
    s.win(((cx-1.6,vf-0.05),(cx+1.6,vf-0.05)),0.5,3.1,12.35,15.45,"disc")
    s.box(cx-8.3,cx+8.3,vfront-1.25,vback,0,0.55,"trim")  # terrace
    for dx in (-7.6,7.6):  # paneled pedestals at terrace ends
        s.box(cx+dx-0.55,cx+dx+0.55,vfront-1.25,vfront-0.15,0.55,1.75,"trim")
    s.rail(((cx-7.0,vfront-1.18),(cx+7.0,vfront-1.18)),0.55,1.55,n=24)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=3.0)
    s.B.c=(10,0)
    # Massing west to east. Dining/West Wing: 2-storey semi-octagon,
    # flat roof; kitchen wing stepping north behind it.
    dining=[(-64,-3),(-61,-7),(-47,-7),(-47,10),(-58,10),(-64,6)]
    s.prism(dining,0,7.6,cap="roof")
    s.walls(-58,-34,10,34,0,7.2); s.box(-58.3,-33.7,9.7,34.3,7.2,7.55,"roof")
    s.walls(-52,-32,34,46,0,6.4); s.box(-52.3,-31.7,33.7,46.3,6.4,6.75,"roof")
    # 1891 main block + old East Wing: 3.5-storey gabled ranges.
    s.walls(-47,7,-7,7,0,11.0); s.roof_gable(-47,7,-7,7,11.0,15.0,axis="u",over=0.45)
    s.walls(7,46,-9,6,0,10.5); s.roof_gable(7,46,-9,6,10.5,14.2,axis="u",over=0.45)
    # North lobby semi-octagon + gabled north wing behind the centre.
    s.prism([(-14,7),(-2,7),(0,13),(-3,18),(-13,18),(-15,12)],0,7.0,cap="roof")
    s.walls(-13,-3,18,30,0,10.0); s.roof_gable(-13,-3,18,30,10.0,13.6,axis="v",over=0.4)
    # Solarium: 1-storey semi-octagon, five plate-glass planes, white
    # entablature and flat roof slab.
    sol=[(-44,-7),(-43,-12),(-38,-13.5),(-33,-13.5),(-29,-12),(-29,-7)]
    s.B.c=(-36.5,-7)
    s.prism(sol,0,4.6,cap="roof")
    s.prism(sol,4.55,4.85,mat="roof",cap="roof")
    for i in range(len(sol)-1):
        p,q=sol[i],sol[i+1]; L=math.hypot(q[0]-p[0],q[1]-p[1])
        if q[1]<=-7 and p[1]<=-7:
            s.win((p,q),0.5,L*0.80,0.65,3.95,"rect")
        s.seg(p,q,3.95,4.60,mat="trim",off=0.16)
        s.seg(p,q,0,0.55,mat="trim",off=0.10)
    s.B.c=(10,0)
    # Porte cochere: flat canopy on square columns both sides, deep
    # white entablature, drive slab.
    s.box(-16,4,-18,-7,0,0.30,"trim")
    s.box(-16.4,4.4,-18.4,-6.8,3.85,4.55,"trim")
    s.box(-16.7,4.7,-18.7,-6.6,4.55,4.85,"roof")
    for u in (-15,-10,-5,0,3.2):
        for v in (-17.3,-8.2):
            s.box(u-0.34,u+0.34,v-0.34,v+0.34,0.30,3.85,"trim")
            s.box(u-0.48,u+0.48,v-0.48,v+0.48,0,0.45,"trim")
    # New East Wing: flat-roofed range angling southeast.
    wing=[(46,-13),(98,-15),(154,-22),(156,-9),(100,0),(64,4),(46,6)]
    s.prism(wing,0,11.0,cap="roof")
    # White entablature + parapet + shingle pent roof + beltcourse on
    # the south (angled), east and north faces.
    s.B.c=(100,-8)
    for p,q in (((48,-13.4),(152,-21.6)),((152,-21.6),(155.5,-9.5)),
                ((155.5,-9.5),(100,-0.6))):
        s.seg(p,q,9.70,11.0,mat="trim",off=0.22)    # entablature
        s.seg(p,q,11.0,11.75,mat="trim",off=0.15)   # parapet
        s.seg(p,q,7.75,8.40,mat="trim",off=0.30)    # beltcourse
        s.seg(p,q,0,0.70,mat="trim",off=0.12)       # skirt board
        # Pent roof: sloped shingle strip over the entablature cornice.
        dx,dy=q[0]-p[0],q[1]-p[1]; L=math.hypot(dx,dy)
        n=(dy/L,-dx/L)
        if n[1]>0 and p[1]<-5: n=(-n[0],-n[1])
        for i in range(10):
            a=(p[0]+dx*i/10,p[1]+dy*i/10); b=(p[0]+dx*(i+1)/10,p[1]+dy*(i+1)/10)
            s.B.g.quad("roof",P(T(a[0]+n[0]*1.05,a[1]+n[1]*1.05),10.45),
                       P(T(b[0]+n[0]*1.05,b[1]+n[1]*1.05),10.45),
                       P(T(b[0]+n[0]*0.10,b[1]+n[1]*0.10),11.45),
                       P(T(a[0]+n[0]*0.10,a[1]+n[1]*0.10),11.45))
    s.B.c=(10,0)
    # Semicircular Tuscan portico centred on the East Wing: terrace,
    # two fluted columns + two pilasters, massed semicircular
    # entablature ring and flat roof.
    cx,cy,R=104,-15.8,7.4
    arc=[(cx+R*math.cos(math.pi+math.pi*i/12),cy+R*math.sin(math.pi+math.pi*i/12))
         for i in range(13)]
    s.prism(arc+[(cx,cy)],0,0.45,mat="trim",cap="trim")          # terrace
    ring=arc+[(cx+(R-1.5)*math.cos(math.pi+math.pi*i/12),
               cy+(R-1.5)*math.sin(math.pi+math.pi*i/12)) for i in range(12,-1,-1)]
    s.prism(ring,9.95,10.95,mat="trim",cap="trim")               # entablature
    s.prism(arc+[(cx,cy)],10.95,11.25,mat="roof",cap="roof")     # flat roof
    for dx in (-4.4,4.4):  # the two documented fluted columns
        s.column(cx+dx,cy-5.9,0.45,9.95,r=0.58,mat="trim")
        s.box(cx+dx-0.75,cx+dx+0.75,cy-6.65,cy-5.15,0,0.60,"trim")
    for dx in (-6.9,6.9):  # pilasters at the walling
        s.box(cx+dx-0.45,cx+dx+0.45,cy-1.1,cy+0.3,0,9.95,"trim")
    s.win(((cx-1.1,cy-0.4),(cx+1.1,cy-0.4)),0.5,2.0,0.45,3.9,"rect")  # doorway
    # The three Ionic porticoes (dining, central, east).
    portico(s,-54,-12.5,-7)
    portico(s,-23,-12.5,-7)
    portico(s,24,-15.5,-9)
    # South facade openings: large plate glass first floor, 18/18 upper.
    def south(u,v):
        s.win(((u-0.85,v),(u+0.85,v)),0.5,1.65,0.85,4.15,"rect")
        s.win(((u-0.58,v),(u+0.58,v)),0.5,1.12,5.15,7.95,"rect")
        s.win(((u-0.58,v),(u+0.58,v)),0.5,1.12,8.55,10.65,"rect")
    for u in range(-45,6,3):
        if -44<u<-28 or -31<u<-15:
            s.win(((u-0.58,-7),(u+0.58,-7)),0.5,1.12,5.15,7.95,"rect")
            s.win(((u-0.58,-7),(u+0.58,-7)),0.5,1.12,8.55,10.65,"rect")
        else: south(u,-7)
    for cx,v in ((-54,-7),(-23,-7),(24,-9)):  # balconies behind porticoes
        for dx in (-4,0,4): balcony(s,cx+dx,v)
    for u in (-38,-34): balcony(s,u,-7)       # two central, above solarium
    for u in (12,36):  # bull's-eye windows, old East Wing, three floors
        for h in (2.6,6.6,9.6):
            s.win(((u-0.55,-9),(u+0.55,-9)),0.5,1.05,h-0.52,h+0.52,"disc")
    for u in range(10,45,4): south(u,-9)      # old East Wing nine bays
    # Dining wing: projecting bay windows each plane, 3 south bays.
    for u in (-59,-54,-49):
        s.box(u-1.35,u+1.35,-8.1,-7,0.55,4.45,"wall")
        s.win(((u-1.05,-8.1),(u+1.05,-8.1)),0.5,2.0,0.85,4.15,"rect")
        s.box(u-1.5,u+1.5,-8.25,-6.9,4.45,4.75,"trim")
    for p,q in (((-64,-3),(-61,-7)),((-64,6),(-64,-3))):
        L=math.hypot(q[0]-p[0],q[1]-p[1])
        s.win((p,q),0.5,L*0.62,0.85,4.15,"rect")
    for u in (-59,-51):  # second floor over end bays; pair over centre
        s.win(((u-0.55,-7),(u+0.55,-7)),0.5,1.05,5.15,7.15,"rect")
    for u in (-55.2,-52.8):
        s.win(((u-0.5,-7),(u+0.5,-7)),0.5,0.95,5.15,7.15,"rect")
    s.B.c=(-55,1)
    for i in range(len(dining)-1):  # dining entablature + skirt
        s.seg(dining[i],dining[i+1],6.95,7.60,mat="trim",off=0.16)
        s.seg(dining[i],dining[i+1],0,0.65,mat="trim",off=0.10)
    s.B.c=(10,0)
    # Pedimented dormers, white-framed, on both gabled ranges.
    for u,v,base in ((-40,-5.7,11.0),(-23,-5.7,11.0),(-6,-5.7,11.0),
                     (16,-7.7,10.5),(26,-7.7,10.5),(36,-7.7,10.5)):
        s.seg((u-1.35,v-0.06),(u+1.35,v-0.06),base+0.05,base+2.45,mat="trim",off=0.05)
        s.dormer(u,v,"S",base,w=2.7,h=2.4,depth=3.0)
    # East Wing 25 alternating wide/narrow bays, three floors; east end.
    for k in range(25):
        t=k/24; u=52+98*t; v=-13.9-7.4*t
        w=1.95 if k%2==0 else 0.82
        for h0,h1 in ((0.9,3.9),(4.7,7.7),(8.35,9.95)):
            s.win(((u-w/2,v),(u+w/2,v)),0.5,w,h0,h1,"rect")
    for v in (-18,-14.5,-11):
        for h0,h1 in ((0.9,3.9),(4.7,7.7),(8.35,9.95)):
            s.win(((155.2,v-0.6),(155.2,v+0.6)),0.5,1.15,h0,h1,"rect")
    s.B.c=(100,-8)  # East Wing north elevation, similar alternating bays
    for k in range(21):
        t=k/20; u=62+86*t; v=(4.15-(u-64)/9) if u<=100 else (0.15-(u-100)*9/56)
        w=1.8 if k%2==0 else 0.82
        for h0,h1 in ((0.9,3.9),(4.7,7.7),(8.35,9.70)):
            s.win(((u+w/2,v),(u-w/2,v)),0.5,w,h0,h1,"rect")
    s.B.c=(10,0)
    # North/rear sash, kitchen openings, tall brick lobby chimney.
    for u in range(-44,44,4):
        v=7 if u<7 else 6
        s.win(((u+0.58,v),(u-0.58,v)),0.5,1.12,5.15,7.95,"rect")
        s.win(((u+0.58,v),(u-0.58,v)),0.5,1.12,8.55,10.65,"rect")
        s.win(((u+0.7,v),(u-0.7,v)),0.5,1.35,0.85,4.15,"rect")
    for u in range(-54,-36,4):
        s.win(((u+0.65,34),(u-0.65,34)),0.5,1.25,1.2,3.8,"rect")
        s.win(((u+0.65,34),(u-0.65,34)),0.5,1.25,4.6,6.8,"rect")
    s.chimney(-8,14,6.0,19.4,w=2.1,mat="roof")
    for dx in (-1.25,1.25):  # iron tie rods abstracted as side strips
        s.box(-8+dx-0.07,-8+dx+0.07,13.6,14.4,12.0,18.6,"accent")
    # White cornice/skirt bands and cornice lintels on the gabled ranges.
    for (u0,u1,v0,v1,h) in ((-47,7,-7,7,11.0),(7,46,-9,6,10.5)):
        s.band(u0,u1,v0,v1,h-0.80,h-0.12,mat="trim",off=0.22)
        s.band(u0,u1,v0,v1,0,0.70,mat="trim",off=0.12)
        s.brackets(((u1,v0-0.28),(u0,v0-0.28)),h-0.80,n=max(6,int((u1-u0)/3.2)))
    for u in range(-45,44,3):
        v=-7 if u<7 else -9
        s.box(u-0.85,u+0.85,v-0.26,v+0.02,8.02,8.34,"trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "3.5-storey, ~700 ft (213 m) south facade; eave 11.0 m, gable ridges 14.2-15.0 m, portico pediments 17.8 m, lobby chimney 19.4 m estimated from photos (Overture height 4.75 m is not the building height); stage-5 fix, pending re-judge.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,
        extras={"held":True,"stage":5,"status":"pending-rejudge",
                "heldReason":"pending-rejudge after stage-5 fix; footprintProblem none"}))
