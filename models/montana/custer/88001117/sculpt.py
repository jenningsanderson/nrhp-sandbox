#!/usr/bin/env python3
"""MANUAL bespoke model: Olive Hotel (88001117), Miles City.
Built by hand from nomination Section 7 + Photos PDF pp.1,3,5,7,9
(viewed; even pages captions), NOT the generic generator.
Text: 1898-99 3-story soft-red-brick original, enlarged 1908: new
front (south/Main) section with recessed corner entry, 3-story rear
addition, major east addition; final U-shaped building, courtyard
from alley (north), wooden water tank above courtyard opening.
Original: brownstone lintels, 3-course header relieving arches over
2nd-story 1/1 double-hung, 3rd windows continuous brownstone sill
over dentilated belt, brick-voussoir arches, linked-chain corbelled
brick frieze at cornice. 1908 front/east/north: pressed Hebron brick
light yellow/brown/olive; front 1/1 windows flanking large fixed
windows with transoms on 2nd, paired on 3rd; light-yellow belt at
3rd sill, dentilated frieze under bracketed pressed-metal cornice;
street level 3 commercial spaces, 2 entrances, plate glass; main
entrance recessed corner porch, modified Doric columns, oak double
doors w/ leaded glass, sidelights/transom; lobby round-headed arched
windows. 1970s: exterior sign, mansard-type canopy, boxed porch
brackets, enclosed street windows, gable overdoor, shortened side
porch on N 5th. Garages across alley are separate contributing
resources, not in this footprint/model.
Photos: p.1 ca.1915 + p.5 Jan 1988 looking NE at south+west: south
front 7 upper bays, paired 2nd / single-paired 3rd, bracket cornice,
ground storefronts + mansard canopy over corner porch (1988), west
side arched lobby windows + fire escape; p.7 looking E at west
elevation: long west wing, dining canopy at north end, recessed
side porch, arched windows at south end; p.3/p.9 garages (excluded).
Footprint local axes: u = ENE along Main/south front (23 deg),
v = NNW. South front v=-12.6 u-12.6..17.0; west u~-11..-12.7 step
at v=1.5, north end v=20.3; courtyard notch u-0.2..16.7 v3.7..20.4
open north; east wing u=16.9. Overture height 9.8m kept as cornice.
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

REF, GERS = "88001117", "a0c740d2-3723-410d-9f59-0dc1e5181cf9"
EAVE, TOTAL = 9.8, 12.9
NOTE = ("Manual model from nomination Section 7 + photos pp.1,3,5,7,9; "
        "Overture height 9.8m kept as bracketed cornice, wooden water "
        "tank above courtyard to 12.9m by text (not visible in photos, "
        "flagged); U-plan courtyard open north, garages excluded.")
REVIEW = {
 "iterations": 2, "photoPagesViewed": [1,2,3,4,5,6,7,8,9,10],
 "photoPagesZoomed": [1,5,7],
 "renders": [f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-west.png",
             f"public/data/nrhp-enrich/manual-review/{REF}-render2-court.png"],
 "evidenceQuotes": [
  "hotel was built between 1898-1899, and enlarged in 1908 with a new front section, including a recessed entry",
  "soft red brick was used in the construction of the 1890's, three-story portion",
  "Window lintels are brownstone and three-course, header brick relieving arches are present above the second story, one-over-one, double hung windows",
  "third floor windows share a continuous brownstone sill set above a dentilated belt course",
  "linked chain frieze of corbelled brick encircles the original portion of the building at the cornice level",
  "front, east, and north portions of the hotel were constructed in 1908 of pressed Hebron brick of light yellow, brown and olive green tints",
  "final composition is a U-shaped building with an courtyard accessed from the alley",
  "wooden water tank, no longer in use, is perched above the building over the opening to the courtyard",
  "Windows are again one-over-one, double hung units, flanking large fixed windows with transoms above on the second story, and set in pairs on the third",
  "dentilated frieze beneath the bracketed, pressed metal cornice",
  "street level of the front facade is divided into three commercial spaces with two separate entrances and large, plate glass windows",
  "main entrance to the hotel is set within a recessed corner porch supported by modified Doric columns",
  "exterior sign, mansard-type canopy, and boxed porch brackets also date from the 1970's"],
 "gaps": [
  "Water tank: text says perched above courtyard opening but it is not visible in pp.1/5/7; modeled low over courtyard north edge, height inferred, flagged.",
  "Two brick tones (soft red original west/rear vs Hebron buff front/east) collapsed to one wall material; belt/frieze/cornice carry the distinction. No photo textures, sign lettering omitted (plain sign panel).",
  "Courtyard/east/north fenestration inferred from text patterns (no photo of courtyard); garages across alley excluded as separate resources not in footprint."]}

TH = math.radians(23); U = (math.cos(TH), math.sin(TH)); V = (-math.sin(TH), math.cos(TH))
def T(u, v): return [u*U[0]+v*V[0], u*U[1]+v*V[1]]
# polygon in local coords (from footprint, rounded)
POLY = [(-0.4,20.44),(-11.27,20.24),(-11.02,1.47),(-12.76,1.46),(-12.57,-12.78),
        (16.96,-12.53),(16.94,-10.88),(16.74,3.74),(-0.17,3.60)]
CENT = (2.0, 3.0)

def seg(B, u0, v0, u1, v1):
    return T(u0,v0), T(u1,v1), T(*CENT)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts)
    # massing: walls round U polygon, flat roof slabs per wing
    for i in range(len(POLY)):
        u0,v0 = POLY[i]; u1,v1 = POLY[(i+1)%len(POLY)]
        a,b,ref = seg(B,u0,v0,u1,v1)
        B.wall(a,b,EAVE,"wall",0.0,0.0,ref)
        B.strip(a,b,0.0,0.55,"trim",0.06,ref)          # concrete foundation
        B.strip(a,b,EAVE-0.95,EAVE-0.55,"wall",0.14,ref)  # frieze band
        B.dentils(a,b,EAVE-0.55,ref,spacing=0.5)
        B.strip(a,b,EAVE-0.30,EAVE,"trim",0.24,ref)    # bracketed cornice cap
        B.strip(a,b,6.55,6.78,"trim",0.10,ref)         # 3rd sill belt
    # roofs: south wing, west wing, east strip
    for (u0,u1,v0,v1) in [(-12.5,16.9,-12.5,3.6),(-11.2,-0.3,3.6,20.3),(13.5,16.9,3.6,3.75)]:
        c=[T(u0,v0),T(u1,v0),T(u1,v1),T(u0,v1)]
        B.g.quad("roof",P(c[0],EAVE-0.12),P(c[3],EAVE-0.12),P(c[2],EAVE-0.12),P(c[1],EAVE-0.12),u=6,v=4)
    # water tank over courtyard opening (north edge of south wing)
    c=T(8.0,4.6)
    for du,dv in [(-1.3,-1.3),(1.3,-1.3),(-1.3,1.3),(1.3,1.3)]:
        p=T(8.0+du,4.6+dv); B.column(p,0.09,EAVE-0.1,10.55,"accent",seg=6)
    B.g.cylinder("trim",[c[0],10.55,-c[1]],1.85,1.85,segments=14)
    B.g.cone("accent",[c[0],12.4,-c[1]],2.0,0.5,segments=14)

    # ---- south front (v=-12.6): 7 bays, paired 2nd, paired 3rd
    a,b,ref = seg(B,-12.57,-12.78,16.96,-12.53)
    L=29.5
    for u in (-9.5,-5.5,-1.5,2.5,6.5,10.5,14.5):
        t=(u+12.57)/L
        B.window(a,b,t,1.9,4.35,6.35,"accent",trim=True,mullions=1,transom=True,ref=ref)
        B.window(a,b,t,1.35,7.05,8.75,"accent",trim=True,mullions=1,ref=ref)
    # ground: 3 commercial spaces east, corner porch west, canopy
    for u in (4.5,9.0,13.5):
        t=(u+12.57)/L
        B.rect(a,b,t,3.6,0.35,3.35,"accent",0.08,ref)
        for du in (-1.2,0,1.2):
            B.rect(a,b,(u+du+12.57)/L,0.16,0.35,3.35,"trim",0.12,ref)
        B.rect(a,b,t,3.6,2.75,3.35,"trim",0.10,ref)  # transom band
    B.door(a,b,(0.5+12.57)/L,w=1.5,h0=0.15,h1=2.9,mat="accent",ref=ref,transom_h=0.5)
    # recessed corner porch: arched lobby openings + Doric columns + mansard canopy
    for u in (-10.5,-7.5,-4.5):
        B.arch(a,b,(u+12.57)/L,2.0,0.5,3.55,"accent",trim=True,ref=ref)
    # canopy slab (mansard-type, 1970s) along SW front
    c=[T(-12.6,-14.3),T(1.5,-14.3),T(1.5,-12.6),T(-12.6,-12.6)]
    B.g.quad("accent",P(c[0],3.55),P(c[1],3.55),P(c[2],4.15),P(c[3],4.15),u=5,v=1)
    c2=[T(-12.6,-14.3),T(1.5,-14.3)]
    aa,bb,rr = seg(B,-12.6,-14.3,1.5,-14.3)
    B.strip(aa,bb,3.15,3.58,"trim",0.03,rr)
    for u in (-11.5,-8.5,-5.5,-2.5,0.5):
        p=T(u,-14.05); B.column(p,0.14,0.15,3.2,"trim",seg=10)
    # vertical sign panel at corner (lettering omitted)
    p=T(-12.9,-13.4)
    B.g.box("accent",[p[0],6.0,-p[1]],[0.18,2.6,0.8],yaw=-TH)

    # ---- west elevation: south segment (arched lobby) + north wing
    a,b,ref = seg(B,-12.76,1.46,-12.57,-12.78)  # v 1.5 -> -12.8
    for v in (-9.5,-5.5,-1.5):
        t=(1.46-v)/14.24
        B.arch(a,b,t,1.7,0.55,3.5,"accent",trim=True,ref=ref)
        B.window(a,b,t,1.5,4.4,6.3,"accent",trim=True,mullions=1,ref=ref)
        B.window(a,b,t,1.15,7.05,8.7,"accent",trim=True,mullions=0,ref=ref)
    # fire escape on west-south (photo p.5)
    for h in (4.15,6.85):
        cc=[T(-13.75,-7.2),T(-12.7,-7.2),T(-12.7,-3.8),T(-13.75,-3.8)]
        B.g.quad("accent",P(cc[0],h),P(cc[1],h),P(cc[2],h),P(cc[3],h))
        aa,bb,rr=seg(B,-13.75,-7.2,-13.75,-3.8)
        B.strip(aa,bb,h+0.9,h+1.0,"accent",0.02,rr)
    a,b,ref = seg(B,-11.27,20.24,-11.02,1.47)  # north wing west, v20->1.5
    for v in (17.5,13.5,9.5,5.5):
        t=(20.24-v)/18.77
        B.window(a,b,t,1.5,4.4,6.3,"accent",trim=True,mullions=1,ref=ref)
        B.window(a,b,t,1.15,7.05,8.7,"accent",trim=True,mullions=0,ref=ref)
        B.window(a,b,t,1.3,0.8,2.9,"accent",trim=True,mullions=1,ref=ref)
    # dining canopy + side porch on west (p.7)
    cc=[T(-13.6,16.5),T(-11.1,16.5),T(-11.1,11.5),T(-13.6,11.5)]
    B.g.quad("roof",P(cc[0],2.85),P(cc[1],3.65),P(cc[2],3.65),P(cc[3],2.85))
    B.door(a,b,(20.24-7.5)/18.77,w=1.3,h0=0.15,h1=2.8,mat="accent",ref=ref,transom_h=0.4)
    for v in (6.2,8.8):
        p=T(-12.35,v); B.column(p,0.13,0.15,3.15,"trim",seg=10)
    cc=[T(-12.9,9.4),T(-11.0,9.4),T(-11.0,5.6),T(-12.9,5.6)]
    B.g.quad("roof",P(cc[0],3.15),P(cc[1],3.15),P(cc[2],3.15),P(cc[3],3.15))

    # ---- north end, east wing, courtyard walls (inferred rhythm)
    a,b,ref = seg(B,-0.4,20.44,-11.27,20.24)
    for t in (0.25,0.5,0.75):
        B.window(a,b,t,1.4,4.4,6.3,"accent",trim=True,mullions=1,ref=ref)
        B.window(a,b,t,1.1,7.05,8.7,"accent",trim=True,mullions=0,ref=ref)
        B.window(a,b,t,1.2,0.8,2.9,"accent",trim=True,mullions=1,ref=ref)
    a,b,ref = seg(B,16.94,-10.88,16.74,3.74)  # east
    for t in (0.18,0.42,0.66,0.88):
        B.window(a,b,t,1.5,4.4,6.3,"accent",trim=True,mullions=1,ref=ref)
        B.window(a,b,t,1.15,7.05,8.7,"accent",trim=True,mullions=0,ref=ref)
        B.window(a,b,t,1.3,0.8,2.9,"accent",trim=True,mullions=1,ref=ref)
    a,b,ref = seg(B,16.74,3.74,-0.17,3.60)  # courtyard south wall (faces north)
    for t in (0.15,0.35,0.55,0.75,0.92):
        B.window(a,b,t,1.4,4.4,6.3,"accent",trim=True,mullions=1,ref=ref)
        B.window(a,b,t,1.1,7.05,8.7,"accent",trim=True,mullions=0,ref=ref)
        B.window(a,b,t,1.2,0.8,2.9,"accent",trim=True,mullions=1,ref=ref)
    a,b,ref = seg(B,-0.17,3.60,-0.4,20.44)  # courtyard west wall (faces east)
    for t in (0.2,0.45,0.7,0.9):
        B.window(a,b,t,1.4,4.4,6.3,"accent",trim=True,mullions=1,ref=ref)
        B.window(a,b,t,1.1,7.05,8.7,"accent",trim=True,mullions=0,ref=ref)
    return B

def main():
    result = write_model(REF, "Olive Hotel", GERS, build(),
                         [0.74,0.54,0.40,1], [0.36,0.34,0.32,1],
                         [0.15,0.19,0.23,1], EAVE, TOTAL, NOTE, texture="brick")
    out = {"ref": REF, "name": "Olive Hotel", "manual": True,
           "method": "manual-bespoke", "script": f"models/montana/custer/88001117/sculpt.py",
           "model": f"public/models/montana/{REF}.gltf",
           "bytes": result["bytes"], "triangles": result["triangles"],
           "eaveHeightM": EAVE, "totalHeightM": TOTAL, "heightNote": NOTE,
           "iterations": REVIEW["iterations"], "gaps": REVIEW["gaps"],
           "materials": {
               "nrhpAssetUrl": f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}",
               "textPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf",
               "photosPdfUrl": f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf",
               "textCache": f".cache-nrhp-text/{REF}.txt (Section 7 read; cache-first, no NPS fetch)",
               "photosCache": f".cache-nrhp-photos/{REF}.pdf",
               "photoPagesViewed": REVIEW["photoPagesViewed"],
               "photoPagesZoomed": REVIEW["photoPagesZoomed"],
               "evidenceQuotes": REVIEW["evidenceQuotes"],
               "gersId": GERS,
               "review": f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md",
               "reviewRenders": REVIEW["renders"],
               "script": f"models/montana/custer/88001117/sculpt.py"},
           "provenanceNote": "Manual bespoke model from NRHP Section 7 + Photos PDF viewed, render-vs-photo loop; Overture footprint/GERS roots it. No generic generator, no photo textures. Coordinator merges manifest/by-GERS; no push."}
    (ROOT / f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out, indent=1))
    print(REF, result["bytes"], result["triangles"])

if __name__ == "__main__":
    main()
