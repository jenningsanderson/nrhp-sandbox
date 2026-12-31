#!/usr/bin/env python3
"""Brooks Lake Lodge, Lower Brooks Lake, Dubois vicinity (82004333) -- stage-5.
Evidence read/seen: NPS nomination Section 7 + Photos (1981, Clayton Fraser:
complex NW, east facade, north facade/porch, Cabin 11, interiors), fetched to
shared Wyoming NPS cache 2026-12-30, contact sheets viewed. 1922 Western
Craftsman log complex, 11 contributing buildings: main lodge massed as Roman
cross (main section 97x34 ft, transverse end wings 23'8"x53'0" both sides near
front, rear wing 20x34 ft), dressed-log walls saddle-notched, moderate gables
on log Howe trusses bearing on exterior log columns, shuttered 6/6 windows
singly in wings / paired in main, vertical-log doors, immense open log porch
centred on north facade, stone fireplaces; guest cabins/bunkhouse/barns log,
one story, gabled, sparse ornament (full inventory in README).
Match: Overture 2026-12-16.0 named main-lodge footprint (1279 m2, cross in
local frame u-40.8..30.0 v-25.4..16.1: transverse bar + shaft) is oversize vs
documented cross, evidently merged with later additions/decks; lodge modelled
at documented proportions rooted on the footprint shaft/bar, plus the three
defensible ancillary footprints SE of lodge (identities provisional: long
7.5x15.9 m, 11.8x8.7 m and irregular ~10x10 m log buildings). Remaining
contributing buildings have no defensible footprint in the match set: partial
complex, footprint_problem one-of-several. Far SE small footprint excluded.
Local u ESE along transverse bar (-22.2 deg), v NNE to north porch; origin =
main footprint ring vertex-mean. No arguments; writes candidate.gltf beside
itself. No generic generator, no photo textures, no Mapillary.
Stage-3 judge HELD 2.5. Stage 5: cross corrected to documented
proportions -- main 29.6 m (97 ft) x 10.4 m, end wings 7.2 m (23'8") deep
x 16.2 m (53 ft) each side at the front, rear wing 6.1 m (20 ft) deep;
north porch rebuilt immense/open (18 m wide, 7.5 m deep, eave 6.2/ridge
10.2 m, massive r=0.34 log columns, legible Howe truss: tie, top chords,
king post, verticals, diagonals; no enclosing gable wall); stone texture
replaced by horizontal log coursing (clapboard line texture); ancillary C
pyramid replaced by an evidenced gable (all contributing ancillary are
gabled); ancillary A/B/C labelled UNIDENTIFIED, complex kept explicitly
4-of-11 partial, footprintProblem one-of-several, merged main ends
unfilled, anchor unverified; invented ancillary chimney removed; doors
plain vertical-log leaves (no invented transoms). Status HELD,
stage-5 PENDING-REJUDGE, publishable false."""
FOOTPRINTS=[{'gersId': '229f01e4-ba9f-4700-89c5-cabf1ebe2af4', 'version': 2, 'outline': [[-110.0079614, 43.7477253], [-110.0080644, 43.7475528], [-110.0079254, 43.7475093], [-110.0078774, 43.7475897], [-110.0076694, 43.7475248], [-110.0077884, 43.7473242], [-110.0076504, 43.747281], [-110.0075404, 43.7474651], [-110.0073814, 43.7474155], [-110.0074154, 43.747358], [-110.0073164, 43.7473271], [-110.0072794, 43.7473895], [-110.0072174, 43.7473702], [-110.0071814, 43.7474305], [-110.0072164, 43.7474411], [-110.0071914, 43.7474826], [-110.0073204, 43.7475227], [-110.0073364, 43.7474965], [-110.0074824, 43.7475419], [-110.007442, 43.747625], [-110.0075849, 43.7476641], [-110.0076374, 43.7475942], [-110.0078304, 43.7476516], [-110.0078044, 43.7476762], [-110.0079614, 43.7477253]]}, {'gersId': 'c2fd9737-c36c-4342-9cb6-6a1e204fac13', 'version': 1, 'outline': [[-110.0075001, 43.7471608], [-110.0075787, 43.7471864], [-110.0076592, 43.7470575], [-110.0075806, 43.7470319], [-110.0075001, 43.7471608]]}, {'gersId': '361da839-f341-4cbd-af61-e8e28337882b', 'version': 1, 'outline': [[-110.0072475, 43.7471428], [-110.0073937, 43.7471302], [-110.0073808, 43.7470523], [-110.0072346, 43.7470649], [-110.0072475, 43.7471428]]}, {'gersId': 'a5521f9c-4f21-4ecf-8b04-2a35439ccbeb', 'version': 1, 'outline': [[-110.0078207, 43.7468416], [-110.0079035, 43.746805], [-110.0078352, 43.7467246], [-110.0077568, 43.7467594], [-110.007774, 43.7467795], [-110.0077476, 43.7467912], [-110.0077796, 43.7468289], [-110.0078016, 43.7468191], [-110.0078207, 43.7468416]]}]
import math, sys
from pathlib import Path
REF="82004333"; NAME="Brooks Lake Lodge"
GERS="229f01e4-ba9f-4700-89c5-cabf1ebe2af4"
ANG=-22.2; EAVE=5.2; TOTAL=10.2
WALL=[0.34,0.26,0.19,1]; ROOF=[0.32,0.30,0.28,1]; ACCENT=[0.18,0.22,0.26,1]; TEXTURE="clapboard"  # horizontal log coursing, NOT stone
ANCHOR=(-110.0075464, 43.7474983)
WKB='010300000001000000190000005828887082805bc026f26e76b5df4540c2908b2084805bc0410466cfafdf4540b27389d981805bc0597a7e62aedf454029d8351081805bc0c929f004b1df4540848bcba77d805bc0777984e4aedf454071d2ea9a7f805bc03341c351a8df454049731a587d805bc00af65fe7a6df454085d9ba8a7b805bc060b3b7efacdf454051e6d5ef78805bc00283a44fabdf4540271f717e79805bc0b5334c6da9df45405dae34df77805bc00ff5166aa8df4540cf3b044477805bc0d8ef8975aadf4540943df83f76805bc0a380a3d3a9df4540ed88f9a875805bc037c478cdabdf4540ac7fc63b76805bc0d8176426acdf4540fff3ead275805bc01eaa8482addf4540fea5fbef77805bc041c2e6d2aedf45408184173378805bc0eeaf1ef7addf4540ebd275977a805bc0e271f673afdf45407aa702ee79805bc004560e2db2df4540615c60457c805bc057f20c75b3df45407ece93217d805bc0f3d6af2ab1df454089fa134b80805bc0aa66310cb3df4540f4b006de7f805bc0b07f8ddab3df45405828887082805bc026f26e76b5df4540'
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)
# Main shaft u-9..2 (documented 34 ft), v-16..9 main + rear wing to v-24,
# porch v9..15.5; transverse wings v-9..6 to u-27 / u20 (53 ft wings).

