---
nrhp_ref: 02000962
name: First Baptist Church
state: north-carolina
county: cherokee
city: Andrews
address: 101 Chestnut St.
gers_id: 824d0e09-ff99-4e68-86ca-1dbc3e27590e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -83.82519902142857
lat: 35.20007198571428
eave_height_m: 7.5
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000962.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000962.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000962
sculpt: sculpt.py
anchor:
  lon: -83.82519902142857
  lat: 35.20007198571428
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000001250e108d2f454c009d341a89c994140e729bc15d3f454c0333e82d19b99414035b39602d2f454c06b49473998994140424de3cdd0f454c0584ee72f999941406654747fd0f454c08890042b9899414036188ff7cff454c0881a3b9798994140c5179238d0f454c01dee7e709999414067bc08aecdf454c093ea96789b994140318fa108cef454c0df5394a69c9941406d4eca49cdf454c0b087403f9d99414055206926cef454c090d8ee1ea09941407ee19524cff454c0debded539f9941409696917acff454c0496ea873a099414011da1775d2f454c09d5ece119e9941401250e108d2f454c009d341a89c994140
  bbox:
  - -83.8253836
  - 35.1999563
  - -83.8250298
  - 35.2002091
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 133097a7-0288-4fa5-a26a-ad4dbf7b8fd7 ncF
  judge_agent: b574e50a-6aa2-4739-944a-6d04b67ccd6c J4 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000962 — First Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1923 Classical Revival brick church (now Valleytown Cultural Arts Center), 101 Chestnut St. NPS Text/Photos PDFs are identical not-digitized placeholders; substitute web/NARA-index extract only, no photos viewed. Portico/pediment, bay rhythm and front orientation are Classical Revival inference, flagged.

## Match decision

Chosen GERS `824d0e09-ff99-4e68-86ca-1dbc3e27590e` v4. score 39.6, dist 0.4m, area 531.6m2, margin 21.8; footprint is complex/merged-looking (15 pts) so main block inset within extents; identity moderate.
Anchor = footprint ring vertex-mean (-83.82519902142857, 35.20007198571428), never the NRHP point [-83.82524390899994, 35.199979136000024].

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.7x31.0 m frame (u at -63.8 deg), roof/massing per evidence.
2. Openings/features: bay rhythm, doors/windows per evidence; unseen elevations follow documented rhythm.
3. Refinement: porch/tower/cupola/chimneys/cornice as documented; ornament simplified.

Eave 7.5m, ridge 10.5m inferred; Overture height 10.04m supports total. Gaps/inference flagged above. Mapillary not used.

## Judge reviews

# Independent judge review — cherokee/02000962

Judge: NC independent judge J4 (did not sculpt this model). Local only; no GitHub.
Method: read SKILL.md judge loop and NC BRIEF judge section, README.md and sculpt.py, rendered candidate.gltf and rounds/stage-1.gltf with pipeline/render_gltf_png.py, and compared against the evidence stated in the README (real NPS text+photos only for hyde/77000110, viewed in cache-ncF; others text-only/substitute extracts, no nomination photos). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: The rectangular 20.7x29.0 m block ignores the complex 15-point, 531.6 m2 footprint shape (its own plan area exceeds the footprint area), while the Classical Revival portico/pediment and bay rhythm are inference from substitute text with no photos.
footprintProblem: wrong-shape

## Critique

Evidence: NPS Text/Photos are not-digitized placeholders; substitute web/NARA-index extract only, no photos. A tall brick gabled church volume and regular arched windows are plausible and height is supported by Overture 10.04 m, but the render reads as a plain warehouse-like block: portico columns/entablature are barely legible on the long front, the pyramid 'pediment' is not a pediment, and no documented entrance/tower/steeple hierarchy is established. Brick palette/texture is the strongest element. Footprint identity is only moderate despite 0.4 m distance because shape was inset rather than followed.

## Regression and detail check

Regression/detail: stage-1 block/roof unchanged in substance; later arched windows are regular and non-overlapping, no regression. Detail pass flags invented portico/pediment, absent signage/cross/steeple evidence, and cornice bands that do not create a Classical Revival front.

Independence: J4 did not sculpt this building and made no sculpt.py edits; this JUDGE.md is the only file written for this ref.
