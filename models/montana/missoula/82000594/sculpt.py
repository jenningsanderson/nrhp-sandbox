#!/usr/bin/env python3
"""MANUAL bespoke model: Palace Hotel (82000594), Missoula.
Built by hand from nomination Section 7 + Photos PDF p.1 (viewed;
p.2 caption: looking southeast, Mar 1981), NOT generic generator.
Text: composite: original 1909 + 1941 annex of equal magnitude,
side-by-side, nearly square overall, zero lot lines, corner of
Broadway and Ryman. Original: five-story masonry, vernacular
commercial with subtle Egyptian flare; vertically three bays, central
bay accenting/rising above side bays, window pattern 3-2-3;
horizontally base (1st, ~14ft, glass + rusticated stone, grand
rusticated Romanesque arch entry, steel channel lintels, large
windows low panel to transom), body (2nd-4th, 2nd transoms, polychrome
brick: red piers, salmon panels, dark ox-blood sills/lintels, common
bond), attic/cornice story (pronounced coursing below 5th windows,
Romanesque arched attic windows vs flat-top 1/1 below, flared
Egyptian dentil cornice projecting beyond flat roof as parapet);
interior lightwells roof-to-1st-floor roof. Annex 1941: six storys,
front three bays 3-4-3, central bay slightly higher, strictly
vertical articulation, vertical window strips infilled between
floors with painted corrugated metal panels, terra cotta thunderbird
at cornice between piers, late art deco/Egyptian; 1st floor flat
fixed awning, plate glass, black glass panels (also on original).
Photo p.1 looking SE: NW corner centre; NE end facade (right) with
paired/triple windows floors 2-4, arched attic groups, flared
cornice, fire escape, ground storefront/awning; NW long facade
(left) original bays then 1941 annex vertical strips receding SW,
rooftop PALACE sign over original.
Footprint local: u=NE (66 deg) 39.2m long, v=NW 17.6m wide rectangle.
Modeled original SW half (u-19.6..0, 5 stories, Ryman/Broadway corner)
+ annex NE half (u0..19.6, 6 stories) side-by-side along u; photo
composition (annex left/east, original Ryman facade right) fixes this. No Overture height
(area-default 5.0m in manifest is wrong for 5/6 stories, flagged):
original parapet 17.4m, annex 18.6m inferred from 14ft base +
floor/photo proportions.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import json, math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_common import Builder, footprint, P
from manual_lib import write_model, ROOT

REF, GERS = "82000594", "4211ad1c-7f83-489f-9f9e-b543e9554337"
EAVE, TOTAL = 17.4, 18.6
NOTE = ("Manual model from nomination Section 7 + photo p.1 looking SE; "
        "footprint 39.2x17.6m split original SW half (5 stories, parapet "
        "17.4m) + 1941 annex NE half (6 stories, 18.6m); no Overture "
        "height (manifest area-default 5.0m rejected, flagged), heights "
        "inferred from 14ft base + photo proportions.")
REVIEW = {
 "iterations": 3, "photoPagesViewed": [1,2], "photoPagesZoomed": [1],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render3.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-se.png"],
 "evidenceQuotes": [
  "composite building with the original structure being erected in 1909 and a later addition of equal magnitude being erected in 1941",
  "original building is a five story masonry structure",
  "vernacular commercial style with a subtle Egyptian flare",
  "three bay format with the central bay being the accenting bay rising above the equal side bays",
  "window pattern which falls within the bays in a three-two-three symmetrical pattern",
  "base is distinguished by its grand scale (approximately 14') and use of glass and rusticated stone",
  "original entrance was pronounced by a grand scale rusticated Romanesque archway",
  "piers that divide the bays being a red tone, the panels in-between favoring the salmon color and the sills and lintels being contrasted in a dark ox-blood color",
  "attic windows Romanesque arched in lieu of the standard flat top 1/1 double hung windows",
  "flared dentil resembling forms used in Egyptian detailing",
  "cornice line projects up beyond the flat roof as a parapet wall",
  "necessary to cut lightwells into the plan",
  "1941 annex is constructed with six storys; front facade divided into three bays, three-four-three window pattern",
  "vertical window strip is infilled between floors and visually tied together by a corrugated metal panel",
  "decorative terra cotta thunderbird design has been used between the vertical piers at the cornice line"],
 "gaps": [
  "Height mismatch flagged: manifest eave 5.0m is area-default, impossible for 5/6 stories; heights inferred (original 17.4m, annex 18.6m), no Overture height.",
  "Footprint is a single 39.2x17.6m rectangle; original/annex split at mid-length inferred from 'equal magnitude, side-by-side' + photo; lightwells are interior/roof only (dark roof wells), not cut through massing.",
  "Polychrome brick (red piers/salmon panels/ox-blood trim) collapsed to one wall + trim; thunderbird and PALACE sign lettering as plain panels/frame, no photo textures. SE/SW elevations inferred."]}

TH = math.radians(66); U=(math.cos(TH),math.sin(TH)); V=(-math.sin(TH),math.cos(TH))
def T(u,v): return [u*U[0]+v*V[0], u*U[1]+v*V[1]]
def seg(u0,v0,u1,v1,cu=0,cv=0): return T(u0,v0),T(u1,v1),T(cu,cv)
ORIG_H, ANNEX_H = 17.4, 18.6
# original floors: base 0-4.27, body windows, attic arched
BODY = [(5.0,7.6),(8.35,10.65),(11.7,14.0)]  # floors 2,3,4

def vol(B,u0,u1,v0,v1,h0,h1,mat="wall",top=True):
    c=[T(u0,v0),T(u1,v0),T(u1,v1),T(u0,v1)]; ref=T((u0+u1)/2,(v0+v1)/2)
    for i in range(4): B.wall(c[i],c[(i+1)%4],h1,mat,h0,0.0,ref)
    if top: B.g.quad(mat,P(c[0],h1),P(c[3],h1),P(c[2],h1),P(c[1],h1),u=5,v=3)

def cornice(B,u0,v0,u1,v1,h,cu,cv):
    a,b,ref=seg(u0,v0,u1,v1,cu,cv)
    B.strip(a,b,h-1.15,h-0.75,"wall",0.16,ref)      # coursing band
    B.dentils(a,b,h-0.72,ref,spacing=0.45)           # flared dentils
    B.strip(a,b,h-0.45,h,"trim",0.30,ref)            # flared cap/parapet

def build():
    pts,_=footprint(GERS); B=Builder(pts)
    # massing
    vol(B,-19.6,0,-8.8,8.8,0,ORIG_H-0.35,"wall",top=False)
    vol(B,0,19.6,-8.8,8.8,0,ANNEX_H-0.35,"wall",top=False)
    # flat roofs + lightwell wells (dark rectangles) + penthouse
    for (u0,u1,h) in [(-19.6,0,ORIG_H-0.4),(0,19.6,ANNEX_H-0.4)]:
        c=[T(u0,-8.6),T(u1,-8.6),T(u1,8.6),T(u0,8.6)]
        B.g.quad("roof",P(c[0],h),P(c[3],h),P(c[2],h),P(c[1],h),u=6,v=4)
    for (u,v) in [(-13,0),(-7,0)]:
        c=[T(u-2.2,v-2.6),T(u+2.2,v-2.6),T(u+2.2,v+2.6),T(u-2.2,v+2.6)]
        B.g.quad("accent",P(c[0],ORIG_H-0.32),P(c[3],ORIG_H-0.32),P(c[2],ORIG_H-0.32),P(c[1],ORIG_H-0.32))
    vol(B,9,14,-3,3,ANNEX_H-0.4,ANNEX_H+0.9,"wall")
    # central bay rises above side bays (original NE end + NW facade centre)
    vol(B,-19.85,-18.9,-2.6,2.6,ORIG_H-0.4,ORIG_H+0.55,"wall")
    # cornices all round both halves
    for (u0,u1,h,cu) in [(-19.6,0,ORIG_H,-9.8),(0,19.6,ANNEX_H,9.8)]:
        cornice(B,u0,8.8,u1,8.8,h,cu,0); cornice(B,u1,-8.8,u0,-8.8,h,cu,0)
        cornice(B,u1,8.8,u1,-8.8,h,cu,0)
    cornice(B,19.6,-8.8,19.6,8.8,ANNEX_H,9.8,0)
    # rooftop sign frame over original (lettering omitted)
    p=T(-15.5,5.5)
    B.g.box("accent",[p[0],ORIG_H+1.7,-p[1]],[4.6,3.0,0.18],yaw=-TH+math.pi/2)
    for du in (-1.8,1.8):
        q=T(-15.5+du,5.5); B.column(q,0.07,ORIG_H-0.4,ORIG_H+0.4,"accent",seg=6)

    # ---- SW end facade (u=-19.6, Ryman): 3-2-3 original front
    a,b,ref=seg(-19.6,-8.8,-19.6,8.8,-9.8,0)
    def te(v): return (v+8.8)/17.6
    groups=[(5.6,3),(0,2),(-5.6,3)]
    for vc,n in groups:
        offs=[-1.55,0,1.55] if n==3 else [-0.95,0.95]
        for dv in offs:
            for i,(h0,h1) in enumerate(BODY):
                B.window(a,b,te(vc+dv),1.15,h0,h1,"accent",trim=True,mullions=0,transom=(i==0),ref=ref)
            B.arch(a,b,te(vc+dv),1.05,14.85,16.55,"accent",trim=True,ref=ref)
        # piers flanking group
        for dv in (-2.55,2.55):
            if abs(vc+dv)<8.6: B.rect(a,b,te(vc+dv),0.55,4.27,16.9,"wall",0.13,ref)
    B.strip(a,b,14.45,14.8,"trim",0.14,ref)  # attic coursing
    # base: rusticated arch entry centre + storefront + awning
    B.arch(a,b,te(0),3.0,0.2,4.05,"accent",trim=True,ref=ref)
    for vc in (5.6,-5.6):
        B.rect(a,b,te(vc),4.6,0.45,3.55,"accent",0.08,ref)
        B.rect(a,b,te(vc),4.6,3.0,3.55,"trim",0.10,ref)
    cc=[T(-19.6,-8.8),T(-21.15,-8.8),T(-21.15,8.8),T(-19.6,8.8)]
    B.g.quad("accent",P(cc[0],4.05),P(cc[1],3.75),P(cc[2],3.75),P(cc[3],4.05))
    # fire escape centre-right (photo)
    for h in (4.85,8.2,11.55,14.7):
        cc=[T(-19.7,-2.2),T(-20.85,-2.2),T(-20.85,1.2),T(-19.7,1.2)]
        B.g.quad("accent",P(cc[0],h),P(cc[1],h),P(cc[2],h),P(cc[3],h))
        aa,bb,rr=seg(-20.85,-2.2,-20.85,1.2,-9.8,0)
        B.strip(aa,bb,h+0.9,h+1.0,"accent",0.02,rr)

    # ---- NW long facade (v=8.8, Broadway): original u-19.6..0 + annex u0..19.6
    a,b,ref=seg(-19.6,8.8,19.6,8.8,0,0)
    def tn(u): return (u+19.6)/39.2
    for uc,n in [(-16.2,3),(-9.8,2),(-3.4,3)]:
        offs=[-1.55,0,1.55] if n==3 else [-0.95,0.95]
        for du in offs:
            for i,(h0,h1) in enumerate(BODY):
                B.window(a,b,tn(uc+du),1.15,h0,h1,"accent",trim=True,mullions=0,transom=(i==0),ref=ref)
            B.arch(a,b,tn(uc+du),1.05,14.85,16.55,"accent",trim=True,ref=ref)
        for du in (-2.7,2.7): B.rect(a,b,tn(uc+du),0.55,4.27,16.9,"wall",0.13,ref)
    B.strip(a,b,14.45,14.8,"trim",0.14,ref)
    # annex vertical strips 3-4-3, 6 floors, corrugated infill panels
    annex_floors=[(4.9,6.9),(7.6,9.6),(10.3,12.3),(13.0,15.0),(15.7,17.7)]
    for uc,n in [(3.3,3),(9.8,4),(16.3,3)]:
        offs=[-1.5,0,1.5] if n==3 else [-2.25,-0.75,0.75,2.25]
        for du in offs:
            B.rect(a,b,tn(uc+du),1.05,4.75,17.85,"trim",0.06,ref)  # corrugated strip
            for h0,h1 in annex_floors:
                B.window(a,b,tn(uc+du),0.9,h0,h1,"accent",trim=False,mullions=0,ref=ref)
        for du in (-3.1,3.1): B.rect(a,b,tn(uc+du),0.6,4.27,18.1,"wall",0.14,ref)
        B.disc(a,b,tn(uc),0.85,17.95,"trim",0.16,ref=ref)  # thunderbird panel (plain)
    # ground NW: storefront, black glass, awning, doors
    B.rect(a,b,0.5,38.6,0.4,3.6,"accent",0.07,ref)
    for u in range(-18,19,4):
        B.rect(a,b,tn(u),0.22,0.4,3.6,"trim",0.11,ref)
    B.door(a,b,tn(-9.8),w=1.8,h0=0.15,h1=3.1,mat="accent",ref=ref,transom_h=0.45)
    B.door(a,b,tn(9.8),w=1.8,h0=0.15,h1=3.1,mat="accent",ref=ref,transom_h=0.45)
    cc=[T(-19.6,10.35),T(19.6,10.35),T(19.6,8.8),T(-19.6,8.8)]
    B.g.quad("accent",P(cc[0],3.75),P(cc[1],3.75),P(cc[2],4.05),P(cc[3],4.05))

    # ---- SE long facade (inferred, plainer) + SW end annex
    a,b,ref=seg(19.6,-8.8,-19.6,-8.8,0,0)
    def ts(u): return (19.6-u)/39.2
    for u in (-16,-12,-8,-4):
        for h0,h1 in BODY:
            B.window(a,b,ts(u),1.5,h0,h1,"accent",trim=True,mullions=1,ref=ref)
        B.arch(a,b,ts(u),1.1,14.85,16.55,"accent",trim=True,ref=ref)
    for u in (3,7,11,15):
        B.rect(a,b,ts(u),1.05,4.75,17.85,"trim",0.06,ref)
        for h0,h1 in annex_floors:
            B.window(a,b,ts(u),0.9,h0,h1,"accent",trim=False,mullions=0,ref=ref)
    B.rect(a,b,0.5,38.6,0.4,3.6,"accent",0.07,ref)
    a,b,ref=seg(19.6,8.8,19.6,-8.8,9.8,0)
    for t in (0.25,0.5,0.75):
        B.rect(a,b,t,1.05,4.75,17.85,"trim",0.06,ref)
        for h0,h1 in annex_floors:
            B.window(a,b,t,0.9,h0,h1,"accent",trim=False,mullions=0,ref=ref)
    B.rect(a,b,0.5,15.5,0.4,3.6,"accent",0.07,ref)
    return B

def main():
    result=write_model(REF,"Palace Hotel",GERS,build(),
                       [0.66,0.42,0.34,1],[0.34,0.33,0.32,1],[0.14,0.17,0.21,1],
                       EAVE,TOTAL,NOTE,texture="brick")
    out={"ref":REF,"name":"Palace Hotel","manual":True,"method":"manual-bespoke",
         "script":f"models/montana/missoula/82000594/sculpt.py","model":f"public/models/montana/{REF}.gltf",
         "bytes":result["bytes"],"triangles":result["triangles"],
         "eaveHeightM":EAVE,"totalHeightM":TOTAL,"heightNote":NOTE,
         "iterations":REVIEW["iterations"],"gaps":REVIEW["gaps"],
         "materials":{"nrhpAssetUrl":f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
           "textPdfUrl":f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
           "photosPdfUrl":f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
           "textCache":f".cache-nrhp-text/{REF}.txt (Section 7 read; cache-first, no NPS fetch)",
           "photosCache":f".cache-nrhp-photos/{REF}.pdf",
           "photoPagesViewed":REVIEW["photoPagesViewed"],"photoPagesZoomed":REVIEW["photoPagesZoomed"],
           "evidenceQuotes":REVIEW["evidenceQuotes"],"gersId":GERS,
           "review":f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
           "reviewRenders":REVIEW["renders"],"script":f"models/montana/missoula/82000594/sculpt.py"},
         "provenanceNote":"Manual bespoke model from NRHP Section 7 + Photos PDF viewed, render-vs-photo loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; no push."}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out,indent=1))
    print(REF,result["bytes"],result["triangles"])

if __name__=="__main__":
    main()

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
        _repo / "models/montana/by-gers/4211ad1c-7f83-489f-9f9e-b543e9554337/model.gltf",
        _here.parent / "models-by-gers/4211ad1c-7f83-489f-9f9e-b543e9554337.gltf",
        _repo / "public/models/montana/82000594.gltf",
        _here / "model.gltf",
        _here / "82000594.gltf",
        _here / "4211ad1c-7f83-489f-9f9e-b543e9554337.gltf",
    ]
    _existing = [p for p in _cands if p.exists() and p.name != "candidate.gltf"]
    if not _existing:
        raise RuntimeError("county-package candidate: 82000594 wrote no model to any known legacy path: "
                           + ", ".join(str(p) for p in _cands))
    _src = max(_existing, key=lambda p: p.stat().st_mtime)
    if _time.time() - _src.stat().st_mtime > 3600:
        raise RuntimeError(f"county-package candidate: 82000594 freshest legacy model is stale "
                           f"({(_time.time()-_src.stat().st_mtime)/60:.0f} min old): {_src}")
    _sh.copyfile(_src, _here / "candidate.gltf")
    print("candidate.gltf <-", _src)
_county_package_candidate()