def beam(s,a,b,w=0.30,mat="wall"):
    """Square log beam between (u,v,h) points (bespoke truss member)."""
    import math as _m
    d=[b[i]-a[i] for i in range(3)]; L=_m.sqrt(sum(x*x for x in d)) or 1
    d=[x/L for x in d]
    ref=[0,1,0] if abs(d[1])<0.9 else [1,0,0]
    e1=[d[1]*ref[2]-d[2]*ref[1],d[2]*ref[0]-d[0]*ref[2],d[0]*ref[1]-d[1]*ref[0]]
    n=_m.sqrt(sum(x*x for x in e1)) or 1; e1=[x/n*w/2 for x in e1]
    e2=[d[1]*e1[2]-d[2]*e1[1],d[2]*e1[0]-d[0]*e1[2],d[0]*e1[1]-d[1]*e1[0]]
    def pt(p,s1,s2): return P(s.T(p[0]+s1*e1[0]+s2*e2[0],p[1]+s1*e1[1]+s2*e2[1]),p[2]+s1*e1[2]+s2*e2[2])
    ca=[pt(a,s1,s2) for s1,s2 in ((-1,-1),(1,-1),(1,1),(-1,1))]
    cb=[pt(b,s1,s2) for s1,s2 in ((-1,-1),(1,-1),(1,1),(-1,1))]
    for i in range(4):
        s.B.g.quad(mat,ca[i],ca[(i+1)%4],cb[(i+1)%4],cb[i])

def door_leaf(s,seg,t,w=1.15,h1=2.95):
    """Plain vertical-log door leaf + pale frame; no transom invented."""
    a,b=s.T(*seg[0]),s.T(*seg[1])
    s.B.poly(a,b,t,w+0.22,[(-.5,0.08),(.5,0.08),(.5,h1+0.08),(-.5,h1+0.08)],"trim",0.055)
    s.B.poly(a,b,t,w,[(-.5,0.12),(.5,0.12),(.5,h1),(-.5,h1)],"wall",0.08)
    for f in (-0.28,0.0,0.28):  # vertical log seams
        s.B.poly(a,b,t+f*w/max(1.0,abs(seg[1][0]-seg[0][0])+abs(seg[1][1]-seg[0][1])),0.05,
                 [(-.5,0.15),(.5,0.15),(.5,h1-0.05),(-.5,h1-0.05)],"roof",0.095)


