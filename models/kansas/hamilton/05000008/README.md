---
nrhp_ref: 05000008
name: Northup Theater
state: kansas
county: hamilton
city: Syracuse
address: 116 N. Main St.
gers_id: 4e66a38d-88a9-471f-ba1f-669a98dcc040
overture_version: 1
status: finished
held_reason: null
lon: -101.752566125
lat: 37.983782525
eave_height_m: 8.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000008.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000008.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000008
sculpt: sculpt.py
anchor:
  lon: -101.752566125
  lat: 37.983782525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000007e4b78d2b7059c045e746a2e1fd42409e3cd11a287059c0f24410e7e1fd42407625b847257059c007dad3c4f1fd42408274b169257059c047ff70fcf5fd42406e2b627d287059c08d919158f7fd42400124e4cd2b7059c034322317f7fd4240125553ed2e7059c0e3c62de6e7fd4240898851c62e7059c02d712e0fe3fd424007e4b78d2b7059c045e746a2e1fd4240
  bbox:
  - -101.7528642
  - 37.9834483
  - -101.7522754
  - 37.9841109
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 80b655de-7ee1-4fe1-b6f0-89ac61886bfc
  judge_agent: 070a3a21-6d33-4451-ae3c-0c96046edb16
  fix_agent: 76c236b9-0b45-455f-90d6-1c51a6a038bd
  rejudge_agent: eaa83a2a-5d5a-4113-9574-86edc5d6f978
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000008 — Northup Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (fix round, = candidate).
Status held: judged HELD; fix round stage-5 awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos viewed (east facade, rear/side). Northrup Theater: two-and-a-half-story masonry two-part commercial block, 50 ft wide, extends depth of block sidewalk (east) to alley (west), brick/hollow clay tile on concrete, steel trusses, barrel/bow-truss roof hidden by stepped parapet with terra-cotta coping. Textured blond brick east facade six bays, six symmetrically arranged rectangular second-story windows (2/2, 1948) with terra-cotta swag lintels, soldier-brick course, long rectangular parapet panel with floral medallions/cartouches/scrolls. Ground floor asymmetrical (1948): two storefronts flanking offset recessed entrance, curvilinear glass-block ticket booth, north storefront full-height windows+glass door, south storefront windows over brick bulkhead. Large polygonal metal marquee with Native American patterning (brown/orange/yellow/turquoise), vertical perpendicular blade sign "Northrup" brown/orange/white. Party walls north/south; west rear brick wall single metal door near SW corner.

## Match decision

Chosen GERS score 36.8, dist 3.2 m, area 2825.2 m2 - but bbox 51.7x73.2 m trapezoid is a MERGED Microsoft-ML blob of the Main Street block extending ~73 m south over neighbouring storefronts (theater is 15.2 m wide). Next candidate 8279 m2 east is worse. No separate theater footprint; identity of containing footprint confident (point 3.2 m from north edge, address convergence), footprint fit held/merged. Model at north end of footprint, documented width.
Chosen GERS `4e66a38d-88a9-471f-ba1f-669a98dcc040` v1, score 36.8, dist 3.2 m,
area 2825.2 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-101.752566125, 37.983782525), never the NRHP point
(-101.75260754799996, 37.98413466400007).

## Model / stages / palette / heights

Offset within merged footprint frame (u=east/v=north, anchor=merged ring vertex-mean): theater u[-26,12] v[21,36.2] (38 m deep x 15.2 m/50 ft wide), east facade u=12, stepped parapet east, barrel roof approximated by shallow gable behind parapet. Stage1 massing+parapet steps; stage2 six upper windows, storefronts, recessed entrance, ticket booth; stage3 marquee, vertical blade sign (lettering not modelled), terra-cotta bands/medallions, rear door. Eave 8.6/total 10.6 m photo proportion.

1. Massing: footprint-rooted block/roof per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/signage/steps as documented; lettering not modelled.

Gaps/inference are flagged in held_reason and above; unseen elevations follow the
documented rhythm. Mapillary: checked only where NPS evidence was insufficient
(see Evidence); no Mapillary imagery used in this model.

## Fix round (stage 5)

