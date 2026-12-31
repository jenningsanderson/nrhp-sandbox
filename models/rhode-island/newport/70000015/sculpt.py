#!/usr/bin/env python3
"""Sherman, William Watts, House (70000015), Newport, Newport County, RI.
Evidence: Nomination: 'large asymmetrically-massed L-shaped two-and-one-half story stone and frame structure with a tall main gable roof and a massive subsidiary front gable'; 'about 60 feet wide and 36 feet deep, with an ell at the southeast corner'; first story pink granite random ashlar, orange sandstone trim, casement window-walls; upper frame/shingle; 'large square fluted red-brick chimney' + very tall west chimney; half-timbered panels with red stucco; low porte-cochere on front gable. Photos confirm tall gables, banded casements, massive chimneys.
Match: score 73.9 dist 13.6 m name 'William Watts-Sherman House' polygon-overlap 1.00 but area 1070.4 m2 / 46x53 m = merged additions, far larger than documented 18.3x11 m house; documented main house inset in west portion, flag too-big/one-of-several, provisional placement
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 11 deg.
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/refinement;
stage-5 judge fix (3.00): rebuilt at documented 60x36 ft (18.3x11.0 m) +
SE ell inset in the west of the 1070 m2 merged footprint (placement
PROVISIONAL/labelled, west portion), rear/side elevations fenestrated,
pink-granite first story / orange-brown shingle+trim / red stucco panels
within the 4-material limit. Stage-7 fix (re-judge 3.20 HELD): documented
colours separated as explicit EXTRA materials (pink granite / orange-brown
shingle / orange sandstone / red stucco / warm-beige stucco / red brick /
dark timber, no pink wash), casement subdivision grids proud of the glass,
placement evidence quantified in README, documented inset kept.
Stage-9 fix (re-judge 3.40 HELD): grouped casement window-walls on the
side/rear elevations (not uniform tall windows), detailed north/south
gable triangles (grouped attic casements, half-timber diagonals/diamond,
stucco panels), geometric random-ashlar granite joints (plain texture,
no checker), shingle coursing + decorative diamond cut-shingle bands,
custom shingle-cheeked dormers (no granite tone, no roof shard),
continuous clean bargeboards, and the whole documented house shifted
6.0 m south within the merged footprint so no corner crosses the north
notch (1920 service wing was added on the north side; original house
to the south) -- placement still PROVISIONAL/labelled, too-big kept.
No GERS/footprint/anchor change.
Stage-10 FINAL fix (re-judge stage-9 3.40 HELD, too-big, provisional
placement kept honest/unchanged): valid ashlar plain_texture under larger
irregular geometric granite blocks (not pink brickwork), panelled/
ornamented very tall west chimney carried to the ground, enlarged bold
gabled porte-cochere, widened/projecting subsidiary front gable with
stronger long casement bands divided by narrower red panels, south pent
eave (photo), toned-down cut-shingle diamond band, detailed ell gable,
distinct stone foundation course with water table."""
import base64, json, struct, sys
from pathlib import Path
REF="70000015"; NAME="Sherman, William Watts, House"; GERS="4a7b89ce-716a-4f15-baea-151c12f57292"
ANG=11; EAVE=9.2; TOTAL=14.5
# wall=pink granite (stone texture), trim=orange sandstone, roof=dark
# shingle roof, accent=glass; EXTRA = documented tones that must not
# collapse into the pink/tan wash the stage-5 re-judge flagged.
WALL=[0.82, 0.60, 0.56]; ROOF=[0.30, 0.24, 0.20]; ACCENT=[0.08, 0.12, 0.17]; TRIM=[0.88, 0.53, 0.23]
TEXTURE="ashlar"  # valid plain_texture kind: large granite ashlar blocks under geometric joints
EXTRA={"shingle":[0.56,0.34,0.18],      # warm orange-brown upper shingles
       "redstucco":[0.56,0.15,0.12],    # red stucco half-timber panels
       "beigestucco":[0.90,0.76,0.53],  # warm-beige triangular panels
       "redbrick":[0.68,0.31,0.20],     # fluted red-brick chimney
       "timber":[0.24,0.15,0.09],       # dark half-timber / mullions
       "mortar":[0.60,0.50,0.46],       # pale granite-ashlar mortar (not brick joints)
       "granite2":[0.74,0.52,0.48],     # darker pink granite block tone
       "granite3":[0.88,0.66,0.60],     # lighter pink granite block tone
       "foundation":[0.46,0.40,0.38],   # distinct grey-pink stone foundation
       "shinglecourse":[0.38,0.21,0.11]}  # shadow line of each shingle course
