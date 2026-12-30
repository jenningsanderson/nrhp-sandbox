#!/usr/bin/env python3
"""MANUAL bespoke: Atlantic Hotel (90000652), 519 N Higgins Ave, Missoula.
Read Section 7 + Photos pp.1,3 (captions 2,4).
Evidence: three-story rectangular brick commercial, stepped parapet with
battlements, corner pilasters, dentilated metal cornice, five front bays,
nine side bays, brick foundation; front high-fire brick (pale in photo),
sides/rear low-fire brick (dark); molded metal projecting cornice with
dentilation + pressed-metal frieze, header arches below; 3rd-story 1/1 flat
arch, continuous rusticated sandstone sill; 2nd-story 1/1 with elaborate
raised header belt ornamentation above+between, continuous sill; inset
corbelled panels between 1st/2nd painted white w/ lettering (sign band, no
text modeled); 1st floor flush centered door + flanking display windows
southern two-thirds, single door w/ vertical siding north third (523 entry);
south side battlements separating stepped roof sections, narrow 1/1 windows
3-tier header relief arches + sandstone sills, ground small arched windows
+ two arched doorways, painted hotel sign near front; rear 1-story addition
+ porch on top w/ shed roof on 4x4 posts, rear upper windows like south;
north east half blank w/ large painted sign, west half painted sign + upper
windows. Photo p.3 south elevation: parapet steps down to rear, battlement
blocks at steps/corners, ~8-9 side bays.
Footprint 33.3x9.3m rotated rectangle (front short WNW face, depth ESE)
fits 5 front / 9 side bays; north wall jog + rear addition minor.
Heights: floors 4.2/3.2/3.2, cornice 11.3, battlements 11.9 by photo
proportion vs 9.3m front width; manifest class-default 9.0 too low, flagged.
Local: u depth ESE (plan -23deg, front u=-16.5), v across NNE (67deg,
south v=-4.6, north v=+4.6)."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual'))); sys.path.insert(0, str((_REPO / 'pipeline')))
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'ee1179e2-46b1-4780-b5de-178cc416f9a6','version':1,
  'outline':[[-113.9928344,46.8747679],[-113.9930038,46.8748128],[-113.9930503,46.8747376],[-113.9926469,46.8746209],[-113.9926023,46.8746997],[-113.9928344,46.8747679]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import footprint, plain_texture, P
from manual_common import Builder
ROOT = _REPO
REF, GERS = "90000652", "ee1179e2-46b1-4780-b5de-178cc416f9a6"
EAVE, TOP = 10.6, 11.9
A = math.radians(-23); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
YAW = math.atan2(-EU[1], EU[0])

def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    def seg(u0,v0,u1,v1): return T(u0,v0), T(u1,v1)
    def box(u0,u1,v0,v1,h0,h1,mat="wall"):
        c=T((u0+u1)/2,(v0+v1)/2)
        g.box(mat,[c[0],(h0+h1)/2,-c[1]],[abs(u1-u0),h1-h0,abs(v1-v0)],yaw=YAW)
    ref = T(0,0)
    # main mass in 3 stepped sections (parapet steps down toward rear)
    secs = [(-16.5,-4.0,11.05),(-4.0,7.0,10.65),(7.0,16.5,10.25)]
    for u0,u1,h in secs:
        for a,b in [seg(u0,-4.6,u1,-4.6),seg(u1,-4.6,u1,4.6),seg(u1,4.6,u0,4.6),seg(u0,4.6,u0,-4.6)]:
            B.wall(a,b,0.5,"wall",0,0.02,ref)          # brick foundation
            B.wall(a,b,h,"wall",0.5,0,ref)
        B.roof_slab([T(u0+0.2,-4.4),T(u1-0.2,-4.4),T(u1-0.2,4.4),T(u0+0.2,4.4)],h-0.35)
    # battlements at front corners + each parapet step (both sides) + rear corners
    for u,h in [(-16.5,11.05),(-4.0,10.65),(7.0,10.25),(16.5,10.25)]:
        for v in (-4.6,4.6):
            box(u-0.55,u+0.55,v-0.35,v+0.35,h-0.1,h+0.62,"wall")
            box(u-0.62,u+0.62,v-0.40,v+0.40,h+0.52,h+0.68,"trim")
    box(-17.05,-15.95,-0.8,0.8,11.0,11.75,"wall")      # front centre battlement
    box(-17.18,-15.82,-0.95,0.95,11.65,TOP,"trim")
    # ---- FRONT (u=-16.5): pale high-fire brick overlay, pilasters, cornice
    f = seg(-16.5,-4.6,-16.5,4.6)
    B.wall(f[0],f[1],11.05,"trim",0.5,0.035,ref)       # pale front (photo)
    for t in (0.035,0.965):                            # corner pilasters
        B.pilaster(f[0],f[1],t,0.72,0.5,10.35,"wall",0.17,ref)
    B.strip(f[0],f[1],10.35,10.72,"trim",0.30,ref)     # projecting metal cornice
    B.dentils(f[0],f[1],10.02,ref,spacing=0.38)        # dentilation
    B.strip(f[0],f[1],9.62,10.02,"wall",0.14,ref)      # pressed-metal frieze band
    for i in range(18):                                # frieze pattern blocks
        if i%2==0: B.rect(f[0],f[1],(i+0.5)/18,0.26,9.70,9.94,"accent",0.17,ref)
    bays = [-3.68,-1.84,0.0,1.84,3.68]
    def tf(v): return (v+4.6)/9.2
    # continuous sandstone sills floors 2 and 3
    for h in (4.92,8.12):
        B.strip(f[0],f[1],h,h+0.20,"trim",0.16,ref)
    for v in bays:
        B.window(f[0],f[1],tf(v),1.08,8.32,9.95,ref=ref)          # 3rd 1/1 flat arch
        B.rect(f[0],f[1],tf(v),1.34,9.98,10.18,"wall",0.11,ref)    # header arch band
        B.window(f[0],f[1],tf(v),1.08,5.12,7.55,ref=ref)          # 2nd 1/1
        # elaborate raised header belt: chevron-ish stepped ornament above
        B.rect(f[0],f[1],tf(v),1.45,7.62,7.88,"wall",0.13,ref)
        B.rect(f[0],f[1],tf(v),0.85,7.88,8.10,"wall",0.13,ref)
    for v in (-2.76,-0.92,0.92,2.76):                              # raised belts between windows
        B.rect(f[0],f[1],tf(v),0.34,5.12,7.62,"wall",0.10,ref)
    # inset corbelled sign panels between floors (painted white, no text)
    B.strip(f[0],f[1],4.18,4.92,"trim",0.10,ref)
    B.strip(f[0],f[1],4.50,4.62,"accent",0.13,ref)
    # ground southern two-thirds: display windows + centred door; north door
    B.strip(f[0],f[1],3.62,4.18,"trim",0.12,ref)                   # storefront sign panel
    for v in (-3.55,-0.55):
        B.window(f[0],f[1],tf(v),2.15,0.75,3.45,ref=ref,mullions=2)
    B.door(f[0],f[1],tf(-2.05),w=1.15,h0=0.35,h1=3.05,ref=ref,transom_h=0.42)
    # north third: door with vertical siding surround (523 entry)
    B.rect(f[0],f[1],tf(3.15),2.35,0.35,3.95,"trim",0.07,ref)
    for i in range(9):
        B.rect(f[0],f[1],tf(2.15+i*0.25),0.07,0.35,3.95,"wall",0.10,ref)
    B.door(f[0],f[1],tf(3.15),w=1.05,h0=0.35,h1=3.0,ref=ref,transom_h=0.45)
    B.window(f[0],f[1],tf(1.35),0.95,0.95,3.3,ref=ref)
    # ---- SOUTH side (v=-4.6): nine bays
    s = seg(-16.5,-4.6,16.5,-4.6)
    def ts(u): return (u+16.5)/33.0
    side_u = [-13.8,-10.1,-6.4,-2.7,1.0,4.7,8.4,12.1,15.0]
    for u in side_u:
        for h0,h1 in [(5.15,7.5),(8.35,9.9)]:
            B.arch(s[0],s[1],ts(u),1.02,h0,h1,ref=ref,mullion=True)   # 3-tier header relief approx
            B.rect(s[0],s[1],ts(u),1.15,h1+0.12,h1+0.30,"wall",0.10,ref)
    for u in (-13.8,-6.4,1.0,8.4,15.0):                               # ground small arched windows
        B.arch(s[0],s[1],ts(u),0.9,1.15,3.15,ref=ref,mullion=True)
    for u in (-10.1,-2.7,4.7,12.1):                                   # arched doorways (2 documented + rhythm)
        B.arch(s[0],s[1],ts(u),1.05,0.3,3.3,mat="accent",ref=ref)
    B.rect(s[0],s[1],ts(-15.2),2.2,2.1,3.5,"accent",0.06,ref)         # painted sign panel (no text)
    # parapet caps along south steps
    for u0,u1,h in secs:
        a,b=seg(u0,-4.6,u1,-4.6); B.strip(a,b,h-0.22,h,"trim",0.10,ref)
        a,b=seg(u0,4.6,u1,4.6);  B.strip(a,b,h-0.22,h,"trim",0.10,ref)
    # ---- NORTH side (v=+4.6): west upper windows, painted sign panels, east blank
    n = seg(16.5,4.6,-16.5,4.6)
    def tn(u): return (16.5-u)/33.0
    for u in (-13.8,-10.1,-6.4,-2.7):
        for h0,h1 in [(5.15,7.5),(8.35,9.9)]:
            B.arch(n[0],n[1],tn(u),0.92,h0,h1,ref=ref,mullion=True)
    B.rect(n[0],n[1],tn(-8.2),8.5,1.5,3.9,"trim",0.06,ref)            # west painted sign panel
    B.rect(n[0],n[1],tn(8.5),10.5,2.9,5.9,"accent",0.06,ref)          # east large painted sign panel
    for u in (-13.8,-6.4):
        B.arch(n[0],n[1],tn(u),0.95,0.3,3.2,mat="accent",ref=ref)
    # ---- REAR (u=16.5): upper windows, 1-story addition + shed porch on posts
    r = seg(16.5,4.6,16.5,-4.6)
    def tr(v): return (4.6-v)/9.2
    for v in (-2.9,0.0,2.9):
        for h0,h1 in [(5.15,7.5),(8.35,9.9)]:
            B.arch(r[0],r[1],tr(v),0.95,h0,h1,ref=ref,mullion=True)
    box(16.5,18.3,-3.4,3.4,0,3.35,"wall")                              # rear addition (beyond footprint, flagged)
    B.roof_slab([T(16.5,-3.6),T(18.5,-3.6),T(18.5,3.6),T(16.5,3.6)],3.42)
    a,b=seg(18.3,3.4,18.3,-3.4)
    B.window(a,b,0.5,1.5,1.0,2.7,ref=T(20,0),mullions=2)               # multi-pane casement
    B.door(a,b,0.18,w=1.0,h0=0.25,h1=2.55,ref=T(20,0))
    # porch on addition roof: shed roof on 4x4 posts
    for v in (-3.1,-1.05,1.05,3.1):
        box(17.95,18.15,v-0.1,v+0.1,3.42,6.15,"trim")
    e=[T(16.4,-3.7),T(18.55,-3.7),T(18.55,3.7),T(16.4,3.7)]
    g.quad("roof",P(e[0],6.55),P(e[1],6.55),P(e[2],6.15),P(e[3],6.15),u=3,v=2)
    # chimneys behind front parapet (photo p.1)
    for u,v in [(-14.5,-3.2),(-14.5,3.4),(12.0,0.5)]:
        box(u-0.4,u+0.4,v-0.4,v+0.4,10.2,11.85,"wall")
        box(u-0.52,u+0.52,v-0.52,v+0.52,11.72,11.9,"trim")
    return B

def main():
    B=build(); bm.facade_texture=plain_texture("brick"); bm.OUT=ROOT/"public/models/montana"
    model={"slug":REF,"name":"Atlantic Hotel","nrhpRef":REF,"buildingId":GERS,
      "photoTitle":"","photoCredit":"NRHP nomination Photos PDF","photoPage":"","photoPdfPage":1,
      "wallColor":[0.50,0.33,0.27,1],"roofColor":[0.33,0.31,0.29,1],"accentColor":[0.15,0.18,0.22,1],
      "eaveHeightM":EAVE,"totalHeightM":TOP,
      "heightNote":"Manual bespoke S7+Photos pp.1,3 viewed. 3-story brick, 5 front/9 side bays, dentilated cornice, stepped battlement parapet, pale high-fire front/dark sides, storefront, rear addition+porch. Cornice10.6/battlements11.9 photo proportion (manifest 9.0 low). Footprint 33.3x9.3 fits; rear addition extends 1.8m past rear face. No generator/photo textures/sign text."}
    print(bm.write_gltf(model,B.g,b""))
if __name__=="__main__": main()

# --- county-package candidate tail (Montana redo group D, 2026-12-29) ---
# Legacy bespoke script above writes its final model to a legacy path
# (by-gers/<GERS>/model.gltf, county models-by-gers/<GERS>.gltf, or
# public/models/montana/<REF>.gltf). pipeline.county_package's legacy
# adapter looks for candidate.gltf beside sculpt.py first; without it, it
# either fails or silently packages the alphabetically-first county
# models-by-gers/*.gltf (another building's model -- observed in Madison:
# 86002933 packaged 85003380's geometry). Copy THIS building's freshest
# just-written model to candidate.gltf. Geometry/evidence unchanged;
# stages remain honestly legacy single-stage (builder labels 3/4/5).
def _county_package_candidate():
    import shutil as _sh, time as _time
    from pathlib import Path as _P
    _here = _P(__file__).resolve().parent
    _repo = next(q for q in _here.parents if (q / "pipeline/sculpt_lib.py").exists())
    _cands = [
        _repo / "models/montana/by-gers/ee1179e2-46b1-4780-b5de-178cc416f9a6/model.gltf",
        _here.parent / "models-by-gers/ee1179e2-46b1-4780-b5de-178cc416f9a6.gltf",
        _repo / "public/models/montana/90000652.gltf",
        _here / "model.gltf",
        _here / "90000652.gltf",
        _here / "ee1179e2-46b1-4780-b5de-178cc416f9a6.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 90000652 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 90000652 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
