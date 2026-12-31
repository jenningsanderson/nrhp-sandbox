---
nrhp_ref: 15000009
name: Harrison's Guest House
state: nevada
county: clark
city: Las Vegas
address: 1001 F St.
gers_id: 740bb43b-1abe-4bd7-9334-ab61cb5eed3b
overture_version: 2
status: finished
held_reason: null
lon: -115.1497537625
lat: 36.18207085
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000009
anchor:
  lon: -115.1497537625
  lat: 36.18207085
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d220600894c95cc0a202cc214e17424002bc051294c95cc0bf29ac5450174240ad2aa0f595c95cc00df5053e50174240726e13ee95c95cc019051c9d4e174240dc0429c297c95cc0fc8f4c874e174240fa4be6b397c95cc04b6716574b1742407ec3448394c95cc0df54ff7b4b174240a23d038f94c95cc091c5ec1b4e174240d220600894c95cc0a202cc214e174240
  bbox:
  - -115.1498876
  - 36.1819867
  - -115.1496602
  - 36.182139
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000009 — Harrison's Guest House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

Harrison's Guest House (c.1942, 1001 F St). NPS Text Section 7 read in detail; Photos PDF not digitized, text-only label. 1,716 sq ft, 1.5-story bungalow, mostly rectangular with small north ell, medium-pitch front gable roof boxed/bracketed eaves, stucco over frame (some painted brick), east facade full-width one-story hipped-roof porch on four square stucco posts, picture window flanking entry, blonde brick external chimney south near SE corner, boxed bay south (1985), rear painted-brick additions; contributing 1955 guest house NW, symmetrical stucco, side-gabled salt-box-like roof, centred front-gabled porch, two 1/1 windows flanking entry. Carport (late 1990s, non-historic) not modelled as historic massing.

## Match decision

ACCEPT top: score 90.0, point-in-footprint, 252.1 m2, margin 58.9. Footprint covers main house + ell + guest house; both contributing buildings modelled inside it.
Anchor = footprint ring vertex-mean (-115.1497537625, 36.18207085),
never the NRHP point [-115.14974249299996, 36.182099436000044]. Footprint 252.1 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 6.2 m. Eave 3.6 m, front-gable ridge 6.2 m (1.5 story); Overture height 3.23 m rejected as ML eave-only.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): east porch opened (solid east porch wall removed) as a full-width hipped porch on four square stucco posts with deck/beam, enlarged picture windows, boxed-bay window/cap, pale blonde-brick chimney, and the contributing guest house given a centred front-gabled porch, symmetric shutters and steps (salt-box massing retained). Text-only label retained. Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 15000009 Harrison's Guest House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Text-only: main bungalow + NW guest house present but full-width hipped porch posts, picture window, blonde chimney and guest-house salt-box/porch simplified.
footprintProblem: none

## Assessment
1.5-story front-gable stucco house + ell + contributing guest house inside point-in 252 m2 footprint.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Detail porch/bay/chimney and guest-house symmetry; obtain photos when digitized.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: east porch opened (solid east porch wall removed) as a full-width hipped porch on four square stucco posts with deck/beam, enlarged picture windows, boxed-bay window/cap, pale blonde-brick chimney, and the contributing guest house given a centred front-gabled porch, symmetric shutters and steps (salt-box massing retained). Text-only label retained.

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: Text-only (Photos placeholder): picture-window/boxed-bay and guest-house detail remain simplified and some openings read as sparse X panels.
footprintProblem: none

Assessment: Full-width hipped porch on four posts, blonde chimney, guest-house gabled porch/shutters now read; massing/footprint unchanged, openings regular.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
