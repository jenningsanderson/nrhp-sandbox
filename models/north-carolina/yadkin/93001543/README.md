---
nrhp_ref: '93001543'
name: Davis Brothers Store
state: north-carolina
county: yadkin
city: East Bend
address: E. Main St. N side, just E of jct. with Flint Hill Rd.
gers_id: b370338f-8fb2-45db-9a33-3805ed15f85c
overture_version: 4
status: finished
held_reason: null
lon: -80.50733845
lat: 36.21684718
eave_height_m: 7.4
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001543.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001543.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001543
  nara_nomination: https://catalog.archives.gov/medialz/electronic-records/rg-079/NPS_NC/93001543.pdf
sculpt: sculpt.py
anchor:
  lon: -80.50733845
  lat: 36.21684718
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f83eb03e792054c0a4ac3a06bf1b4240d4371f8d792054c0d430d7fdbe1b42401bfe8980792054c040016fdcbd1b4240b7cb2324772054c0579f6120be1b42403a652431772054c021866753bf1b424011a15bf9762054c033c34659bf1b4240b7e22c36772054c0ef0390dac41b424057a945e9772054c0fb0d6ec6c41b4240283cb203782054c0239b502dc71b424003d3c496792054c0be310400c71b4240f83eb03e792054c0a4ac3a06bf1b4240
  bbox:
  - -80.5074212
  - 36.2167316
  - -80.5072616
  - 36.2170159
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 8243f029-3be0-44d7-8209-f03ef0cb9e83 S1
  judge_agent: f952a8a4-8230-4f17-b189-5644d676edf5 J1 independent (did not sculpt)
  fix_agent: 1da322f5-dc01-4fd6-93e5-ade96a44e5e4 F1
  rejudge_agent: 2c4c376b-6c3b-4b53-a257-d0d2d8bc8663 RJ1 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001543 — Davis Brothers Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NPS Text/Photos PDFs are not-digitized placeholders (22,151 bytes). Substitute: NARA nomination PDF text read, Section 7. 1913 two-story brick commercial building; south front storefronts/entrances, shed canopy porch on six brick posts, five 2/2 sash second-story front, dentil cornice, west blank, east 1 lower + 4 upper sash and door, rear 4 upper sash, flat/gently sloped asphalt roof, ca.1985 one-story rear frame storeroom. No photos viewed; Mapillary not used.

## Match decision

Chosen GERS score 90.0 point-in-footprint, dist 0.0 m, area 356.5 m2, margin 57.2 over next candidate. Stepped ML footprint includes south porch strip and north-west rear addition; modelled as main block + porch + rear addition, contributing barn behind not modelled.
Anchor = footprint ring vertex-mean (-80.50733845, 36.21684718), never the NRHP point [-80.50736122199999, 36.21688076600003].

## Model / stages / palette / heights

1. Massing: 13.2x19.2 m two-story main block (u 3deg), shed/flat roof, rear one-story addition, porch canopy slab. 2. Openings: documented storefront/door rhythm, five upper front sash, east/rear sash, west blank. 3. Refinement: six brick porch posts, dentil/cornice bands, steps. Palette red-brown brick, dark asphalt roof. Heights inferred (see front matter).

Gaps/inference are flagged in held_reason and above; unseen elevations follow
the documented rhythm. Mapillary not used.

Stage 5 fix (judge J1, 3.5/3/3/3/3 HELD, largest discrepancy storefront):
frame ANG 3->4.0 deg derived from polygon edges and all parts re-rooted on
polygon coordinates (main u-6.15..6.34 v-8.44..10.40, porch u-7.83..5.14,
rear storeroom u-6.15..2.50 v10.40..18.52). South storefront rebuilt as six
regular bays: three large muntined windows with transoms and wood-panelled
bases (two flanking the now genuinely recessed west entrance, one east),
stair door, flush east double-leaf entrance. Canopy is now a shed roof on
the six brick posts with iron railing (gaps at entrances); dentil cornice
front only, invented all-round/mid bands removed; rear storeroom modelled
in pale frame material distinct from brick, rear openings reduced to those
not hidden by it (3 upper, 1 lower). Regression vs stage-3: upper sash
rhythm unchanged/regular, no signage/chimney/dormer added. Awaiting re-judge.

## Judge reviews

# Judge — 93001543 Davis Brothers Store (independent judge J1, NC tranche-3)