ANCHOR=(-71.30408309, 41.47015147)
FOOTPRINTS=[
 {'gersId': '4a7b89ce-716a-4f15-baea-151c12f57292', 'version': 3, 'outline': [[-71.3043045, 41.4700152], [-71.3042683, 41.4698893], [-71.3039437, 41.4699385], [-71.3039636, 41.4700095], [-71.3039972, 41.4700044], [-71.3040105, 41.4700522], [-71.3040373, 41.4700482], [-71.3040564, 41.4701164], [-71.3038457, 41.470243], [-71.3037797, 41.4702884], [-71.3038719, 41.4703736], [-71.3039759, 41.4703079], [-71.3039964, 41.4703248], [-71.3040295, 41.4703038], [-71.3040029, 41.4702803], [-71.3041185, 41.4702067], [-71.3040947, 41.470184], [-71.3041798, 41.4701718], [-71.304189, 41.4702145], [-71.3043056, 41.4701982], [-71.3042863, 41.4701265], [-71.3043343, 41.4701191], [-71.3043194, 41.4700674], [-71.3043045, 41.4700152]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform, P,
                        ModelSpec, write_model, install_panelization, Builder)
PTS=footprint_from_wkb("01030000000100000018000000a4e194b979d351c0bb4f447529bc4440696dbf2179d351c0c31e245525bc4440d1d446d073d351c0ce50dcf126bc44402a4bbe2374d351c098a7734529bc4440d604acb074d351c0f17cab1a29bc444000c974e874d351c0d834a5ab2abc4440e810dd5875d351c09745178a2abc4440ed88f9a875d351c019a831c62cbc4440ef213c3572d351c0231631ec30bc4440142c692071d351c016d8086932bc4440192b20a372d351c06e73be3335bc44406b51555774d351c075c69c0c33bc4440830651ad74d351c0b63f619a33bc44403be1253875d351c09f1738ea32bc4440e85894c874d351c0fe39162532bc4440f3e670ad76d351c0176eafbb2fbc4440c3d89d4976d351c01e8d43fd2ebc4440a5468dae77d351c03040ec962ebc444063b323d577d351c070cd1dfd2fbc444057ff31be79d351c0acd161742fbc4440bcc73e6d79d351c0d13deb1a2dbc4440446392367ad351c0cbdcd7dc2cbc444074a213f879d351c037f5262b2bbc4440a4e194b979d351c0bb4f447529bc4440",-71.30408309,41.47015147)
_T,_th=uv_transform(ANG)
DV=-6.0  # stage-9: documented house shifted 6.0 m south in the merged
# footprint (north side is the c.1920 service wing + rear additions);
# main house v -15.15..3.15, no corner crosses the north notch.
# Placement remains PROVISIONAL/unverified, too-big flag kept.
def T(u,v): return _T(u,v+DV)
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th)
    def W(face,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: s.win(face,t,w,h0,h1,kind,mat=mat)
    # stage 1/5: documented house ONLY: main u -15..-4 (11.0 m deep) x
    # v -9.15..9.15 (18.3 m wide), west inset in merged footprint,
    # placement provisional; subsidiary front gable within the rectangle
    s.walls(-15,-4,-9.15,9.15,0,4.35)                     # pink granite 1st story
    s.walls(-15,-4,-9.15,9.15,4.35,9.2,mat="shingle")     # orange-brown shingle upper
    s.roof_gable(-15,-4,-9.15,9.15,9.2,14.2,axis="v",over=0.4,gable="shingle")
    # stage-10: subsidiary front gable widened 7.5->9.0 m and projected
    # 0.5 m further west ("massive", "wide and boldly designed", Sec.7);
    # still within documented house width, placement unchanged/provisional
    s.walls(-16.1,-11,-5,4,0,4.35)                       # subsidiary front gable
    s.walls(-16.1,-11,-5,4,4.35,10.5,mat="shingle")
    s.roof_gable(-16.1,-11,-5,4,10.5,14.6,axis="u",over=0.35,gable="shingle")
    s.walls(-4,-0.3,-9.15,-4.5,0,4.1)                     # SE ell (3.7 m)
    s.walls(-4,-0.3,-9.15,-4.5,4.1,7.6,mat="shingle")
    s.roof_gable(-4,-0.3,-9.15,-4.5,7.6,10.4,axis="u",over=0.35,gable="shingle")
    s.chimney(-9.5,1.5,12.5,16.4,w=1.5,mat="redbrick")  # square fluted red-brick stack
    for d in (-0.5,0,0.5):  # fluting grooves, proud dark strips, 4 faces
        s.box(-9.5+d-0.07,-9.5+d+0.07,0.66,0.78,13.0,16.2,mat="timber")
        s.box(-9.5+d-0.07,-9.5+d+0.07,2.22,2.34,13.0,16.2,mat="timber")
        s.box(-10.34,-10.22,1.5+d-0.07,1.5+d+0.07,13.0,16.2,mat="timber")
        s.box(-8.78,-8.66,1.5+d-0.07,1.5+d+0.07,13.0,16.2,mat="timber")
    s.chimney(-14.75,-8.15,0,15.9,w=1.55,mat="redbrick")  # very tall west chimney, to ground (stage-10 panelled below)
    s.chimney(-2,-6.8,9.5,12.4,w=1.0,mat="redbrick")
    # stage 2: identity / openings / signature features
    # west front: stone casement window-walls below, banded casements in gable
    for v in (-7.6,-6.55,5.2,6.25,7.3):   # west grouped casement window-walls
        W(((-15,9.15),(-15,-9.15)),[(9.15-v)/18.3],0.92,1.05,3.85)
    for v in (-7.35,-6.3,5.7,6.75):
        W(((-15,9.15),(-15,-9.15)),[(9.15-v)/18.3],0.9,5.3,8.15)
    # long horizontal casement bands (Sec.7): wide lights, narrow dividers
    W(((-16.1,4),(-16.1,-5)),[0.178,0.5,0.822],1.8,5.6,8.6)
    W(((-16.1,4),(-16.1,-5)),[0.211,0.406,0.594,0.789],1.15,11.0,13.1)
    s.win(((-16.1,4),(-16.1,-5)),0.5,2.0,0.2,3.9,"door",mat="timber")
    # stage-9: SIDE elevations as GROUPED casement window-walls (Section 7:
    # casements grouped to form window-walls), varied group sizes/heights,
    # not uniform spaced tall windows. Proud boxes: sandstone frame, glass,
    # timber casement bars + transom, all proud of the wall face.
    def side_casements(sgn,centres,w,h0,h1):
        vf=sgn*9.15
        for u in centres:
            s.box(u-w/2-0.09,u+w/2+0.09,vf-0.02*sgn,vf+0.16*sgn,h0-0.09,h1+0.09,mat="trim")
            s.box(u-w/2,u+w/2,vf+0.08*sgn,vf+0.26*sgn,h0,h1,mat="accent")
            s.box(u-0.045,u+0.045,vf+0.24*sgn,vf+0.34*sgn,h0,h1,mat="timber")
            s.box(u-w/2,u+w/2,vf+0.24*sgn,vf+0.34*sgn,(h0+h1)/2-0.05,(h0+h1)/2+0.05,mat="timber")
            s.box(u-w/2-0.13,u+w/2+0.13,vf+0.02*sgn,vf+0.30*sgn,h0-0.20,h0-0.06,mat="trim")
    # south side (photo elevation): 4-light + 3-light window-walls below,
    # 3-light + pair + small single above
    side_casements(-1,[-13.55,-12.65,-11.75,-10.85],0.78,1.05,3.85)
    side_casements(-1,[-7.3,-6.45,-5.6],0.72,1.2,3.7)
    side_casements(-1,[-13.2,-12.35,-11.5],0.72,5.4,8.1)
    side_casements(-1,[-7.0,-6.15],0.72,5.6,7.9)
    side_casements(-1,[-4.85],0.58,6.0,7.8)
    # north side: different rhythm (asymmetrical massing), 3 + 4 below,
    # pair + small single + 3 above
    side_casements(1,[-13.4,-12.5,-11.6],0.78,1.1,3.8)
    side_casements(1,[-8.6,-7.75,-6.9,-6.05],0.72,1.25,3.65)
    side_casements(1,[-13.0,-12.15],0.72,5.5,8.0)
    side_casements(1,[-10.1],0.58,5.9,7.7)
    side_casements(1,[-8.2,-7.35,-6.5],0.72,5.45,7.95)
    # ell south face: paired casements both floors
    side_casements(-1,[-3.15,-2.25],0.76,1.05,3.65)
    side_casements(-1,[-3.0,-2.15],0.7,4.85,6.95)
    # REAR (east) wall: grouped casement pairs, varied heights (was uniform)
    # rear glazing as proud boxes: segment-window offset flips toward the
    # merged-footprint centre for this west-inset model and would bury them
    def east_casements(centres,w,h0,h1,uf=-4.0):
        for v in centres:
            s.box(uf-0.02,uf+0.16,v-w/2-0.09,v+w/2+0.09,h0-0.09,h1+0.09,mat="trim")
            s.box(uf+0.08,uf+0.26,v-w/2,v+w/2,h0,h1,mat="accent")
            s.box(uf+0.24,uf+0.34,v-0.045,v+0.045,h0,h1,mat="timber")
            s.box(uf+0.24,uf+0.34,v-w/2,v+w/2,(h0+h1)/2-0.05,(h0+h1)/2+0.05,mat="timber")
    east_casements([-1.7,-0.8],0.78,1.05,3.85)
    east_casements([2.1,3.0],0.78,1.2,3.7)
    east_casements([6.1,7.0,7.9],0.74,1.1,3.8)
    east_casements([-1.45,-0.55],0.74,5.4,8.05)
    east_casements([2.6,3.5],0.74,5.6,7.9)
    east_casements([6.6,7.5],0.74,5.45,8.0)
    east_casements([-7.55,-6.7],0.72,1.05,3.6,uf=-0.3)   # ell east pair
    east_casements([-7.4,-6.55],0.68,4.85,6.9,uf=-0.3)
    # stage-10 porte-cochere: enlarged bold gabled composition centred on
    # the front gable (was a small flat slab): 6.2 m wide, 2.5 m deep,
    # pitched shingle roof with front gable, barge/fascia, stone piers,
    # timber posts/beams/brackets, entrance steps. Low, sheltering door.
    for sgn in (-1,1):  # pitched roof slopes, panelized along depth
        for i in range(3):
            ua=-18.55+i*0.88; ub=ua+0.88
            s.B.g.quad("roof",P(T(ua,-0.5+sgn*3.25),4.12),P(T(ub,-0.5+sgn*3.25),4.12),
                       P(T(ub,-0.5),5.32),P(T(ua,-0.5),5.32))
    s.B.g.triangle("shingle",P(T(-18.52,-3.55),4.12),P(T(-18.52,2.55),4.12),
                   P(T(-18.52,-0.5),5.32))  # front gablet
    s.B.g.triangle("redstucco",P(T(-18.58,-1.25),4.30),P(T(-18.58,0.25),4.30),
                   P(T(-18.58,-0.5),4.92))  # half-timber panel in gablet
    for p_,q_ in [((-3.72,4.02),(-0.5,5.44)),((2.72,4.02),(-0.5,5.44))]:  # barge strips
        import math as _m
        dv,dh=q_[0]-p_[0],q_[1]-p_[1]; L=_m.hypot(dv,dh); nv,nh=-dh/L*0.15,dv/L*0.15
        s.B.g.quad("timber",P(T(-18.62,p_[0]+nv),p_[1]+nh),P(T(-18.62,q_[0]+nv),q_[1]+nh),
                   P(T(-18.62,q_[0]-nv),q_[1]-nh),P(T(-18.62,p_[0]-nv),p_[1]-nh))
    s.box(-18.68,-18.50,-0.62,-0.38,5.32,5.72,mat="timber")  # finial
    s.box(-18.55,-16.0,-3.72,-3.52,3.78,4.14,mat="timber")   # side beams/fascia
    s.box(-18.55,-16.0,2.52,2.72,3.78,4.14,mat="timber")
    s.box(-18.62,-18.42,-3.72,2.72,3.78,4.14,mat="timber")   # front beam
    for u in (-18.2,-17.5,-16.8):  # ceiling joists under the roof
        s.box(u-0.07,u+0.07,-3.5,2.5,3.66,3.80,mat="timber")
    for v in (-3.35,2.35):  # stone piers + timber posts, capitals/bases
        s.box(-18.52,-17.98,v-0.27,v+0.27,0,1.05,mat="foundation")
        s.box(-18.58,-17.92,v-0.33,v+0.33,1.05,1.22,mat="trim")
        s.column(-18.25,v,1.22,3.78,r=0.17,mat="timber")
        s.box(-18.50,-18.0,v-0.25,v+0.25,3.50,3.80,mat="trim")
        s.box(-18.45,-17.55,v-0.08,v+0.08,3.05,3.78,mat="timber")  # bracket arm
    for v in (-3.35,2.35):  # rear half-posts against the gable face
        s.column(-16.35,v,0,3.78,r=0.14,mat="timber")
        s.box(-16.58,-16.12,v-0.22,v+0.22,0,0.32,mat="foundation")
    s.box(-17.9,-16.05,-1.85,0.85,0,0.18,mat="foundation")   # entrance steps
    s.box(-17.55,-16.05,-1.65,0.65,0.18,0.36,mat="trim")
    s.box(-18.72,-18.60,-0.68,-0.32,3.05,3.55,mat="accent")  # hanging lantern
    s.box(-18.66,-18.58,-0.55,-0.45,3.55,3.80,mat="timber")
    # stage-9 custom dormers: shingle cheeks/front (not granite-pink),
    # dark gable cap, bodies buried well into the roof slope so no thin
    # shard pokes through (the old s.dormer rear shard). One small dormer
    # is documented; the rear one keeps the east slope fenestrated.
    def dormer_west(vc):
        # front face u=-14.15 on the west slope, body east to u=-11.6
        for va,vb in [(vc-0.75,vc-0.58),(vc+0.58,vc+0.75)]:  # cheeks
            s.box(-14.15,-11.6,va,vb,9.85,11.55,mat="shingle")
        s.box(-14.28,-14.05,vc-0.75,vc+0.75,9.85,11.55,mat="shingle")  # front
        s.B.g.triangle("shingle",P(T(-14.29,vc-0.75),11.55),
                       P(T(-14.29,vc+0.75),11.55),P(T(-14.29,vc),12.28))
        s.box(-14.42,-14.26,vc-0.45,vc+0.45,10.25,11.32,mat="accent")  # glass
        s.box(-14.48,-14.40,vc-0.045,vc+0.045,10.25,11.32,mat="timber")
        s.box(-14.48,-14.40,vc-0.45,vc+0.45,10.73,10.83,mat="timber")
        for sgn in (-1,1):  # gable cap quads, ridge buried in main slope
            s.B.g.quad("roof",P(T(-14.45,vc+sgn*0.92),11.52),P(T(-11.55,vc+sgn*0.92),11.52),
                       P(T(-11.55,vc),12.30),P(T(-14.45,vc),12.30))
    def dormer_east(vc):
        # front face u=-4.85 on the east slope, body west to u=-7.4
        for va,vb in [(vc-0.75,vc-0.58),(vc+0.58,vc+0.75)]:
            s.box(-7.4,-4.85,va,vb,9.85,11.55,mat="shingle")
        s.box(-4.95,-4.72,vc-0.75,vc+0.75,9.85,11.55,mat="shingle")
        s.B.g.triangle("shingle",P(T(-4.71,vc-0.75),11.55),
                       P(T(-4.71,vc+0.75),11.55),P(T(-4.71,vc),12.28))
        s.box(-4.74,-4.58,vc-0.45,vc+0.45,10.25,11.32,mat="accent")
        s.box(-4.60,-4.52,vc-0.045,vc+0.045,10.25,11.32,mat="timber")
        s.box(-4.60,-4.52,vc-0.45,vc+0.45,10.73,10.83,mat="timber")
        for sgn in (-1,1):
            s.B.g.quad("roof",P(T(-4.55,vc+sgn*0.92),11.52),P(T(-7.45,vc+sgn*0.92),11.52),
                       P(T(-7.45,vc),12.30),P(T(-4.55,vc),12.30))
    dormer_west(6.4)
    dormer_east(-6.5)
    # stage 3: materials / refinement (explicit base colours in main)
    s.band(-15,-4,-9.15,9.15,4.20,4.50,mat="trim",off=0.10)  # orange sandstone string course
    s.band(-16.1,-11,-5,4,4.20,4.50,mat="trim",off=0.10)
    # orange sandstone sill course + corner quoins, first story (proud)
    s.band(-15,-4,-9.15,9.15,0.82,1.02,mat="trim",off=0.10)
    s.band(-16.1,-11,-5,4,0.82,1.02,mat="trim",off=0.10)
    for (cu,cv) in [(-15,-9.15),(-15,9.15),(-4,-9.15),(-4,9.15)]:
        s.box(cu-0.20,cu+0.20,cv-0.20,cv+0.20,0,4.35,mat="trim")
    # half-timber + RED stucco: four NARROW panels dividing the wide
    # 2nd-floor casement band of the front gable (Section 7), timber-framed;
    # strong horizontal rails top/bottom of both window tiers (stage-10)
    for v in (-4.68,-1.95,0.95,3.68):
        s.box(-16.34,-16.10,v-0.32,v+0.32,5.55,8.65,mat="redstucco")
    for v in (-4.95,-4.32,-2.32,-1.58,0.58,1.32,3.32,3.95):
        s.box(-16.42,-16.10,v-0.11,v+0.11,4.4,10.45,mat="timber")
    for h0,h1 in [(8.68,8.98),(5.26,5.56),(10.72,10.98),(13.18,13.44)]:
        s.box(-16.42,-16.10,-5.0,4.0,h0,h1,mat="timber")
    # warm-BEIGE triangular stucco panels flanking 3rd-story windows
    for (va,vb) in [(-4.95,-3.95),(2.95,3.95)]:
        s.B.g.triangle("beigestucco",P(s.T(-16.32,va),10.60),
                       P(s.T(-16.32,vb),10.60),P(s.T(-16.32,(va+vb)/2),13.30))
    # red-stucco half-timber panels inset in upper side walls (Section 7),
    # placed between the stage-9 casement groups, timber-framed
    for sgn,us in [(-1,[-9.55]),(1,[-11.05,-5.15])]:
        for u in us:
            s.box(u-0.55,u+0.55,sgn*9.15-0.02*sgn,sgn*9.15+0.24*sgn,5.4,8.2,mat="redstucco")
            s.box(u-0.68,u-0.55,sgn*9.15-0.02*sgn,sgn*9.15+0.28*sgn,5.3,8.3,mat="timber")
            s.box(u+0.55,u+0.68,sgn*9.15-0.02*sgn,sgn*9.15+0.28*sgn,5.3,8.3,mat="timber")
            s.box(u-0.68,u+0.68,sgn*9.15-0.02*sgn,sgn*9.15+0.28*sgn,8.2,8.34,mat="timber")
            s.box(u-0.68,u+0.68,sgn*9.15-0.02*sgn,sgn*9.15+0.28*sgn,5.26,5.4,mat="timber")
    # stage-9 clean bargeboards: continuous sloped timber strips (single
    # quads, no stepped/jagged boxes) on front, main N/S and ell gables;
    # carved ornament suggested by a small apex finial + drop pendants
    def strip_side(sgn,p,q,w=0.32,mat="timber"):  # plane v=const, p/q=(u,h)
        import math as _m
        du,dh=q[0]-p[0],q[1]-p[1]; L=_m.hypot(du,dh); nu,nh=-dh/L*w/2,du/L*w/2
        vf=sgn*9.60
        s.B.g.quad(mat,P(T(p[0]+nu,vf),p[1]+nh),P(T(q[0]+nu,vf),q[1]+nh),
                   P(T(q[0]-nu,vf),q[1]-nh),P(T(p[0]-nu,vf),p[1]-nh))
    def strip_front(p,q,w=0.34,mat="timber",uf=-16.02):  # plane u=const, p/q=(v,h)
        import math as _m
        dv,dh=q[0]-p[0],q[1]-p[1]; L=_m.hypot(dv,dh); nv,nh=-dh/L*w/2,dv/L*w/2
        s.B.g.quad(mat,P(T(uf,p[0]+nv),p[1]+nh),P(T(uf,q[0]+nv),q[1]+nh),
                   P(T(uf,q[0]-nv),q[1]-nh),P(T(uf,p[0]-nv),p[1]-nh))
    strip_front((-5.35,10.32),(-0.5,14.75),uf=-16.52)  # subsidiary front gable
    strip_front((4.35,10.32),(-0.5,14.75),uf=-16.52)
    s.box(-16.62,-16.38,-0.67,-0.33,14.65,15.15,mat="timber")  # apex finial
    for sgn in (-1,1):                          # main gables N + S
        strip_side(sgn,(-15.45,9.02),(-9.5,14.38))
        strip_side(sgn,(-3.55,9.02),(-9.5,14.38))
        s.box(-9.67,-9.33,sgn*9.52,sgn*9.72,14.30,14.78,mat="timber")
    strip_front((-9.42,7.42),(-6.825,10.55),w=0.28,uf=0.10)   # ell gable
    strip_front((-4.23,7.42),(-6.825,10.55),w=0.28,uf=0.10)
    # casement subdivision grids, proud of glass (glass sits ~0.21 proud
    # of wall via panelized poly offset; bars at 0.24-0.36 proud):
    # west window-walls + upper casements, 3-light with transom
    for v in (-7.6,-6.55,5.2,6.25,7.3):
        s.box(-15.36,-15.22,v-0.05,v+0.05,1.05,3.85,mat="timber")
        s.box(-15.36,-15.22,v-0.46,v+0.46,2.40,2.50,mat="timber")
    for v in (-7.35,-6.3,5.7,6.75):
        s.box(-15.36,-15.22,v-0.05,v+0.05,5.3,8.15,mat="timber")
        s.box(-15.36,-15.22,v-0.45,v+0.45,6.67,6.77,mat="timber")
    # front-gable banded casements, 3-light
    for v in (-3.4,-0.5,2.4):
        for dv in (-0.6,0,0.6):
            s.box(-16.48,-16.34,v+dv-0.05,v+dv+0.05,5.6,8.6,mat="timber")
        s.box(-16.48,-16.34,v-0.9,v+0.9,7.05,7.15,mat="timber")
    for v in (-3.1,-1.35,0.35,2.1):
        s.box(-16.48,-16.34,v-0.05,v+0.05,11.0,13.1,mat="timber")
        s.box(-16.48,-16.34,v-0.58,v+0.58,12.0,12.1,mat="timber")
    # ---- stage-9 gable-triangle detail (N + S main gables, photo south:
    # grouped attic casements, half-timbering, stucco panels; was blank)
    def gable_detail(sgn):
        vf=sgn*9.15
        # grouped attic casements: 3-light centre + small squares flanking
        for u,w,h0,h1 in [(-10.35,0.72,9.70,12.10),(-9.5,0.72,9.70,12.10),
                          (-8.65,0.72,9.70,12.10),(-12.35,0.62,9.70,11.05),
                          (-6.65,0.62,9.70,11.05)]:
            s.box(u-w/2-0.09,u+w/2+0.09,vf+0.02*sgn,vf+0.18*sgn,h0-0.09,h1+0.09,mat="trim")
            s.box(u-w/2,u+w/2,vf+0.10*sgn,vf+0.28*sgn,h0,h1,mat="accent")
            s.box(u-0.045,u+0.045,vf+0.26*sgn,vf+0.36*sgn,h0,h1,mat="timber")
            s.box(u-w/2,u+w/2,vf+0.26*sgn,vf+0.36*sgn,(h0+h1)/2-0.05,(h0+h1)/2+0.05,mat="timber")
        # half-timber framing: centre post, collar beam, diagonal braces
        s.box(-9.62,-9.38,vf+0.04*sgn,vf+0.20*sgn,12.20,14.05,mat="timber")
        s.box(-11.45,-7.55,vf+0.04*sgn,vf+0.20*sgn,12.28,12.52,mat="timber")
        s.box(-14.85,-4.15,vf+0.04*sgn,vf+0.20*sgn,9.20,9.44,mat="timber")
        def brace(p,q,w=0.20):
            import math as _m
            du,dh=q[0]-p[0],q[1]-p[1]; L=_m.hypot(du,dh); nu,nh=-dh/L*w/2,du/L*w/2
            vv=vf+0.22*sgn
            s.B.g.quad("timber",P(T(p[0]+nu,vv),p[1]+nh),P(T(q[0]+nu,vv),q[1]+nh),
                       P(T(q[0]-nu,vv),q[1]-nh),P(T(p[0]-nu,vv),p[1]-nh))
        brace((-14.55,9.45),(-11.15,11.95)); brace((-4.45,9.45),(-7.85,11.95))
        brace((-13.55,9.45),(-11.35,10.85)); brace((-5.45,9.45),(-7.65,10.85))
        # diamond half-timber motif above the collar (photo gable pattern)
        for p,q in [((-9.5,13.95),(-10.35,13.20)),((-10.35,13.20),(-9.5,12.55)),
                    ((-9.5,12.55),(-8.65,13.20)),((-8.65,13.20),(-9.5,13.95))]:
            brace(p,q,w=0.16)
        # stucco panels: beige triangles flanking, red panel at the apex
        vv=vf+0.14*sgn
        s.B.g.triangle("beigestucco",P(T(-13.95,vv),9.50),P(T(-11.05,vv),9.50),
                       P(T(-12.50,vv),11.35))
        s.B.g.triangle("beigestucco",P(T(-7.95,vv),9.50),P(T(-5.05,vv),9.50),
                       P(T(-6.50,vv),11.35))
        s.B.g.triangle("redstucco",P(T(-10.15,vv),12.60),P(T(-8.85,vv),12.60),
                       P(T(-9.5,vv),13.80))
        # shingle coursing across the triangle, narrowing with the slope,
        # behind casements/panels (proud of gable face only)
        for h in (9.85,10.40,10.95,11.50,12.05,12.60,13.15):
            half=5.5*(14.2-h)/5.0-0.25
            s.box(-9.5-half,-9.5+half,vf+0.01*sgn,vf+0.09*sgn,h,h+0.045,mat="shinglecourse")
    gable_detail(-1); gable_detail(1)
    # ---- stage-9 granite random ashlar: geometric mortar joints, varied
    # course heights + irregular staggered verticals (not checker tile).
    # Joints sit proud of granite but behind glass/trim.
    def ashlar(axis,fixed,lo,hi,out,h_top=4.35,seed=0):
        # large irregular granite blocks: varied tall courses, long blocks,
        # pale mortar, alternating block-tone plates -- random ashlar,
        # not regular pink brickwork (stage-10)
        courses=[0.0,0.74,1.32,2.10,2.66,3.42,3.94,h_top]
        spacings=[2.35,1.5,2.75,1.85,3.05,1.65,2.2]
        for ci,(ha,hb) in enumerate(zip(courses,courses[1:])):
            if hb>h_top+0.01: break
            if axis=="u":
                s.box(fixed-0.02*out,fixed+0.10*out,lo,hi,hb-0.045,hb+0.045,mat="mortar")
            else:
                s.box(lo,hi,fixed-0.02*out,fixed+0.10*out,hb-0.045,hb+0.045,mat="mortar")
            x=lo+0.7+0.53*((ci+seed)%3); prev=lo; k=ci+seed
            while True:
                xb=min(x,hi)
                if (k+ci)%3==0 and xb-prev>0.8:  # block-tone plate
                    if not (fixed==-16.1 and ha<3.9 and prev<0.7 and xb>-1.7):
                        mat="granite2" if (k//3)%2==0 else "granite3"
                        if axis=="u":
                            s.box(fixed+0.015*out,fixed+0.06*out,prev+0.07,xb-0.07,ha+0.06,hb-0.06,mat=mat)
                        else:
                            s.box(prev+0.07,xb-0.07,fixed+0.015*out,fixed+0.06*out,ha+0.06,hb-0.06,mat=mat)
                if xb>=hi-0.01: break
                if axis=="u":
                    s.box(fixed-0.02*out,fixed+0.10*out,x-0.045,x+0.045,ha,hb,mat="mortar")
                else:
                    s.box(x-0.045,x+0.045,fixed-0.02*out,fixed+0.10*out,ha,hb,mat="mortar")
                prev=x; x+=spacings[k%len(spacings)]; k+=1
    ashlar("u",-15,-9.15,9.15,-1,seed=0)          # main west
    ashlar("u",-4,-9.15,9.15,1,seed=2)            # main east
    ashlar("v",-9.15,-15,-4,-1,seed=1)            # main south
    ashlar("v",9.15,-15,-4,1,seed=3)              # main north
    ashlar("u",-16.1,-5,4,-1,seed=4)            # front gable west
    ashlar("v",-5,-16.1,-11,-1,seed=5)            # front gable south
    ashlar("v",4,-16.1,-11,1,seed=6)            # front gable north
    ashlar("u",-0.3,-9.15,-4.5,1,h_top=4.1,seed=7)   # ell east
    ashlar("v",-9.15,-4,-0.3,-1,h_top=4.1,seed=2)    # ell south
    ashlar("v",-4.5,-4,-0.3,1,h_top=4.1,seed=5)      # ell north
    # ---- stage-9 shingle coursing + decorative cut-shingle diamond bands
    # (Section 7: warm brown shingles cut in various decorative shapes)
    def courses(axis,fixed,lo,hi,out,h0,h1):
        h=h0
        while h<h1:
            if axis=="u":
                s.box(fixed-0.02*out,fixed+0.10*out,lo,hi,h,h+0.045,mat="shinglecourse")
            else:
                s.box(lo,hi,fixed-0.02*out,fixed+0.10*out,h,h+0.045,mat="shinglecourse")
            h+=0.45
    courses("u",-15,-9.15,9.15,-1,4.90,9.05)      # main west upper
    courses("u",-4,-9.15,9.15,1,4.90,9.05)        # main east upper
    courses("v",-9.15,-15,-4,-1,4.90,9.05)        # main south upper
    courses("v",9.15,-15,-4,1,4.90,9.05)          # main north upper
    courses("u",-16.1,-5,4,-1,4.90,10.35)       # front gable west
    courses("v",-5,-16.1,-11,-1,4.90,10.35)
    courses("v",4,-16.1,-11,1,4.90,10.35)
    courses("u",-0.3,-9.15,-4.5,1,4.55,7.45)      # ell upper
    courses("v",-9.15,-4,-0.3,-1,4.55,7.45)
    courses("v",-4.5,-4,-0.3,1,4.55,7.45)
    def diamond_band(axis,fixed,lo,hi,out,hc):
        x=lo+0.55; k=0
        while x<hi-0.3:
            mat="beigestucco" if k%2==0 else "shinglecourse"  # toned down: no red
            if axis=="u":
                vv=fixed+0.13*out
                pts=[(vv,x,hc+0.17),(vv,x+0.20,hc),(vv,x,hc-0.17),(vv,x-0.20,hc)]
                s.B.g.triangle(mat,P(T(pts[0][0],pts[0][1]),pts[0][2]),
                               P(T(pts[1][0],pts[1][1]),pts[1][2]),P(T(pts[2][0],pts[2][1]),pts[2][2]))
                s.B.g.triangle(mat,P(T(pts[0][0],pts[0][1]),pts[0][2]),
                               P(T(pts[2][0],pts[2][1]),pts[2][2]),P(T(pts[3][0],pts[3][1]),pts[3][2]))
            else:
                vv=fixed+0.13*out
                s.B.g.triangle(mat,P(T(x,vv),hc+0.17),P(T(x+0.20,vv),hc),P(T(x,vv),hc-0.17))
                s.B.g.triangle(mat,P(T(x,vv),hc+0.17),P(T(x,vv),hc-0.17),P(T(x-0.20,vv),hc))
            x+=1.18; k+=1
    diamond_band("v",-9.15,-15,-4,-1,8.68)        # south decorative band
    diamond_band("v",9.15,-15,-4,1,8.68)          # north
    diamond_band("u",-15,-9.15,9.15,-1,8.68)      # west
    diamond_band("u",-16.1,-5,4,-1,9.95)        # front gable band
    diamond_band("u",-4,-9.15,9.15,1,8.68)        # east
    # ---- stage-10 west chimney ornament: panelled stack to the ground
    # (photo: ornate panelled very tall chimney near SW corner). Recessed
    # dark panels in sandstone frames with brick inner panel + diamond,
    # on west and south faces; band courses, corbelled cap, stone plinth.
    s.box(-15.72,-13.78,-9.12,-7.18,0,0.92,mat="foundation")       # plinth
    s.box(-15.80,-13.70,-9.20,-7.10,0.92,1.10,mat="trim")          # plinth cap
    for h in (3.78,6.88,9.98,12.78):                               # band courses
        s.box(-15.66,-13.84,-9.06,-7.24,h,h+0.24,mat="redbrick")
    s.box(-15.74,-13.76,-9.14,-7.16,15.18,15.42,mat="redbrick")    # corbel steps
    s.box(-15.84,-13.66,-9.24,-7.06,15.42,15.66,mat="trim")
    for i,(h0,h1) in enumerate([(1.30,3.55),(4.22,6.65),(7.32,9.75),
                                (10.42,12.55),(13.22,14.95)]):
        # west face panels
        s.box(-15.68,-15.50,-8.72,-7.58,h0,h1,mat="timber")
        s.box(-15.76,-15.62,-8.60,-7.70,h0+0.14,h1-0.14,mat="redstucco")
        s.box(-15.82,-15.70,-8.48,-7.82,h0+0.30,h1-0.30,mat="redbrick")
        # south face panels
        s.box(-15.32,-14.18,-9.08,-8.90,h0,h1,mat="timber")
        s.box(-15.20,-14.30,-9.16,-9.02,h0+0.14,h1-0.14,mat="redstucco")
        s.box(-15.08,-14.42,-9.22,-9.10,h0+0.30,h1-0.30,mat="redbrick")
        hc=(h0+h1)/2; mat="beigestucco" if i%2==0 else "redstucco"
        s.B.g.triangle(mat,P(T(-15.86,-8.15),hc+0.34),P(T(-15.86,-7.81),hc),P(T(-15.86,-8.15),hc-0.34))
        s.B.g.triangle(mat,P(T(-15.86,-8.15),hc+0.34),P(T(-15.86,-8.15),hc-0.34),P(T(-15.86,-8.49),hc))
        s.B.g.triangle(mat,P(T(-14.75,-9.26),hc+0.34),P(T(-14.41,-9.26),hc),P(T(-14.75,-9.26),hc-0.34))
        s.B.g.triangle(mat,P(T(-14.75,-9.26),hc+0.34),P(T(-14.75,-9.26),hc-0.34),P(T(-15.09,-9.26),hc))
    # ---- stage-10 south pent/skirt eave (south photo): sloping shingle
    # pent across the south elevation below the gable, fascia + corbels
    for i in range(7):
        ua=-15.35+i*1.68; ub=ua+1.68
        s.B.g.quad("roof",P(T(ua,-9.02),9.08),P(T(ub,-9.02),9.08),
                   P(T(ub,-10.18),8.46),P(T(ua,-10.18),8.46))
    s.box(-15.42,-3.58,-10.26,-10.10,8.20,8.48,mat="timber")       # fascia
    for u in (-14.6,-12.9,-11.2,-9.5,-7.8,-6.1,-4.4):              # corbels
        s.box(u-0.09,u+0.09,-10.08,-9.12,7.92,8.22,mat="timber")
        s.box(u-0.13,u+0.13,-9.35,-9.10,7.70,7.94,mat="trim")
    for ua in (-15.42,-3.72):                                      # end cheeks
        s.B.g.triangle("shingle",P(T(ua,-9.02),9.08),P(T(ua,-10.18),8.46),P(T(ua,-9.02),8.46))
    # ---- stage-10 ell gable detail (was blank): attic casement pair,
    # half-timber post/collar/diagonals, beige triangles, coursing
    for v in (-7.38,-6.27):
        s.box(0.06,0.24,v-0.40,v+0.40,7.95,9.35,mat="trim")
        s.box(0.16,0.34,v-0.31,v+0.31,8.04,9.26,mat="accent")
        s.box(0.32,0.42,v-0.045,v+0.045,8.04,9.26,mat="timber")
        s.box(0.32,0.42,v-0.31,v+0.31,8.60,8.70,mat="timber")
    s.box(0.10,0.28,-6.95,-6.70,9.40,10.25,mat="timber")           # centre post
    s.box(0.10,0.28,-8.15,-5.50,9.42,9.62,mat="timber")            # collar
    strip_front((-8.95,7.70),(-7.55,9.35),w=0.17,uf=0.30)          # diagonals
    strip_front((-4.70,7.70),(-6.10,9.35),w=0.17,uf=0.30)
    s.B.g.triangle("beigestucco",P(T(0.18,-8.95),7.72),P(T(0.18,-7.95),7.72),P(T(0.18,-8.45),8.85))
    s.B.g.triangle("beigestucco",P(T(0.18,-5.70),7.72),P(T(0.18,-4.70),7.72),P(T(0.18,-5.20),8.85))
    s.B.g.triangle("redstucco",P(T(0.18,-7.25),9.68),P(T(0.18,-6.40),9.68),P(T(0.18,-6.825),10.28))
    for h in (8.05,8.55,9.05,9.55):
        half=2.3*(10.4-h)/2.8-0.18
        s.box(0.04,0.13,-6.825-half,-6.825+half,h,h+0.05,mat="shinglecourse")
    # ---- stage-10 distinct stone foundation course + water table,
    # proud of granite on every face (gap at the entrance door)
    found=[(-15,-4,-9.34,-9.10),(-15,-4,9.10,9.34),(-4.02,-3.78,-9.15,9.15),
           (-15.24,-15.0,-9.15,-5.0),(-15.24,-15.0,4.0,9.15),
           (-16.34,-16.08,-5.0,-1.65),(-16.34,-16.08,0.65,4.0),
           (-16.1,-15.0,-5.24,-5.0),(-16.1,-15.0,4.0,4.24),
           (-4,-0.3,-9.34,-9.10),(-0.32,-0.08,-9.15,-4.5),(-4,-0.3,-4.74,-4.5)]
    for u0,u1,v0,v1 in found:
        s.box(u0,u1,v0,v1,0,0.72,mat="foundation")
        s.box(u0+0.03,u1-0.03,v0+0.03,v1-0.03,0.72,0.90,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'2.5-story stone/shingle house, tall gables; Overture h7.0 low for merged footprint',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def write_candidate():
    geom=build().B.g
    extra={k:geom.materials.pop(k) for k in list(geom.materials)
           if k not in ("wall","roof","trim","accent")}
    r=write_model(SPEC,geom,HERE,"candidate",stage=10,texture_from_stage=3,
                  wall_color_from_stage=3)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]][:3]+[1]
    if extra:  # append explicit documented-material primitives
        buf=bytearray(base64.b64decode(d["buffers"][0]["uri"].split(",",1)[1]))
        def add_view(data,target=None):
            while len(buf)%4: buf.append(0)
            off=len(buf); buf.extend(data)
            v={"buffer":0,"byteOffset":off,"byteLength":len(data)}
            if target: v["target"]=target
            d["bufferViews"].append(v); return len(d["bufferViews"])-1
        for name,bucket in extra.items():
            pos,norm,uv,idx=(bucket["positions"],bucket["normals"],bucket["uvs"],bucket["indices"])
            pv=add_view(struct.pack(f"<{len(pos)}f",*pos),34962)
            nv=add_view(struct.pack(f"<{len(norm)}f",*norm),34962)
            tv=add_view(struct.pack(f"<{len(uv)}f",*uv),34962)
            iv=add_view(struct.pack(f"<{len(idx)}I",*idx),34963)
            xs,ys,zs=pos[0::3],pos[1::3],pos[2::3]; base=len(d["accessors"])
            d["accessors"].extend([
                {"bufferView":pv,"componentType":5126,"count":len(xs),"type":"VEC3",
                 "min":[min(xs),min(ys),min(zs)],"max":[max(xs),max(ys),max(zs)]},
                {"bufferView":nv,"componentType":5126,"count":len(xs),"type":"VEC3"},
                {"bufferView":tv,"componentType":5126,"count":len(xs),"type":"VEC2"},
                {"bufferView":iv,"componentType":5125,"count":len(idx),"type":"SCALAR"}])
            d["materials"].append({"name":name,"doubleSided":True,
                "pbrMetallicRoughness":{"baseColorFactor":EXTRA[name][:3]+[1],
                "roughnessFactor":0.9,"metallicFactor":0}})
            d["meshes"][0]["primitives"].append({
                "attributes":{"POSITION":base,"NORMAL":base+1,"TEXCOORD_0":base+2},
                "indices":base+3,"material":len(d["materials"])-1})
        d["buffers"][0]={"byteLength":len(buf),
            "uri":"data:application/octet-stream;base64,"+base64.b64encode(bytes(buf)).decode()}
    p.write_text(json.dumps(d,separators=(",",":")))
    return r
def main():
    print(REF,write_candidate())
if __name__=="__main__":
    main()
