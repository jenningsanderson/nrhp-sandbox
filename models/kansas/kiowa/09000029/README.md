---
nrhp_ref: 09000029
name: S.D. Robinett Building
state: kansas
county: kiowa
city: Greensburg
address: 148 S. Main
gers_id: 4860904d-2056-4123-89fd-19e4fdd2cb7e
overture_version: 1
status: finished
held_reason: null
lon: -99.2924653
lat: 37.60531416
eave_height_m: 7.9
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000029.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000029.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000029
sculpt: sculpt.py
anchor:
  lon: -99.2924653
  lat: 37.60531416
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000ba0ace85b6d258c0fcadf8e17bcd4240773a4668bad258c0a9af9dde7bcd4240e27a6f67bad258c00fdda28279cd42408b72c4b5b5d258c063dbfd8579cd424020329bb6b5d258c0916dcfe27bcd4240ba0ace85b6d258c0fcadf8e17bcd4240
  bbox:
  - -99.2926274
  - 37.6052707
  - -99.2923407
  - 37.6053432
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: ac8b3f7d-c7c1-42bf-a9b3-e732096132aa
  judge_agent: 8e371bab-1940-432c-9ce6-809441cb9e01
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000029 — S.D. Robinett Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized; Mapillary none)

Nomination Text PDF Section 7 read in full. Photos PDF is the 1-page
"not yet digitized" placeholder; Mapillary panorama search within 300 m
returned 0, so this is a text-only sculpt and proportions are inferred.
1915 two-story red-brick commercial building at NE corner of S. Main St.
and E. Florida Ave., full basement, sloping flat asphalt roof behind a
parapet. West (short) front symmetrically composed: central single-leaf
full-glazed aluminum door with full-height single-pane sidelights, large
transom above, fabric-awning frame, flanked by tall narrow storefront
windows with transoms; second floor two pairs of 1/1 double-hung windows;
large cast-stone signboard "S. D. Robinett 1915" centered below a
projecting concrete/cast-stone cornice extending around front and south;
crenelated brick parapet with concrete coping above. South (long)
elevation: boarded storefront west, inset brick-infilled former storefront
panel, blank wall, single-leaf entrance at east end; second story five
window groups each originally a pair of double-hung windows. East rear:
short one-story early-1990s bank vault extension; second story two 2/2
wood windows plus multipane fixed remnant. North party wall: glass-block
second-floor window east of the central brick chimney; three brick
chimneys visible. 2008 tornado damage/boarded openings are not modelled;
the intact historic form is.

## Match decision

Chosen GERS `4860904d-2056-4123-89fd-19e4fdd2cb7e` v1, score 56.4,
dist 3.8 m, area 202.1 m², source OpenStreetMap, Overture name
"S.D. Robinett Building" (name-sim 0.81). Margin 28.2 over the next
candidate (1479.8 m², score 28.2, rejected as oversize neighbour).
25.3×8.0 m rectangle matches the described west short front / south long
side. Identity confidence high; no identity_held flag. Anchor =
footprint ring vertex-mean (-99.2924653, 37.60531416), collinear
north-edge vertex included, never the NRHP point
(-99.292398694, 37.605236686). No duplicate GERS claim in this tranche.

## Model / stages / palette / heights

Frame u east (25.27 m depth), v north (7.97 m width), front at west.
1. Massing: two-story brick block on footprint bounds (long walls in
   bay-length panels), flat asphalt roof inset behind parapet band.
2. Openings/features: west door/sidelights/transoms/storefronts and two
   window pairs; south storefront, infilled panel, east-end door, five
   paired groups; east 2/2 + fixed windows and one-story vault extension;
   north glass-block window.
3. Refinement: cast-stone cornice on front+south, signboard slab
   (lettering not modelled), crenelated parapet on west+south with
   concrete coping, awning frame, three north chimneys, concrete
   foundation band.

Palette: red brick wall, dark asphalt roof, dark glazing accent, pale
cast-stone trim. Heights eave 7.9 m / parapet top 8.7 m inferred from the
two-story retail-plus-office form — nomination gives no height and
Overture has none; flagged as inference. Gaps: no photos, so bay spacing,
awning depth, crenellation rhythm and vault size are inferred; the vault
protrudes 1.6 m east of the footprint, which may already include it
(footprint length 25.3 m vs 74 ft lot depth) — flagged for judge.
Mapillary searched, none found; no imagery used.

## Judge reviews

# Judge — 09000029 S.D. Robinett Building (independent judge, 2026-12-31)

Scores: 4/3/4/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Text-only evidence with inferred heights/bay spacing; south second-story five paired-window groups read as single sparse windows in render, signboard lettering absent, and one-story east vault protrudes 1.6 m beyond footprint which may already include it.
footprintProblem: complex

Evidence: nomination Section 7 text only in cache-ks1-5 (Photos PDF not digitized, Mapillary none) + 09000029-render.png. 1915 two-story red-brick commercial, flat asphalt roof behind parapet, west symmetrical storefront/door/sidelights/transoms, two second-floor window pairs, cast-stone signboard/cornice, crenelated parapet, south five paired groups, east vault, three north chimneys/glass-block window.
Critique: block massing, flat roof/parapet/crenellation, cornice, chimneys and vault all present; code palette red brick/asphalt/cast stone correct (render washes wall colour pale — judged on code). Openings coded per text but pairing/regularity weak in render. Named footprint score 56.4, dist 3.8 m, 25.3x8.0 m matches short west front/long south side; identity high.
Regression/detail check: regular bay intent preserved, chimneys/crenellation silhouette evidence-based, no spurious spire/statue; signboard slab without lettering is honest text-only limit. Passes bar, with vault/footprint and inferred-height caveats recorded.
