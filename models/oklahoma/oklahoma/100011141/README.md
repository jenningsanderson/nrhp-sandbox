---
nrhp_ref: '100011141'
name: Haywood, Dr. William L. and Susie Price, Estate
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 7100 North Sooner Road
gers_id: 038d4750-ddab-40cc-b1ee-3132bd52fc37
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues; stage-5 fix applied, awaiting re-judge; identity_held: larger
  footprint chosen over nearer outbuilding; evidence_held: nomination not digitized'
lon: -97.42325855
lat: 35.54349534
eave_height_m: 9.5
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011141
sculpt: sculpt.py
anchor:
  lon: -97.42325855
  lat: 35.54349534
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000f54c2f31165b58c08555061f94c54140cbcd812f165b58c0a23a675595c54140776dca70175b58c08af8985995c5414095cb9074175b58c08b04094092c54140c4639a44185b58c04a438d4292c54140ac21cc48185b58c0ab2924f48ec54140472e49af175b58c081aa76f28ec54140d0cc38b2175b58c05f5095a58cc541407e4d7bef145b58c0fa145b9c8cc541402b4f20ec145b58c0fe83a33f8fc5414054e23ac6155b58c05182fe428fc54140368474c2155b58c00e87003b92c54140adb4d661165b58c03806ae3c92c54140ef75525f165b58c01915dd1f94c54140f54c2f31165b58c08555061f94c54140
  bbox:
  - -97.4233572
  - 35.5433536
  - -97.423152
  - 35.5436203
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.3, verdict HELD); ships with quality
    noted, iteration continues; stage-5 fix applied, awaiting re-judge; identity_held:
    larger footprint chosen over nearer outbuilding; evidence_held: nomination not
    digitized'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011141 — Haywood, Dr. William L. and Susie Price, Estate

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix applied, awaiting separate re-judge.

## Evidence (substitute web/OHS/GSA evidence; NPS Text and Photos PDFs are not-digitized placeholders)

Substitute evidence: c.1930 Late 19th/Early 20th Century Classical Revival estate house. Portico, roof and bay rhythm inferred from style and footprint. Mapillary not used.

## Match decision

Chosen GERS `038d4750-ddab-40cc-b1ee-3132bd52fc37` v2, corrected-coordinate match, dist 27.2 m, area 344.7 m2, Overture name
null, sources ["Esri Community Maps", "Microsoft ML Buildings"]. Nearest 59.1 m2 footprint is rejected as an outbuilding; the 344.7 m2 footprint 27.2 m away converges in size with the main estate house.
Anchor = footprint ring vertex-mean (-97.42325855, 35.54349534), never the NRHP point
([-97.42351299999996, 35.54379800000004]). Identity/evidence flags: identity_held: larger footprint chosen over nearer outbuilding; evidence_held: nomination not digitized.

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.2 x 15.9 m frame at 89.5 degrees
   (footprint fill 0.63), roof/massing form `haywood` from the evidence above.
2. Openings/features: 7-bay principal rhythm and 2-floor/opening
   organization as documented or explicitly inferred in the evidence note.
3. Refinement: bands/cornices, porch/tower/chimney/signage or other documented
   features for this building; lettering not modelled.

Palette wall [0.82, 0.78, 0.68, 1], roof [0.38, 0.36, 0.34, 1], accent [0.88, 0.86, 0.8, 1], texture `stone`.
Heights eave 9.5 m / total 12.0 m from documented form/story count and
footprint scale. Gaps/inference and unseen elevations are flagged above;
unseen elevations follow the documented rhythm rather than invented detail.

5. Stage-5 fix: stepped footprint massing (4 boxes decomposing the footprint polygon), legible 7-bay east front with larger windows, pedimented portico replacing the pyramid, unverified chimney removed. Still HELD: nomination not digitized and identity_held unresolved — portico/bays remain flagged style inference; awaiting separate re-judge.

## Judge reviews

# Judge — 100011141 Haywood, Dr. William L. and Susie Price, Estate

Independent judge (separate from sculptor), cache-ok7-4. Evidence checked: sculptor README/sculpt.py and candidate render; NPS Text/Photos PDFs in cache are 2.0K not-digitized placeholders, so no nomination Section 7 or photos were available to verify form. Substitute evidence only: c.1930 Classical Revival estate house, portico/roof/bays inferred.

Scores: 2/2/2/2/2 = 2.0
Verdict: HELD
Largest discrepancy: The model is an unverified plain rectangular hip-roof block; the claimed 7-bay Classical Revival front and portico do not read in the render (sparse windows, portico/pyramid not legible on the principal elevation), and no digitized nomination/photo evidence supports the inferred massing, openings, or stone palette.
footprintProblem: complex

Critique: Massing/roof 2 — hip roof plausible for style but rectangular frame (25.2x15.9 m, footprint fill 0.63) smooths the stepped footprint. Openings/bays 2 — regular grid in code, but render shows few, unevenly legible windows rather than a clear 7-bay rhythm. Features 2 — columns/pyramid/chimney are generic inferred Classical Revival, unverified. Materials/color 2 — cream stone/dark roof plausible, not evidenced. Footprint fit 2 — larger 344.7 m2 footprint chosen 27.2 m from point over a nearer 59.1 m2 outbuilding; identity_held remains unresolved.
Regression/detail check: Window regularity is not readable in render; silhouette detail (portico pediment vs pyramid, chimney) is generic and unverified — no signage/statue/spire issue, but complexity is inferred without evidence. Fix needs digitized nomination/photos or Mapillary/street imagery, identity confirmation, and a legible principal elevation.

## Re-judge (stage-5, separate judge)
Evidence/render checked: README stage-5 note, candidate.gltf (= rounds/stage-5.gltf, hash-verified) isometric render, prior JUDGE critique. Wall texture is ignored by the render pipeline, so materials scored from palette/code plus render.
Final scores: 2.5/2.5/2.5/2/2 = 2.3
Verdict: HELD
Largest discrepancy: Stage-5 stepped massing and pedimented portico now read, but the 7-bay Classical Revival front remains sparse/inferred with no digitized nomination or photos, and identity_held (larger footprint over nearer outbuilding) is unresolved.
footprintProblem: complex
Critique: Massing/roof 2.5 — 4-box stepped footprint and portico replace the plain block/pyramid, chimney removed. Openings 2.5 — larger windows, still not a clear 7-bay rhythm in render. Features 2.5 — portico legible but small/generic. Materials 2 — cream stone unverified. Footprint 2 — 344.7 m2 at 27.2 m, identity unresolved.
Regression/detail check: No new unverified complexity beyond the stage-5 fix; window regularity/silhouette checked in render as noted above. HELD retained — below pass bar (mean>=3.5, none<3, footprint>=3) and/or evidence/identity flags unresolved; ship held with honest scores.
