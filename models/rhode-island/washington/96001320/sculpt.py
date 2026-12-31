#!/usr/bin/env python3
"""Gardner, R. R., House (96001320), South Kingstown, Washington County, RI.
Evidence: R.R. Gardner House 1896 Queen Anne: 3-by-4 bay 2.5-story cross-gable facing north, large exterior fieldstone chimney east, pedimented north facade gable patterned shingles floral carving/date 1896 (plain band, no text) wood X between gable windows, pedimented east/west cross-gables pattern shingles, full porch facade wrapping east first bay turned posts brackets hipped roof modillion frieze balustrade granite steps, entrance westernmost bay extra-wide panelled door, bay windows first-floor facade, SE sunroom plate glass, early-20c 2-story flank-gable ell rear SW + 1-story 2-bay garage south, granite foundation clapboard/shingle asphalt roof, 1/1 6/6 paired sash shutters. Photo1 facade/porch/garage. Barn SE, schoolhouse west, sheds south (not modelled).
Match: REASSIGNED outside top candidates: all top-5 score0 106-132m (8b6cd643 SE barn, b5601327/a692e65d west schoolhouse duplicates, sheds) rejected. Chosen f0d19b7f v2 area280m2 merged house+ell+garage NW cluster, barn SE and schoolhouse W convergent with text; overlapping duplicate 64e62fe2 rejected as duplicate fragment. Assessor first-floor 1841sqft+porch/garage supports merged area. Identity held/provisional.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 10 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials; stage-5 judge fix;
stage-7 second fix: valley-cut cross-gable, legible shingle pediments;
stage-9 final fix: lower/narrower lighter-grey roofs, coursed fieldstone
chimney with cap, granite-grey porch/foundation base (candidate)."""
import json, sys
from pathlib import Path
REF="96001320"; NAME="Gardner, R. R., House"; GERS="f0d19b7f-dd02-4616-abcc-28b3f3550339"
ANG=10; EAVE=6.6; TOTAL=10.0
# Stage-9: roof lightened 0.30->0.55 medium-grey asphalt toward the
# nomination photo (also makes the roof-material porch deck/foundation
# bands read granite-grey, not near-black); accent lightened modestly
# toward the photo's light patterned shingles/fieldstone. Wall/trim kept.
WALL=[0.93, 0.91, 0.86]; ROOF=[0.55, 0.53, 0.50]; ACCENT=[0.48, 0.40, 0.33]; TRIM=[0.96, 0.94, 0.90]; TEXTURE="clapboard"
ANCHOR=(-71.53176929, 41.45320853)
FOOTPRINTS=[
 {'gersId': 'f0d19b7f-dd02-4616-abcc-28b3f3550339', 'version': 2, 'outline': [[-71.5316807, 41.4532293], [-71.5316867, 41.4532522], [-71.5316757, 41.4532538], [-71.5316937, 41.4533223], [-71.5318124, 41.4533048], [-71.5317966, 41.4532448], [-71.5318107, 41.4532428], [-71.5318008, 41.4532053], [-71.5318716, 41.4531949], [-71.5318671, 41.4531777], [-71.5319316, 41.4531682], [-71.5319184, 41.4531177], [-71.5317945, 41.4531361], [-71.5317911, 41.4531232], [-71.5316599, 41.4531426], [-71.5316765, 41.4532059], [-71.5316866, 41.4532044], [-71.5316927, 41.4532275], [-71.5316807, 41.4532293]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, install_panelization, Builder, P)
PTS=footprint_from_wkb("01030000000100000013000000859a7c0e07e251c0638bee6a03ba4440f60da72707e251c087eb072b04ba4440fce483f906e251c0d4e4733804ba4440503f034507e251c01586127706ba4440de66e03609e251c0568f45e405ba4440f0479bf408e251c0818af4ec03ba44406c0abf2f09e251c0e0922ddc03ba444025ff380609e251c0dbef9aa102ba4440f5ea2d2f0ae251c0641b5d4a02ba444060144e1c0ae251c0646314ba01ba44405f6dd62a0be251c0294b636a01ba4440000979f30ae251c08f5ec3c2ffb94440556ccceb08e251c089111d5d00ba444073b389dd08e251c08987e6f0ffb944400ec63eb706e251c053b6a39300ba444050e3defc06e251c0586da3a602ba44402cae3b2707e251c09f330e9a02ba44406781d14007e251c0ec12d55b03ba4440859a7c0e07e251c0638bee6a03ba4440",-71.53176929,41.45320853)
T,_th=uv_transform(ANG)
# stage-5: segment long walls (~0.9 m panels) and offset opening
# planes proud of walls so openings survive painter triangulation
install_panelization(Builder,[True,0.9])
def build():
    s=UVSculptor(PTS,T,_th)
    # main block north facade v+, ell rear SW, garage south of ell. Stage-5 judge fix.
    # True cross-gable: N-S main roof + E-W cross roof, pedimented gable walls in
    # patterned-shingle accent (no roof-material wall band / dark slab).
    s.walls(-4.8,4.8,-1.0,8.0,0,6.6)
    # Stage-7 valley-cut cross-gable, stage-9 de-scaled: main ridge
    # 9.6->9.3 m, cross ridge 9.0->8.7 m and narrowed v 1.3..5.7 ->
    # 1.45..5.55, overhangs 0.18->0.08 (eaves u=+-4.88), so the roof
    # planes no longer dominate the light facade. Valley lines run from
    # the shared eave corners (+-4.88, 1.37/5.63, 6.6) to (+-1.08, 3.5,
    # 8.7) where the cross ridge meets the main slopes; each plane is
    # the visible (upper-envelope) part only, pediments fully exposed.
    def tri(mat,a,b,c): s.B.g.triangle(mat,P(s.T(a[0],a[1]),a[2]),
                                        P(s.T(b[0],b[1]),b[2]),P(s.T(c[0],c[1]),c[2]))
    def quad(mat,a,b,c,d): tri(mat,a,b,c); tri(mat,a,c,d)
    for sg in (1,-1):  # main east/west slopes, valley-notched
        E=lambda v:(sg*4.88,v,6.6); R=lambda v:(0.0,v,9.3); V=(sg*1.08,3.5,8.7)
        quad("roof",E(8.08),E(5.63),R(5.63),R(8.08))          # north strip
        quad("roof",E(1.37),E(-1.08),R(-1.08),R(1.37))        # south strip
        tri("roof",R(5.63),E(5.63),V); tri("roof",R(5.63),V,R(1.37))
        tri("roof",R(1.37),V,E(1.37))
    # cross slopes: visible only outboard of the valleys, four side
    # triangles meeting cross-ridge segments u=+-1.08..+-4.88
    tri("roof",(4.88,5.63,6.6),(4.88,3.5,8.7),(1.08,3.5,8.7))
    tri("roof",(-4.88,3.5,8.7),(-4.88,5.63,6.6),(-1.08,3.5,8.7))
    tri("roof",(4.88,3.5,8.7),(4.88,1.37,6.6),(1.08,3.5,8.7))
    tri("roof",(-4.88,1.37,6.6),(-4.88,3.5,8.7),(-1.08,3.5,8.7))
    # pedimented patterned-shingle gable walls (accent), proud of wall plane
    tri("accent",(-4.8,8.02,6.6),(4.8,8.02,6.6),(0,8.02,9.3))     # facade N
    tri("accent",(4.8,-1.02,6.6),(-4.8,-1.02,6.6),(0,-1.02,9.3))  # rear S
    tri("accent",(4.82,1.45,6.6),(4.82,5.55,6.6),(4.82,3.5,8.7))  # east cross
    tri("accent",(-4.82,5.55,6.6),(-4.82,1.45,6.6),(-4.82,3.5,8.7)) # west cross
    # trim rake boards outlining every pediment + shingle-course lines
    for sg in (1,-1):
        quad("trim",(sg*4.84,8.08,6.56),(sg*4.60,8.08,6.56),
             (sg*0.04,8.08,9.20),(sg*0.24,8.08,9.04))               # facade rake
        quad("trim",(sg*4.84,-1.08,6.56),(sg*0.24,-1.08,9.04),
             (sg*0.04,-1.08,9.20),(sg*4.60,-1.08,6.56))             # rear rake
        for vs in (1.45,5.55):  # east/west cross-gable rakes
            vi=vs+(0.24 if vs<3.5 else -0.24)
            quad("trim",(sg*4.86,vs-(0.06 if vs<3.5 else -0.06),6.56),
                 (sg*4.86,vi,6.56),(sg*4.86,3.5+(0.20 if vs<3.5 else -0.20),8.50),
                 (sg*4.86,3.5,8.64))
    for h,hw in ((7.25,3.64),(7.85,2.58),(8.45,1.51)):  # facade shingle courses
        s.box(-hw,hw,7.99,8.06,h,h+0.07,mat="trim")
    for sg in (1,-1):
        for h,hw in ((7.25,1.42),(7.85,0.83)):  # cross-gable shingle courses
            s.box(min(sg*4.79,sg*4.86),max(sg*4.79,sg*4.86),3.5-hw,3.5+hw,h,h+0.07,mat="trim")
    s.walls(-8.6,-2.6,-6.0,-1.0,0,5.8); s.roof_gable(-8.6,-2.6,-6.0,-1.0,5.8,7.7,axis="u",over=0.10)
    s.walls(-8.2,-3.0,-8.8,-6.0,0,3.0); s.roof_gable(-8.2,-3.0,-8.8,-6.0,3.0,4.1,axis="u",over=0.10)  # garage
    # wrap porch: granite-grey deck/base (stage-9 lightened roof tone =
    # documented random-ashlar granite, no longer near-black), hipped
    # roofs facade + east bay with trimmed overhang, frieze/posts/rail
    s.box(-5.2,5.2,8.0,9.9,0,0.35,mat="roof"); s.box(4.8,6.5,4.6,9.9,0,0.35,mat="roof")
    s.roof_hip(-5.2,5.2,8.0,9.9,3.25,3.95,1.1,over=0.08); s.roof_hip(4.8,6.5,4.6,9.9,3.25,3.95,0.9,over=0.08)
    s.box(-5.2,5.2,9.72,9.92,2.82,3.24,mat="trim"); s.box(6.32,6.52,4.6,9.9,2.82,3.24,mat="trim")
    for u in (-5.0,-2.5,0,2.5,5.0): s.column(u,9.65,0.35,3.25,r=0.11)
    for v in (5.0,7.3,9.65): s.column(6.25,v,0.35,3.25,r=0.11)
    s.brackets(((-5.0,9.8),(5.0,9.8)),3.22,n=9); s.brackets(((6.4,5.0),(6.4,9.65)),3.22,n=5)
    s.rail(((-5.0,9.65),(-3.95,9.65)),0.45,1.25,n=3); s.rail(((-2.45,9.65),(5.0,9.65)),0.45,1.25,n=15)
    s.rail(((6.25,9.65),(6.25,5.0)),0.45,1.25,n=10)
    s.steps(((-4.8,9.9),(4.8,9.9)),( -3.2+4.8)/9.6,w=1.8,top=0.4,n=3)
    s.steps(((6.5,4.6),(6.5,9.9)),0.12,w=1.4,top=0.4,n=3)
    # facade: paired second-floor sash with shutters; bay windows + extra-wide door below porch
    for u in (-3.2,0,3.2):
        s.win(((-4.8,8.0),(4.8,8.0)),(u+4.8)/9.6,1.35,3.9,6.1)
        for du in (-0.98,0.98): s.box(u+du-0.19,u+du+0.19,7.93,8.09,3.9,6.1,mat="accent")
    s.win(((-4.8,8.0),(4.8,8.0)),(-3.2+4.8)/9.6,1.25,0.4,2.95)
    for du in (-0.95,0.95): s.box(-3.2+du-0.18,-3.2+du+0.18,7.93,8.09,0.4,2.95,mat="accent")
    for cu in (0,3.2):
        s.box(cu-0.95,cu+0.95,8.0,8.42,0.7,3.08,mat="wall")
        s.win(((cu-0.95,8.42),(cu+0.95,8.42)),0.5,1.45,0.95,2.9)
    # pedimented facade gable: two windows, wood X between, plain date band, flared base
    for u in (-1.15,1.15):
        s.win(((-4.8,8.0),(4.8,8.0)),(u+4.8)/9.6,0.8,7.0,8.3)
    a,b=s.T(-4.8,8.0),s.T(4.8,8.0)
    s.B.poly(a,b,0.5,1.05,[(-.5,7.05),(-.36,7.05),(.5,8.25),(.36,8.25)],"trim",0.12)
    s.B.poly(a,b,0.5,1.05,[(-.5,8.25),(-.36,8.25),(.5,7.05),(.36,7.05)],"trim",0.12)
    s.box(-0.9,0.9,7.95,8.2,8.42,8.64,mat="trim")  # plain date band, inside pediment
    s.box(-4.7,4.7,7.9,8.22,6.42,6.74,mat="trim")  # pediment base / flared shingle skirt
    # east/west cross-gable pediment windows (sized inside narrowed pediment)
    s.win(((4.8,1.45),(4.8,5.55)),0.5,0.75,7.05,8.15); s.win(((-4.8,5.55),(-4.8,1.45)),0.5,0.75,7.05,8.15)
    # side elevations: paired sash + shutters east, sash west, rear windows
    for v in (1.5,5.0):
        s.win(((4.8,-1.0),(4.8,8.0)),(v+1)/9,1.25,1.0,3.1); s.win(((4.8,-1.0),(4.8,8.0)),(v+1)/9,1.25,3.9,6.1)
        s.win(((-4.8,8.0),(-4.8,-1.0)),(8-v)/9,1.25,1.0,3.1); s.win(((-4.8,8.0),(-4.8,-1.0)),(8-v)/9,1.25,3.9,6.1)
        for dv in (-0.92,0.92): s.box(4.73,4.89,v+dv-0.18,v+dv+0.18,3.9,6.1,mat="accent")
    for u in (-3.0,0.5,3.2):
        s.win(((4.8,-1.0),(-4.8,-1.0)),(4.8-u)/9.6,1.1,1.0,3.1)
        s.win(((4.8,-1.0),(-4.8,-1.0)),(4.8-u)/9.6,1.1,3.9,6.1)
    # SE sunroom: plate-glass corner walls, trim posts, hipped cap
    s.box(4.8,6.15,-1.3,1.7,0.75,3.05,mat="accent"); s.roof_hip(4.8,6.15,-1.3,1.7,3.05,3.58,0.5)
    for v in (-1.2,0.2,1.6): s.column(6.08,v,0.35,3.05,r=0.09)
    s.box(4.8,6.15,-1.3,1.7,0,0.75,mat="wall")
    # ell windows + enclosed north porch (sliding glass)
    for u in (-7.0,-4.2):
        s.win(((-8.6,-6.0),(-2.6,-6.0)),(u+8.6)/6,1.0,1.0,3.0); s.win(((-8.6,-6.0),(-2.6,-6.0)),(u+8.6)/6,1.0,3.8,5.5)
        s.win(((-8.6,-1.0),(-2.6,-1.0)),(u+8.6)/6,1.0,3.8,5.5)
    s.box(-8.3,-5.0,-1.0,0.15,0.55,2.9,mat="accent"); s.box(-8.45,-4.85,-1.05,0.3,2.9,3.12,mat="roof")
    for u in (-8.2,-6.65,-5.1): s.column(u,0.08,0.35,2.9,r=0.09)
    s.win(((-8.6,-1.0),(-8.6,-6.0)),0.5,1.0,1.0,3.0); s.win(((-8.6,-1.0),(-8.6,-6.0)),0.5,1.0,3.8,5.5)
    # garage closed: two panelled doors south, side windows (no hollow void)
    for u in (-6.9,-4.3):
        s.win(((-8.2,-8.8),(-3.0,-8.8)),(u+8.2)/5.2,1.95,0.15,2.55,mat="trim")
    s.win(((-8.2,-6.0),(-8.2,-8.8)),0.5,0.9,1.2,2.6); s.win(((-3.0,-8.8),(-3.0,-6.0)),0.5,0.9,1.2,2.6)
    # exterior fieldstone chimney east (stage-9): slimmer 1.2->0.95 m
    # shaft against the east wall, top 10.65->10.0 m (0.7 m over the
    # lowered ridge), stepped granite shoulder/plinth, light mortar
    # coursing bands + staggered stone joints on the east face, and a
    # projecting light cap slab with a short flue block -- no smooth slab
    s.box(4.62,5.78,2.92,4.08,0,1.15,mat="accent")       # plinth
    s.chimney(5.15,3.5,0,9.82,w=0.95,mat="accent")
    s.box(4.60,5.70,2.95,4.05,6.45,6.72,mat="roof")      # eave shoulder
    for h in (1.15,2.0,2.85,3.7,4.55,5.4,6.25,7.1,7.95,8.8):
        s.box(4.66,5.64,3.01,3.99,h,h+0.07,mat="trim")    # mortar course
    for i,h in enumerate((1.2,2.05,2.9,3.75,4.6,5.45,7.15,8.0,8.85)):
        for v in ((3.28,3.72) if i%2 else (3.5,)):        # staggered joints
            s.box(5.60,5.65,v-0.035,v+0.035,h,h+0.72,mat="trim")
    s.box(4.58,5.72,2.93,4.07,9.68,9.86,mat="trim")      # cap slab
    s.box(4.88,5.42,3.23,3.77,9.86,10.0,mat="accent")    # flue block
    # white cornice; granite foundation (stage-9 light granite-grey tone)
    s.band(-4.8,4.8,-1.0,8.0,6.3,6.65,mat="trim",off=0.1)
    s.band(-4.8,4.8,-1.0,8.0,0,0.55,mat="roof",off=0.08)
    s.band(-8.6,-2.6,-6.0,-1.0,0,0.5,mat="roof",off=0.07)
    s.band(-8.2,-3.0,-8.8,-6.0,0,0.4,mat="roof",off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m/main ridge 9.3m/cross ridge 8.7m/chimney top 10.0m 2.5-story Queen Anne photo; Overture h4.9 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # stage-5: explicit base colours in glTF (wall texture near-white pattern
    # multiplied by WALL factor; trim/accent/roof factors set verbatim)
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=9,
                    texture_from_stage=5,wall_color_from_stage=5)
    p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":TRIM}
    for m in d["materials"]:
        if m["name"] in cols:
            m["pbrMetallicRoughness"]["baseColorFactor"]=cols[m["name"]]+[1]
    p.write_text(json.dumps(d,separators=(",",":")))
    print(REF,res)
if __name__=="__main__":
    main()