Theatre shifted +13 m east within the merged footprint: Main Street facade, marquee and blade sign now at u=25 on the footprint east edge, keeping 50 ft width and north-end placement (u[-13,25] v[21,36.2]). Roof lowered to a shallow rise (9.1 m) hidden behind the stepped parapet instead of a visible gable. Storefronts restored to documented form: south two windows over brick bulkhead + door, north two full-height windows + glass door; ticket booth centred on the recessed entrance. Merged-footprint flag stands.
Regression check vs stage-3: no complexity added without evidence; changes above only.

## Judge reviews

# Judge — 05000008 Northup Theater (independent judge, did not sculpt)

Evidence viewed: nomination Text extract (Section 7; name spelled "Northrup"
there) and Photos contact sheet in cache-ks1-0 (east facade, street views,
rear/side), candidate.gltf render, README/sculpt.py. Wall colour in the render
is the renderer's default for the textured wall material; materials judged
from palette/texture code. Placement checked numerically against the NRHP
point and footprint outline.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.0/3.5/3.5/3.5/2.0 = 3.10
Verdict: HELD
Largest discrepancy: the east (Main Street) facade is modelled at u=12 m, roughly 13 m west of the merged footprint's east edge (u approx. 25 m at that latitude), so the theater front, marquee and blade sign sit recessed inside the block instead of on the sidewalk
footprintProblem: merged

## Critique

- Massing/roof (3.0): documented 50 ft (15.2 m) width and stepped east parapet
  are present, and the parapet stepping reads in the render. But the barrel/
  bow-truss roof that the parapet is documented to hide is approximated by a
  gable roof (peak 9.8 m) visible above the parapet from the sides/rear,
  where the photos show plain party/rear walls under a hidden arched roof.
  Depth (38 m) is a guess inside the merged blob.
- Openings/bays (3.5): six symmetrically arranged second-story windows match
  the six-bay facade. Ground floor is simplified against Section 7: the north
  storefront should have two full-height windows + glass door and the south
  two windows over a brick bulkhead + door; the model has one window + door
  each side, and the recessed entrance is centred rather than offset. Rear
  metal door near the SW corner is present.
- Features (3.5): marquee, vertical blade sign, curvilinear ticket-booth
  cylinder, parapet panel, medallions and soldier-brick/terra-cotta band are
  all present — the right feature set. Deductions: marquee is a plain box, not
  polygonal, with no Native American patterning; blade sign has no lettering;
  ticket booth sits south of the entrance centre; swag lintels, cartouches
  and scrolls are generic blocks.
- Materials/color (3.5): textured blond brick with terra-cotta trim and the
  brown/orange marquee/sign accent match the documented palette in kind.
- Footprint fit (2.0): the footprint is a 2,825 m2 merged Microsoft-ML blob of
  the Main Street block extending ~73 m south over neighbours. The model sits
  at its north end at the documented width and the NRHP point (u=-3.6 m,
  v=+38.9 m rel. anchor) falls just north of the modelled north wall, so the
  north-south placement is plausible; but the east facade is ~13 m short of
  the footprint's Main Street edge, which also truncates the documented
  sidewalk-to-alley depth. footprintProblem: merged.

## Regression / detail check

Window regularity: six upper windows regular and symmetric, no overlaps or
irregular-window regression. Silhouette details checked: stepped parapet
present (steps shallower than the bold stepping in Photo #1), blade sign and
marquee present without lettering/pattern, no chimneys/dormers in evidence or
model, gable roof silhouette is the one invented silhouette element. No other
complexity added without evidence.

Fix priority: shift/extend the model east so the facade, marquee and blade
sign sit on the Main Street edge of the merged footprint (u approx. 25 m),
keeping the 15.2 m width and north-end placement; then lower/flatten the roof
behind the parapet and restore the two-window storefronts.

## Re-judge after stage-5 fix (independent, did not sculpt/fix)

Final scores: 3.5/4/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Footprint remains a merged Main Street block blob; facade placement is now corrected to its east edge but depth/outline are not theatre-only.
footprintProblem: merged

Re-judge (independent, did not sculpt/fix): stage-5 render, text/photos cache-ks1-0. Facade/marquee/blade sign shifted to Main Street edge at documented 50 ft width, north-end placement kept; roof lowered behind stepped parapet; south/north storefronts restored to documented two-window forms; ticket booth centred. Footprint 3 for correct placement despite merged outline. Regression/detail: six upper windows regular/symmetric, marquee/blade/ticket-booth silhouette present without faked lettering, no invented chimneys/dormers.