Scores: 3.5/3/3/3/3 = 3.1
Verdict: HELD
Largest discrepancy: South storefront composition is wrong — only two large storefront windows modelled, but Section 7 describes large muntined windows flanking the recessed west entrance (two) plus the same large window on the east half (three total), with transoms and wood-panelled bases; the model also makes the west entrance flush, not recessed.
footprintProblem: wrong-shape

Evidence: NPS Text/Photos are not-digitized placeholders; judged against substitute NARA nomination text, Section 7, no photos. Bay counts are documented in detail, so storefront errors are firm; heights, porch depth and colours are inference and penalised as such.

Critique (massing/roof, openings/bays, features, materials/color, footprint fit):
- Massing/roof 3.5: two-story brick block, gently sloped flat roof (front high to rear low, as documented), full-width front canopy porch and one-story rear addition all present. But the canopy is a flat slab, not the documented shed-roofed porch, and at 3.8 m deep it is very deep for a sidewalk canopy; eave 7.4 m/total 7.9 m inferred, no photo check.
- Openings/bays 3: five second-story front 2/2 sash, east 4 upper + 1 lower + door, rear 4 upper, and blank west elevation all match. Front ground floor does not (see largest discrepancy); rear lower floor shows one window where the storeroom should hide the door and two of three windows, and the model leaves all four rear upper windows visible although the storeroom is said to hide one.
- Features 3: six plain brick porch posts correct; dentil cornice reduced to a generic trim band run around all elevations (documented only at the front roofline), plus an invented mid-height band all around. Iron railing on the porch omitted; no signage invented, correctly (none documented).
- Materials/color 3: red-brown brick and dark asphalt roof fit the nomination, but the ca.1985 rear storeroom is documented frame and is modelled in the same brick wall material as the store — a visible identity error at the rear.
- Footprint fit 3: point-in-footprint match (score 90.0) and the stepped footprint is broadly honoured, but the axis-aligned parts are offset from the stepped ML outline: porch extends ~1 m east of the footprint strip, rear addition is ~1.8 m narrower than the footprint's rear block and overhangs west, main west wall sits ~0.5 m outside. Hence wrong-shape despite correct identity.

Regression/detail check: stage-3 adds posts/bands/steps only, no spurious complexity. Upper windows are regular with even rhythm; storefront windows are regular but under-counted (above). Silhouette: flat roof, no chimney/dormer/signage/spire invented — correct; canopy slab edge reads too flat/thick vs a shed roof. Render viewed; colours judged from sculpt.py (render palette washed out).

## Independent re-judge RJ1 (stage-5; did not sculpt/judge/fix)

Final scores: 3.5/4/4/3.5/4.5 = 3.9
Final verdict: PASS
Verdict: PASS
Largest discrepancy: Canopy follows the stepped ML porch strip (u-7.83..5.14) so it protrudes west of the main block and stops short of the east storefront bay, rather than reading as a full-width front canopy; heights/colours remain unverified (no photos).
footprintProblem: none

Critique (massing/openings/features/materials/footprint): Massing 3.5 — two-story brick block, gently sloped roof, shed canopy (no longer a flat slab) and one-story rear addition all present; canopy offset/depth and inferred eave 7.4 m cap the score. Openings 4 — storefront now correct in count and arrangement: three large muntined windows with transoms and panelled bases, two flanking the genuinely recessed west entrance and one on the east half, plus stair and flush east entrances; five upper front sash, east 4+1+door, blank west, and rear reduced to 3 upper + 1 lower not hidden by the storeroom. Features 4 — six brick posts, iron railing with entrance gaps, dentil cornice front only; invented all-round/mid bands removed. Materials 3.5 — red-brown brick and dark asphalt fit Section 7; rear storeroom now pale frame distinct from brick, though its exact colour is inferred. Footprint 4.5 — parts re-rooted on polygon coordinates in the 4.0-degree frame (main, porch strip and rear storeroom extents match the stepped outline); only the ML-strip canopy asymmetry remains.
Regression vs stage-3: no regression — upper sash rhythm unchanged and regular, storefront bays regular at 2.0 m centres, no signage/chimney/dormer/spire invented; added detail (transoms, bases, railing, dentils) is documented, not complexity without evidence. Stage-5 render viewed; colours judged from sculpt.py.
