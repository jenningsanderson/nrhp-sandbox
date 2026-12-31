---
nrhp_ref: 81000383
name: Tule Springs Ranch
state: nevada
county: clark
city: Las Vegas
address: 9200 Tule Springs Rd.
gers_id: 9a77cc8e-bc60-44f2-9c66-0f4b12412c8f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.2678381
lat: 36.3205515
eave_height_m: 3.4
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000383
anchor:
  lon: -115.2678381
  lat: 36.3205515
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000ab144b126d15cc05c1e6b4606294240a74297cb21d15cc0c78ca66906294240ad5e8fd321d15cc0ae1056630929424010cd3cb926d15cc043a21a40092942400ab144b126d15cc05c1e6b4606294240
  bbox:
  - -115.2679885
  - 36.320504
  - -115.2676877
  - 36.320599
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 81000383 — Tule Springs Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

Tule Springs Ranch (1940s Goumond guest/working ranch). NPS Text + Photos 1-3 viewed: buildings characteristically concrete masonry block with wood-framed gable roofs, painted adobe-like texture, vertical masonry courses over windows, tin-roofed faceted cupolas with louvered openings, wood gable insets, outlooker beams; guest house photo shows long block, deep porch on round columns, low gable roof. Complex has many buildings; modelled ONLY the matched footprint building (27x11 m long ranch block), other ranch buildings not modelled.

## Match decision

ACCEPT top: score 64.2, 5.8 m, polygon-overlap 1.00, 270.5 m2, margin 34.2 over next. Complex flag: identity of this specific ranch building within complex unverified beyond footprint/point convergence.
Anchor = footprint ring vertex-mean (-115.2678381, 36.3205515),
never the NRHP point [-115.26792150150007, 36.3206480604655]. Footprint 270.5 m2,
dist 5.8 m, score 64.2, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.4 m, total 6.0 m. Eave 3.4 m, gable ridge 5.0 m, cupola 6.0 m (stage-5); Overture height 3.81 m consistent with eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): front porch opened (solid porch front removed) as a deep porch on larger round columns with porch beam, raised faceted cupola with louver openings on four faces (total height now 6.0 m), outlooker beams at both eaves, masonry course bands, and wood gable insets. Complex-partial label retained: only the matched ranch building is modelled and its identity within the complex is unverified. Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 81000383 Tule Springs Ranch

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Only one ranch building modelled in complex and its identity is unverified; deep porch/round columns, faceted cupola and outlooker beams simplified.
footprintProblem: one-of-several

## Assessment
Long concrete-block gable ranch block 27x11 m, cupola and porch intent match guest-house description; polygon overlap 1.00.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Verify which ranch building footprint is, detail porch columns/cupola louvers/outlookers; label complex-partial.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: front porch opened (solid porch front removed) as a deep porch on larger round columns with porch beam, raised faceted cupola with louver openings on four faces (total height now 6.0 m), outlooker beams at both eaves, masonry course bands, and wood gable insets. Complex-partial label retained: only the matched ranch building is modelled and its identity within the complex is unverified.

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3/3/3.5/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Only one ranch building modelled and its identity within the complex is unverified; faceted cupola reads tiny and porch depth/columns are simplified.
footprintProblem: one-of-several

Assessment: Open deep porch, outlookers, course bands and gable insets improve features; footprint/massing unchanged.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
