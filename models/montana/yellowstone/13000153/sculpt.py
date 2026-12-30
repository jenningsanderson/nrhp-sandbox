#!/usr/bin/env python3
"""MANUAL bespoke: Babcock Theatre Building (13000153), Billings, 1907.
Read S7 narrative in full. Photos PDF is the NPS not-digitized placeholder
(1 page, verified by rendering) - sculpted from text only, labelled.
Evidence: massive 2-story commercial brick, Two-Block Commercial base only
(7-story design unbuilt), rectangular 140x150 ft (42.7x45.7m), quarter block at
SW corner of Broadway/2nd Ave N; north (2nd Ave) + east (Broadway) main facades,
each 9 bays: narrow arched centre bay ('19 Babcock 07' terra cotta) flanked by
3 wider bays + narrow end bays, NE corner bay cut away w/ recessed door; cast
stone columns between glass storefronts, transom band at 10 ft, buff face brick
street facades, horizontal brick banding + textured band at 2nd floor, large
1/1 windows grouped 3 over wider bays / single at narrow, cast stone cornice,
stepped-back parapet, flat tan TPO roof; theatre along west side rising 55 ft
(16.8m) auditorium w/ bowed roof + concrete parapet, 70 ft (21.3m) fly loft
flat roof sloping sides, projection booth shed roof, dark red TPO theatre roofs;
1-story central light court w/ 4 skylights; angled illuminated marquee + script
'Babcock' over north theatre entrance in next two bays east of western narrow
bay, ticket booth, poster frames; west alley wall painted parged concrete,
bricked segmental arches, service doors, balcony fire escape, chimney at NW
corner; south fly-loft wall painted concrete + fire escape.
FOOTPRINT: Overture hexagon ~42.7x45.7m rotated w/ NE chamfer = the cut-away
NE corner bay - fits text dimensions.
Heights: 2-story parapet 9.6m estimated from storefront transom 10ft + 2nd
floor + cornice/parapet (no text height for base; flagged); auditorium 16.8m
and fly loft 21.3m from text feet.
Local: u west->east along north facade (0..42.7), v north->south inward
(0..45.7). Theatre u0..21, light court centre, 2-story L north+east.
Materials: wall=buff brick, roof=dark red (theatre TPO/marquee), trim=cast
stone/parged concrete, accent=glass/metal."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'2549b0e7-d913-45a6-b587-65d354c02125','version':1,
  'outline':[[-108.5067255,45.7827842],[-108.507116,45.7825948],[-108.5067711,45.782259],[-108.5063142,45.7824813],[-108.5066035,45.7827712],[-108.5066524,45.7828198],[-108.5067255,45.7827842]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "13000153", "2549b0e7-d913-45a6-b587-65d354c02125"
ORIGIN=(-31.2,6.2); EU=(0.829,0.559); EV=(0.559,-0.829)
def T(u,v): return [ORIGIN[0]+u*EU[0]+v*EV[0], ORIGIN[1]+u*EU[1]+v*EV[1]]
def S(u0,v0,u1,v1): return T(u0,v0),T(u1,v1)
PARAPET, AUD, FLY = 9.6, 16.8, 21.3
def build():
    corners=[T(0,0),T(42.7,0),T(42.7,45.7),T(0,45.7)]
    B=Builder(corners); g=B.g
    def box_uv(u,v,w,d,h0,h1,mat="wall"):
        c=T(u,v); yaw=math.atan2(-EU[1],EU[0])
        g.box(mat,[c[0],(h0+h1)/2,-c[1]],[w,h1-h0,d],yaw=yaw)
    def block(u0,v0,u1,v1,h,mat="wall",roofmat=None):
        # four walls + flat roof slab
        for seg in [S(u0,v0,u1,v0),S(u1,v0,u1,v1),S(u1,v1,u0,v1),S(u0,v1,u0,v0)]:
            B.wall(seg[0],seg[1],h,mat,0,0)
        if roofmat:
            a,b,c,d=T(u0,v0),T(u1,v0),T(u1,v1),T(u0,v1)
            g.quad(roofmat,P(a,h),P(b,h),P(c,h),P(d,h),u=6,v=4,normal=[0,1,0])
    # ---- 2-story L: north strip + east strip (+ SE interior fill)
    block(0,0,42.7,14,PARAPET,"wall","trim")          # north strip, tan roof
    block(28.7,14,42.7,45.7,PARAPET,"wall","trim")    # east strip
    block(21,38,28.7,45.7,PARAPET,"wall","trim")      # south-centre fill
    # ---- theatre: auditorium u0..21 v14..34, fly loft v34..45.7
    block(0,14,21,34,AUD-1.2,"trim")                  # parged concrete walls
    # bowed auditorium roof: arc segments across u
    for i in range(7):
        u0,u1=i*3.0,(i+1)*3.0
        def arc(u): return (AUD-1.2)+1.2*math.sin(math.pi*u/21)
        B.roof_quad("roof",(T(u0,13.8),arc(u0)),(T(u1,13.8),arc(u1)),
                    (T(u1,34.2),arc(u1)),(T(u0,34.2),arc(u0)))
    block(0,34,21,45.7,FLY,"trim","roof")             # fly loft
    # sloping fly-loft roof sides (skirt strips)
    B.roof_quad("roof",(T(-0.2,34),FLY-1.4),(T(-0.2,45.9),FLY-1.4),(T(2.2,45.9),FLY),(T(2.2,34),FLY))
    B.roof_quad("roof",(T(21.2,45.9),FLY-1.4),(T(21.2,34),FLY-1.4),(T(18.8,34),FLY),(T(18.8,45.9),FLY))
    # projection booth shed on auditorium roof north end
    box_uv(10.5,17.5,6.0,4.5,AUD-0.4,AUD+1.1,"trim")
    B.roof_quad("roof",(T(7.3,15.1),AUD+1.35),(T(13.7,15.1),AUD+1.35),
                (T(13.7,19.9),AUD+0.95),(T(7.3,19.9),AUD+0.95))
    # ---- light court 1-story centre w/ 4 skylights
    block(21,14,28.7,38,4.4,"trim","trim")
    for v in (18,23.5,29,34.5):
        box_uv(24.85,v,3.4,3.4,4.4,5.15,"accent")
    # ---- street facades: north (u0..36.8 then chamfer) and east (v6.5..45.7)
    # bay layout fractions: narrow,wide,wide,wide,arched,wide,wide,wide,narrow
    bay_w=[0.07,0.13,0.13,0.13,0.08,0.13,0.13,0.13,0.07]
    centres=[]; x=0
    for w in bay_w: centres.append(x+w/2); x+=w
    def facade(seg,length,skip_first=False):
        # banding: smooth band over columns, textured band, cornice, parapet step
        B.strip(seg[0],seg[1],4.55,4.95,"wall",0.16)
        B.strip(seg[0],seg[1],4.95,5.2,"trim",0.24)          # cast stone band
        B.strip(seg[0],seg[1],5.2,8.35,"wall",0.08)          # textured brick band field
        B.strip(seg[0],seg[1],8.35,8.75,"wall",0.14)
        B.strip(seg[0],seg[1],8.75,9.15,"trim",0.30)         # cast stone cornice
        B.strip(seg[0],seg[1],9.15,PARAPET,"wall",0.02)      # stepped-back parapet
        # cast stone columns between bays
        x=0
        for w in bay_w[:-1]:
            x+=w; B.rect(seg[0],seg[1],x,0.65,0,4.55,mat="trim",trim=False,mullions=0)
            B.rect(seg[0],seg[1],x,0.95,4.05,4.55,mat="trim",trim=False,mullions=0)  # capital
        for i,(t,w) in enumerate(zip(centres,bay_w)):
            bw=w*length
            if i==4:  # narrow arched centre bay, recessed entry, terra cotta sign
                B.arch(seg[0],seg[1],t,min(bw*0.72,2.6),0.1,4.5,mat="accent",keystone=True)
                B.rect(seg[0],seg[1],t,bw*0.8,4.62,5.15,mat="roof",trim=False,mullions=0)
                B.rect(seg[0],seg[1],t,1.15,5.7,8.1,mullions=0)
            else:
                # storefront: glass thirds/halves + transom over 10ft band
                B.rect(seg[0],seg[1],t,bw*0.86,0.45,3.05,mullions=2 if bw>4 else 1)
                B.rect(seg[0],seg[1],t,bw*0.86,3.05,3.25,mat="trim",trim=False,mullions=0)
                B.rect(seg[0],seg[1],t,bw*0.86,3.25,4.45,mat="trim",trim=False,mullions=2 if bw>4 else 1)
                B.rect(seg[0],seg[1],t,bw*0.86,0,0.45,mat="accent",trim=False,mullions=0)
                # second floor: 3 windows over wide, 1 over narrow
                if bw>4:
                    for dt in (-bw*0.27/length,0,bw*0.27/length):
                        B.rect(seg[0],seg[1],t+dt,1.05,5.7,8.1,mullions=0)
                else:
                    B.rect(seg[0],seg[1],t,1.25,5.7,8.1,mullions=0)
    north=S(0,0,36.8,0); facade(north,36.8)
    east=S(42.7,6.5,42.7,45.7); facade(east,39.2)
    # NE chamfer cut-away bay w/ recessed door + window above
    cham=S(36.8,0,42.7,6.5)
    B.wall(cham[0],cham[1],PARAPET,"wall",0,0.02)
    B.door(cham[0],cham[1],0.5,w=1.3,h0=0.1,h1=3.4,double=True)
    B.rect(cham[0],cham[1],0.5,1.4,5.7,8.1,mullions=0)
    B.strip(cham[0],cham[1],8.75,9.15,"trim",0.28)
    B.rect(cham[0],cham[1],0.22,1.5,0.5,3.6,mullions=1)
    B.strip(cham[0],cham[1],4.55,5.2,"trim",0.18)
    # ---- marquee on north over theatre entrance (bays east of western narrow)
    # projecting angled slab u4.5..16, out 3.2m, sign panel above
    B.roof_quad("roof",(T(4.2,-3.8),5.35),(T(16.4,-3.8),5.35),(T(16.4,0),6.05),(T(4.2,0),6.05))
    B.roof_quad("trim",(T(4.5,-3.3),5.0),(T(16,-3.3),5.0),(T(16,-3.3),5.55),(T(4.5,-3.3),5.55))
    for u in (4.5,16.0):  # marquee end panels
        seg=S(u,-3.3,u,0); B.wall(seg[0],seg[1],6.15,"roof",5.0,0)
    seg=S(4.5,-3.35,16,-3.35); B.strip(seg[0],seg[1],5.05,5.5,"trim",0.03)  # changeable-letter panel
    # script sign blade above centre
    box_uv(10.25,-2.6,5.5,0.35,6.15,8.3,"roof")
    box_uv(10.25,-2.6,4.2,0.42,6.7,7.75,"trim")
    # theatre entry doors + poster frames + ticket booth
    nseg=S(0,0,36.8,0)
    for u in (7.5,10.25,13.0):
        B.door(nseg[0],nseg[1],u/36.8,w=1.7,h0=0.1,h1=3.6,double=True,transom=False)
    for u in (5.6,14.9):
        B.rect(nseg[0],nseg[1],u/36.8,1.25,0.9,3.3,mat="trim",trim=False,mullions=0)
    box_uv(10.25,-1.7,1.5,1.1,0,2.55,"trim")
    box_uv(10.25,-1.7,1.9,1.5,2.55,2.85,"roof")
    # apartments entrance western narrow bay
    B.door(nseg[0],nseg[1],1.6/36.8,w=1.4,h0=0.1,h1=3.8,double=False,transom=True)
    # ---- west alley elevation: concrete, bricked arches, doors, fire escape
    west=S(0,45.7,0,0)
    def wtv(v): return 1-v/45.7
    for v in (8,16,24,32,40):
        B.arch(west[0],west[1],wtv(v),1.5,5.6,8.2,mat="wall")   # bricked segmental arches
    for v in (12,22,30,42):
        B.door(west[0],west[1],wtv(v),w=1.3,h0=0.1,h1=3.0,transom=False)
    B.rect(west[0],west[1],wtv(4),1.1,5.7,8.1,mullions=0)
    B.rect(west[0],west[1],wtv(19),1.1,5.7,8.1,mat="trim",trim=False,mullions=1)  # glass block
    for h in (6.2,10.5,14.0):  # balcony fire escape platforms midway
        box_uv(-0.65,24,1.15,4.2,h,h+0.14,"accent")
    box_uv(-1.15,24,0.1,4.2,6.2,15.2,"accent")
    # concrete piers at auditorium west wall
    for v in (18,24,30):
        box_uv(-0.35,v,0.7,1.1,0,AUD-1.2,"trim")
    # ---- south elevation: fly loft over neighbour, fire escape, plain walls
    south=S(42.7,45.7,0,45.7)
    for t in (0.15,0.3,0.45):
        B.rect(south[0],south[1],t,1.2,5.7,8.1,mullions=0)
        B.rect(south[0],south[1],t,1.6,0.5,3.4,mullions=1)
    for h in (12.0,16.0,19.5):
        box_uv(10.5,46.35,12.0,1.1,h,h+0.14,"accent")
    # chimney NW corner of theatre
    box_uv(1.2,2.0,1.1,1.1,PARAPET,13.2,"wall")
    box_uv(1.2,2.0,1.3,1.3,13.05,13.25,"trim")
    return B
if __name__=="__main__":
    B=build()
    write_model(REF,"Babcock Theatre Building",GERS,B,
      [0.76,0.64,0.44,1],[0.48,0.20,0.16,1],[0.16,0.20,0.24,1],PARAPET,FLY,
      "Manual bespoke from S7 text only (Photos PDF is NPS not-digitized placeholder, labelled). 2-story buff-brick Two-Block base 140x150ft, 9-bay north/east facades w/ arched centre bays + NE cut-away, storefronts/cast-stone columns, cornice/parapet 9.6m est., theatre west: bowed auditorium roof 55ft/16.8m, fly loft 70ft/21.3m, marquee+ticket booth, light court skylights. Footprint hexagon w/ NE chamfer fits. No generator, no photo textures.",
      texture="brick")
