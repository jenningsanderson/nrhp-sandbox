#!/usr/bin/env python3
"""Alexander and Baldwin Building (79000755). Evidence: 4-story steel/concrete,
Dickey high double-pitch tile roof wide overhangs exposed rafters, 4th-floor
projecting balcony around building, 3rd-floor deeply recessed window band,
ground+2nd two-story recessed openings with decorated spandrels, main entry
2-story portico six square decorated columns + entablature, travertine/
terra-cotta walls, bronze doors/windows. Photos viewed: corner Queen/Bishop,
main entrance, detailing, 4th-floor lanai railing, entry interior.
Frame u at -61 deg (along Bishop St facade, NW->SE), v NE into block.
Sculpt origin = footprint ring vertex-mean. No args; writes candidate.gltf.
No generator, no photo textures."""
import math, sys
from pathlib import Path
REF="79000755"; NAME="Alexander and Baldwin Building"
GERS="b35197ca-e94a-498a-a5f0-15e9d3120cc0"
FOOTPRINTS=[
 {'gersId': 'b35197ca-e94a-498a-a5f0-15e9d3120cc0', 'version': 1, 'outline': [[-157.8620125, 21.3101953], [-157.8620248, 21.3102012], [-157.8620709, 21.3101547], [-157.8621083, 21.3101351], [-157.8621706, 21.3101025], [-157.8624439, 21.3099574], [-157.8624294, 21.3099336], [-157.8620758, 21.3093214], [-157.8618724, 21.3094499], [-157.861707, 21.3095664], [-157.8616408, 21.3096122], [-157.8618183, 21.309843], [-157.8617802, 21.3098674], [-157.8617776, 21.3098802], [-157.8617725, 21.3099054], [-157.8617056, 21.3099698], [-157.8618136, 21.310102], [-157.8618771, 21.3101097], [-157.8619231, 21.3100732], [-157.8619582, 21.3101171], [-157.8620125, 21.3101953]]},
]
ANG=-61; EAVE=14.5; TOTAL=19.0
WALL=[0.82,0.76,0.66,1]; ROOF=[0.55,0.32,0.22,1]; ACCENT=[0.25,0.20,0.14,1]; TEXTURE="ashlar"
ANCHOR=(-157.86194913,21.309924875)
WKB="01030000000100000015000000c8073d9b95bb63c077df8cf5684f3540e98a08b595bb63c0122e8958694f3540aa4ab61596bb63c06033654c664f35408643256496bb63c079d78f03654f35405452cce696bb63c068e89fe0624f35404f24f32399bb63c03727405e594f35407c838a0599bb63c07aeef3ce574f35408af5fc1f96bb63c0f4f3f0af2f4f3540676a6d7594bb63c01f40d01b384f35407ff78e1a93bb63c0c2f05bbe3f4f3540c71cba8f92bb63c04f71c1be424f354005b3f80394bb63c000e5efde514f3540e4ea11b493bb63c0b8184d78534f35409d0d9eae93bb63c08dad0c4f544f3540f302eca393bb63c093dad5f5554f3540f6589f1793bb63c067bf492e5a4f3540f0671dfa93bb63c0986c3cd8624f35407bb5487f94bb63c021ac6b59634f354058c5c0df94bb63c0b75d0df5604f35409cf05c2995bb63c02c6e92d5634f3540c8073d9b95bb63c077df8cf5684f3540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor,footprint_from_wkb,uv_transform,ModelSpec,write_model,Builder,install_panelization
install_panelization(Builder,[True,3.0])
PTS=footprint_from_wkb(WKB,*ANCHOR); T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing: main block inset from footprint (u -28..52, v -43.8..~11
    # main rectangle; NE notch/protrusion in outline not modelled as historic mass)
    s.walls(-24,48,-40,6,0,EAVE)
    # Dickey double-pitch truncated hip: shallow lower pitch to inset
    # rectangle, steeper upper pitch to ridge (custom quads, no gap)
    def hip_tier(u0,u1,v0,v1,h0,iu,iv,h1):
        a,b,c,d=(u0,v0),(u1,v0),(u1,v1),(u0,v1)
        a2,b2,c2,d2=(u0+iu,v0+iv),(u1-iu,v0+iv),(u1-iu,v1-iv),(u0+iu,v1-iv)
        for p,q,r,ss in ((a,b,b2,a2),(b,c,c2,b2),(c,d,d2,c2),(d,a,a2,d2)):
            n=10
            for i in range(n):
                def L(x,y,f): return (x[0]+(y[0]-x[0])*f,x[1]+(y[1]-x[1])*f)
                s.B.roof_quad("roof",(s.T(*L(p,q,i/n)),h0),(s.T(*L(p,q,(i+1)/n)),h0),
                              (s.T(*L(ss,r,(i+1)/n)),h1),(s.T(*L(ss,r,i/n)),h1))
        return a2,b2,c2,d2
    hip_tier(-25.4,49.4,-41.4,7.4,EAVE,7,7,15.7)
    # upper tier: hip to ridge line v=-17, u -8..32
    for p,q,r,ss in (((-18.4,-34.4),(42.4,-34.4),(32,-17),(-8,-17)),
                     ((42.4,0.4),(-18.4,0.4),(-8,-17),(32,-17))):
        n=12
        for i in range(n):
            def L(x,y,f): return (x[0]+(y[0]-x[0])*f,x[1]+(y[1]-x[1])*f)
            s.B.roof_quad("roof",(s.T(*L(p,q,i/n)),15.7),(s.T(*L(p,q,(i+1)/n)),15.7),
                          (s.T(*L(ss,r,(i+1)/n)),TOTAL),(s.T(*L(ss,r,i/n)),TOTAL))
    for p,q,r in (((42.4,-34.4),(42.4,0.4),(32,-17)),((-18.4,0.4),(-18.4,-34.4),(-8,-17))):
        from sculpt_lib import P
        s.B.g.triangle("roof",P(s.T(*p),15.7),P(s.T(*q),15.7),P(s.T(*r),TOTAL))
    s.band(-24,48,-40,6,11.25,11.6,mat="trim",off=0.65)  # 4th-floor balcony edge around
    s.box(2,22,-43.2,-40,7.4,8.0,"trim")                   # entry portico entablature
    # Stage 2 openings/features: Bishop facade (v=-40) 13 bays
    bishop=((-24,-40),(48,-40)); rear=((48,6),(-24,6))
    endNW=((-24,6),(-24,-40)); endSE=((48,-40),(48,6))
    for i in range(13):
        t=(i+0.5)/13
        s.win(bishop,t,2.7,0.8,7.2)       # two-story recessed ground+2nd opening
        s.win(bishop,t,2.3,8.3,11.0)      # 3rd-floor recessed band
        s.win(bishop,t,1.9,12.0,14.1)     # 4th floor behind balcony
    for seg,n in ((rear,13),(endNW,7),(endSE,7)):
        for i in range(n):
            t=(i+0.5)/n
            s.win(seg,t,2.4,0.8,7.2); s.win(seg,t,2.0,8.3,11.0); s.win(seg,t,1.7,12.0,14.1)
    for i in range(6):  # six square portico columns
        u=4.5+i*3.0; s.box(u-0.45,u+0.45,-43.0,-42.1,0,7.4,"trim")
    s.win(bishop,0.5,4.2,0,5.2,"door")
    # Stage 3 materials/refinement
    s.band(-24,48,-40,6,3.75,4.15,mat="trim",off=0.09)   # decorated spandrel line 2nd floor
    s.band(-24,48,-40,6,7.35,7.85,mat="trim",off=0.11)   # cornice above two-story openings
    s.band(-24,48,-40,6,11.6,12.0,mat="accent",off=0.08) # balcony railing shadow line
    s.band(-24,48,-40,6,14.05,14.5,mat="trim",off=0.12)  # eave cornice
    for i in range(14):  # pilasters between Bishop bays
        u=-24+i*(72/13); s.box(u-0.35,u+0.35,-40.35,-39.95,0,11.25,"trim")
    s.box(2,22,-43.35,-42.85,8.0,8.45,"accent")          # incised entablature band
    s.steps(((2,-43.2),(22,-43.2)),0.5,w=7,top=0.5,n=3)
    # Stage 5 fix: articulate the four floors the judge found collapsed --
    # projecting 4th-floor balcony with railing all round, dark recessed
    # 3rd-floor band, spandrel panels in the two-story bays, deeper portico,
    # pitch-break + rafter tails on the Dickey roof.
    s.box(-25.2,49.2,-41.2,7.2,11.15,11.55,"trim")          # balcony slab, projecting
    for seg in (((-25.2,-41.2),(49.2,-41.2)),((49.2,7.2),(-25.2,7.2)),
                ((-25.2,7.2),(-25.2,-41.2)),((49.2,-41.2),(49.2,7.2))):
        s.rail(seg,11.55,12.55,36)                          # balcony railing
    s.band(-24,48,-40,6,8.05,11.1,mat="accent",off=0.04)    # recessed dark 3rd band (behind pilasters)
    for i in range(13):                                     # spandrel panels, Bishop bays
        u=-24+(i+0.5)*(72/13)
        s.box(u-1.15,u+1.15,-40.32,-39.98,3.7,4.3,"accent")
        s.win(bishop,(i+0.5)/13,2.0,8.45,10.85)             # re-cut 3rd windows over band
    for seg,n in ((rear,13),(endNW,7),(endSE,7)):
        for i in range(n): s.win(seg,(i+0.5)/n,1.8,8.45,10.85)
    s.box(1.2,22.8,-44.0,-40,7.4,8.15,"trim")               # deeper portico entablature
    for i in range(6):
        u=4.5+i*3.0; s.box(u-0.55,u+0.55,-43.85,-42.75,0,7.4,"trim")  # six square columns, forward
    s.band(-18.4,42.4,-34.4,0.4,15.55,15.9,mat="accent",off=0.10)  # Dickey pitch-break tile row
    for u in range(-24,49,3):                               # exposed rafter tails
        s.box(u,u+0.35,-42.1,-40.6,14.05,14.45,"accent")
        s.box(u,u+0.35,6.6,8.1,14.05,14.45,"accent")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 14.5 m (4 stories) / total 19.0 m Dickey double-pitch hip; estimated from nomination/photos, candidate height 25 m/6 floors rejected as inconsistent.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",
      extras={"held":True,"heldReason":"pending independent judge; footprint named Walmart in Overture, see README"}))
