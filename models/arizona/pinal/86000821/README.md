---
nrhp_ref: '86000821'
name: Casa Grande Union High School and Gymnasium
state: arizona
county: pinal
city: Casa Grande
address: 420 E. Florence Blvd.
gers_id: d2d1ba5b-1bb4-4a47-a15b-af4f42b2cd0e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.74758281
lat: 32.88034322
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000821.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000821.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000821
sculpt: sculpt.py
anchor:
  lon: -111.74758281
  lat: 32.88034322
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000073eab71dbef5bc04481e3d7b4704040411f76f0ddef5bc0210725ccb470404035e785e0ddef5bc0618bdd3eab7040401200d2eddbef5bc031074147ab704040bf0177eadbef5bc0f1c1c650a970404004c765dcd4ef5bc00932a770a9704040f8a57eded4ef5bc05bfcb7dcaa704040f93889f7d2ef5bc02c781be5aa704040586fd40ad3ef5bc037cdf1c0b6704040dad1ee46d5ef5bc03dd2e0b6b6704040b757303bd5ef5bc09aab8b80af704040a2027168dbef5bc0d6390664af704040073eab71dbef5bc04481e3d7b4704040
  bbox:
  - -111.7479211
  - 32.8801671
  - -111.7472514
  - 32.8805772
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000821 — Casa Grande Union High School and Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix round (judge scores in JUDGE.md).

## Evidence

Text inventory form + Photos PDF facade/rear viewed: large two-story-with-basement rectangular Spanish Colonial Revival school, red clay tile mansard roof bracketed boxed eaves, stucco, decorative plastered arched entry portal, arched windows, iron balconets, symmetrical wings with projecting entry walls scrolled coping/parapet hoods and large central arched entries, first-floor large ten-light casements with sidelights/transoms, second-floor band arched windows eight-light radiating transoms, band course at sill height, rear adobe gymnasium 116x61ft barrel-vaulted metal roof, seven rectangular rear gym windows.

Text PDF digitization and photo viewing are stated in the evidence above;
cache-az4-2 holds the fetched PDFs, extracted text and rendered pages.
Mapillary not used — NPS inventory form/photos were sufficient for form,
or identity is flagged held where they were not decisive.

## Match decision

Score 34.3 dist 5.7m area 1720.3m2 named Casa Grande City Hall (reuse), margin 14.2 over auditorium footprint 129m away named Old Casa Grande Union High School Auditorium; complex footprint includes later city-hall/gym masses, main school + rear gym modelled inside outline, identity_held complex.

Chosen GERS `d2d1ba5b-1bb4-4a47-a15b-af4f42b2cd0e` v2, score 34.3,
dist 5.7 m, area 1720.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.74758281, 32.88034322), never the NRHP point
(-111.74770648799995, 32.880414700000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted masses on footprint axes (u at 0.6°),
   modelled segment(s) inside the outline where the footprint is merged/complex;
   roof form per evidence, cross-gables kept distinct where documented.
2. Openings/features: doors/windows placed on the modelled wall segments
   named in `sculpt.py` (never bbox), porches attached to their front wall
   with columns/deck/roof legible on the front elevation.
3. Refinement: parapets/bands/pilasters/canopies and only documented
   chimneys/dormers/towers/signage bands; lettering not modelled.

Palette: wall [0.95, 0.91, 0.82, 1] texture `stucco` (documented material,
not generic tan), roof [0.62, 0.27, 0.18, 1], accent [0.2, 0.18, 0.16, 1].
Heights eave 7.6 m / total 10.2 m from stories + photo
proportion. Gaps/inference: unseen elevations follow documented rhythm;
merged/complex/identity uncertainty is flagged in held_reason and match
decision above, not smoothed over.

## Stage 5 fix (az4-2)

Addressed JUDGE.md largest discrepancy: two-tier red-tile mansard with boxed eaves, barrel-vault gym roof in arc strips, curved scrolled wing parapets/portal hood, balconets/band retained. Walls/openings panelized
(1.5m) and large slabs/roofs segmented so openings on modelled walls read
without shard intersections; regression vs stage-3: no undocumented
features added, documented openings/features retained. Verified no-arg
`uv run python sculpt.py` writes candidate.gltf = rounds/stage-5.gltf.
Awaiting re-judge.

## Judge reviews

# Independent judge — 86000821 (az4-2 Pinal)

Judge did not sculpt this model. Evidence: nomination inventory form / Section 7 text and photo in cache-az4-2, render of candidate.gltf, README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: red clay-tile mansard roof with bracketed boxed eaves renders as intersecting hip slabs, and the rear gymnasium's barrel-vaulted metal roof is absent
footprintProblem: complex

## Critique
Long two-storey stucco school mass, arched entry/window openings and projecting wing entries are partly present; tile/stucco palette plausible. Symmetrical wings with scrolled parapet hoods, decorative arched portal, balconets, band course and the 116x61ft gym with seven rear windows do not read. Footprint 1720.3m2 named Casa Grande City Hall (reuse), score 34.3, identity_held complex including later masses.

## Regression / detail check
Stage 3 = candidate. Arched openings help, but roof/gym complexity is wrong-form; window bands lost their regular rhythm.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: red clay-tile mansard with bracketed boxed eaves still renders as a flat red slab; symmetrical wings, scrolled parapet hoods, arched portal and iron balconets absent, though rear gym barrel roof is now present
footprintProblem: complex

### Critique
Long two-storey stucco school, arched openings and barrel-vaulted gym behind now read in kind; tile/stucco palette plausible. Band course, ten-light casements with sidelights/transoms, radiating arched second-floor windows and seven gym windows are not resolved. Footprint 1720.3 m2 named for reuse/City Hall, score 34.3, identity_held complex including later masses, caps footprint fit.

### Regression / detail check
Regression/detail: gym and denser arched windows added with evidence, nothing evidenced deleted vs stage-3. Wall-wide triangulated grid is unevidenced complexity; roof silhouette remains slab, no dormer/chimney/signage expected.