def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4)
    s.B.c=s.T(-3.5,0)
    # Documented Roman cross: main 97x34 ft = 29.6x10.4 m (u -8.7..1.7,
    # v -20.6..9.0), end wings 23'8" deep (v 1.8..9.0) x 53 ft each side
    # near the front, rear wing 20x34 ft = 6.1x10.4 m (v -26.7..-20.6).
    s.walls(-8.7,1.7,-20.6,9.0,0,EAVE)
    s.roof_gable(-8.7,1.7,-20.6,9.0,EAVE,8.6,axis="v",over=0.7)
    s.walls(-8.7,1.7,-26.7,-20.6,0,3.6,sides="ESW")
    s.roof_gable(-8.7,1.7,-26.7,-20.6,3.6,5.8,axis="v",over=0.55)
    s.walls(-24.9,-8.7,1.8,9.0,0,3.3)                    # west end wing
    s.walls(1.7,17.9,1.8,9.0,0,3.3)                      # east end wing
    s.roof_gable(-24.9,-8.7,1.8,9.0,3.3,5.4,axis="u",over=0.6)
    s.roof_gable(1.7,17.9,1.8,9.0,3.3,5.4,axis="u",over=0.6)
    # Immense OPEN north porch (Photo 6): 18 m wide x 7.5 m deep, roof
    # planes only (no enclosing gable wall), massive columns, Howe truss.
    s.box(-12.5,5.5,9.0,16.5,0,0.45,"trim")              # porch deck
    for i in range(3):                                   # centre steps
        s.box(-5.3,-1.7,16.5+i*0.42,16.92+i*0.42,0,0.36-i*0.12,"trim")
    s.B.roof_quad("roof",(s.T(-13.1,8.7),6.2),(s.T(-13.1,17.0),6.2),
                  (s.T(-3.5,17.0),TOTAL),(s.T(-3.5,8.7),TOTAL))
    s.B.roof_quad("roof",(s.T(6.1,17.0),6.2),(s.T(6.1,8.7),6.2),
                  (s.T(-3.5,8.7),TOTAL),(s.T(-3.5,17.0),TOTAL))
    for (u,v) in [(-12.2,16.2),(-7.8,16.2),(-3.5,16.2),(0.8,16.2),(5.2,16.2),
                  (-12.2,12.4),(5.2,12.4),(-12.2,9.4),(5.2,9.4)]:
        s.column(u,v,0.45,6.2,r=0.34,mat="wall")         # massive log columns
    # Howe truss at porch front v=16.2: tie, chords, king post, verticals,
    # diagonals -- legible at map scale.
    beam(s,(-12.5,16.2,6.25),(5.5,16.2,6.25),0.42)
    beam(s,(-12.5,16.2,6.25),(-3.5,16.2,9.95),0.40)
    beam(s,(5.5,16.2,6.25),(-3.5,16.2,9.95),0.40)
    beam(s,(-3.5,16.2,6.25),(-3.5,16.2,9.95),0.36)      # king post
    for u in (-8.0,1.0):
        htop=9.95-abs(u+3.5)/9.0*3.7
        beam(s,(u,16.2,6.25),(u,16.2,htop),0.28)        # verticals
        beam(s,(u,16.2,6.4),(-3.5,16.2,9.6),0.26)       # diagonals
    for u in (-12.2,5.2):                                # side braces
        beam(s,(u,16.2,4.6),(u,13.8,6.1),0.26)
    # Ancillary A/B/C: UNIDENTIFIED log buildings on their own footprints
    # (4-of-11 partial; identities not assigned to inventory names).
    s.walls(10.2,17.3,-48.6,-33.1,0,3.0)                 # A (oversize vs inventory)
    s.roof_gable(10.2,17.3,-48.6,-33.1,3.0,5.0,axis="v",over=0.5)
    b=[(37.1,-27.3),(26.7,-33.0),(31.0,-40.6),(41.3,-34.9)]   # B
    s.prism(b,0,3.0,mat="wall",cap="wall")
    r1=((b[0][0]+b[1][0])/2,(b[0][1]+b[1][1])/2); r2=((b[2][0]+b[3][0])/2,(b[2][1]+b[3][1])/2)
    s.B.roof_quad("roof",(s.T(*b[1]),3.0),(s.T(*b[2]),3.0),(s.T(*r2),5.1),(s.T(*r1),5.1))
    s.B.roof_quad("roof",(s.T(*b[3]),3.0),(s.T(*b[0]),3.0),(s.T(*r1),5.1),(s.T(*r2),5.1))
    c=[(7.0,-75.5),(2.4,-81.8),(10.8,-88.0),(15.2,-82.0),(13.1,-80.5),(14.6,-78.5),(10.6,-75.6),(9.4,-77.3)]
    s.prism(c,0,2.9,mat="wall",cap="wall")               # C: gable, not pyramid
    s.B.roof_quad("roof",(s.T(1.9,-88.4),2.9),(s.T(15.7,-88.4),2.9),
                  (s.T(12.5,-81.8),5.0),(s.T(5.0,-81.8),5.0))
    s.B.roof_quad("roof",(s.T(15.7,-75.1),2.9),(s.T(1.9,-75.1),2.9),
                  (s.T(5.0,-81.8),5.0),(s.T(12.5,-81.8),5.0))
    beam(s,(5.0,-81.8,5.0),(12.5,-81.8,5.0),0.24,mat="roof")  # C ridge
    # Openings: paired shuttered main windows, single shuttered wing windows.
    for v in (-18.0,-13.5,-9.0,-4.5,0.0):
        for seg in (((1.7,v-1.6),(1.7,v+1.6)),((-8.7,v+1.6),(-8.7,v-1.6))):
            s.win(seg,0.32,0.95,1.1,3.3,"rect"); s.win(seg,0.68,0.95,1.1,3.3,"rect")
    for u in (-22.0,-18.0,-14.0,-10.5,4.0,8.0,12.0,16.0):
        s.win(((u-1.6,9.0),(u+1.6,9.0)),0.5,1.0,1.0,2.7,"rect")
        s.box(u-0.98,u-0.56,9.02,9.16,1.0,2.7,"trim")    # shutters N
        s.box(u+0.56,u+0.98,9.02,9.16,1.0,2.7,"trim")
    for u in (-22.0,-18.0,-14.0,4.0,8.0,12.0,16.0):
        s.win(((u+1.6,1.8),(u-1.6,1.8)),0.5,1.0,1.0,2.7,"rect")
        s.box(u-0.98,u-0.56,1.64,1.78,1.0,2.7,"trim")    # shutters S
        s.box(u+0.56,u+0.98,1.64,1.78,1.0,2.7,"trim")
    s.win(((-24.9,7.0),(-24.9,3.8)),0.5,1.1,1.0,2.7,"rect")
    s.win(((17.9,3.8),(17.9,7.0)),0.5,1.1,1.0,2.7,"rect")
    door_leaf(s,((-8.7,9.0),(1.7,9.0)),0.5,1.5,3.3)      # porch entry
    for t in (0.15,0.85):
        s.win(((-8.7,9.0),(1.7,9.0)),t,1.1,1.1,3.3,"rect")
    door_leaf(s,((1.7,-1.5),(1.7,1.5)),0.5,1.15,3.0)     # east entry
    door_leaf(s,((-8.7,-26.7),(1.7,-26.7)),0.5,1.15,2.9) # rear door
    for v in (-16.0,-9.0,-2.0):                          # exterior truss columns
        s.column(-9.25,v,0,5.2,r=0.30,mat="wall")
        s.column(2.25,v,0,5.2,r=0.30,mat="wall")
    s.chimney(-3.5,6.0,7.4,9.8,w=1.25,mat="trim")        # granite fireplace stack
    s.chimney(-3.5,-23.5,4.8,6.8,w=0.95,mat="trim")
    for v in (-45.0,-40.5,-36.0):                        # ancillary A openings
        s.win(((17.3,v-1.5),(17.3,v+1.5)),0.5,0.95,1.0,2.5,"rect")
        s.win(((10.2,v+1.5),(10.2,v-1.5)),0.5,0.95,1.0,2.5,"rect")
    door_leaf(s,((10.2,-33.1),(17.3,-33.1)),0.5,1.1,2.7)
    door_leaf(s,(b[0],b[1]),0.5,1.1,2.7)                 # ancillary B
    s.win((b[1],b[2]),0.5,0.95,1.0,2.5,"rect")
    s.win((b[3],b[0]),0.5,0.95,1.0,2.5,"rect")
    door_leaf(s,((7.0,-75.5),(10.6,-75.6)),0.5,1.1,2.6)  # ancillary C
    s.win(((15.2,-82.0),(13.1,-80.5)),0.5,0.9,1.0,2.4,"rect")
    # Saddle-notch log-end stacks, alternating protrusion.
    for (u,v) in [(-24.9,9.0),(17.9,9.0),(-24.9,1.8),(17.9,1.8),(-8.7,9.0),(1.7,9.0)]:
        for i,h in enumerate((0.35,0.85,1.35,1.85,2.35,2.85)):
            d=0.32 if i%2==0 else 0.23
            s.box(u-d,u+d,v-d,v+d,h,h+0.32,"wall")
    s.band(-24.9,17.9,1.8,9.0,3.08,3.32,mat="trim",off=0.06)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Main eave/ridge and wing heights photo-estimated from 1981 north/east facade photos against documented plan; see README.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5,
        extras={"held":True,"heldReason":"4-of-11 partial complex, ancillary A/B/C unidentified; one-of-several, merged main outline; stage-5 pending-rejudge"}))
