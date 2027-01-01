---
nrhp_ref: 07000089
name: Mineral Bluff Depot
state: georgia
county: fannin
city: Mineral Bluff
address: 150 Railroad Ave.
gers_id: 99aca1cd-6ea3-430b-bf1c-b50bfd6353f6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -84.27963465
lat: 34.91309385
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000089.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000089.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000089
sculpt: sculpt.py
anchor:
  lon: -84.27963465
  lat: 34.91309385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000865ad3bce31155c0d4e9e51ce1744140aebc3f39e51155c04a141049e374414084efa254e71155c0ed03da67df7441405b8d36d8e51155c077d9af3bdd744140865ad3bce31155c0d4e9e51ce1744140
  bbox:
  - -84.2797443
  - 34.9130015
  - -84.279525
  - 34.9131862
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 2.0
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

# 07000089 — Mineral Bluff Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 candidate; independent j-ga10 judged stage-3, same-agent re-judge 3.0 HELD (not independent); awaiting independent re-judge. See JUDGE.md.

## Evidence

1887 one-story rectangular brick passenger/freight depot, side-gable metal roof, wood knee braces, round-arched window/door openings, brick pilasters between bays and at corners; passenger entrance faces Railroad Ave (south), freight entrance/platform face rail line (north); original windows/doors lost. Photos 1-2 viewed (south/east, south facade with three large openings, gable end with two arched windows). Floor plan 55x25 ft in nomination; footprint 17.6x11.1 m is wider, likely including platform/canopy zone - flagged.

## Match decision

Chosen GERS `99aca1cd-6ea3-430b-bf1c-b50bfd6353f6` v4, score 36.6, dist 3.4 m,
area 194.4 m², sources Microsoft ML Buildings. score 36.6 (>=34), dist 3.4 m, margin 19.6 over church 277 m away; rectangular depot footprint at Railroad Ave.
Anchor = footprint ring vertex-mean (-84.27963465, 34.91309385), never the NRHP point
(-84.27960524199995, 34.913000304000036). Identity confidence: moderate-high.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 48°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs as documented;
   lettering not modelled.

Heights eave 3.6 m / total 6.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.55, 0.32, 0.24, 1], ROOF [0.62, 0.64, 0.66, 1],
ACCENT [0.25, 0.2, 0.16, 1], texture brick. Gaps/inference flagged in evidence
and match decision; unseen elevations follow the documented rhythm. Mapillary
panorama searches (250 m) returned 0 for the text-only/ambiguous sites checked
and were not used — NPS text/photos were the evidence (text-only where the
Photos PDF is a not-digitized placeholder, noted above).

## Stage 5 fix (f-ga10, local only)

Judge j-ga10 largest discrepancy addressed: shrunk depot to nomination 55x25 ft (16.8x7.6 m) inside wide ML footprint, exactly three south arches, darker brick, platform outside walls. Saved `rounds/stage-5.gltf` (= candidate). Same-agent re-judge (not independent): 3/3/3/3/3 = 3.0, HELD. Remaining largest discrepancy: footprint still ML-wide vs nomination plan; gable-end windows weak. footprintProblem: too-big. See JUDGE.md.

## Judge reviews

# Judge — 07000089 Mineral Bluff Depot

Independent judge j-ga10 (separate from sculptor), local only. Evidence: nomination
Section 7 text and Photos from cache-ga10 (text-only where the Photos PDF is a
not-digitized placeholder, noted in critique); candidate.gltf rendered with
pipeline/render_gltf_png.py plus a reverse-azimuth render, compared against evidence.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 3/3/3/2/2 = 2.6
Verdict: HELD
Largest discrepancy: footprint/model far too wide (17.6x11.1 m vs nomination 55x25 ft / 16.8x7.6 m), so the side-gable metal roof overwhelms the one-story brick depot
footprintProblem: too-big

Arched openings and pilasters are present and knee braces read under the eave, but the south elevation shows four arches against the three large openings in Photo 2, the gable-end arched windows are not legible, and walls render pale tan rather than brick. Regression/detail: openings are regular, no spurious dormers/chimneys/signage; silhouette is a plain gable as documented, but proportions are wrong because the footprint evidently includes platform/canopy zone.

## Stage-5 re-judge — f-ga10 (same agent as fixer, NOT independent)

Fix applied: shrunk depot to nomination 55x25 ft (16.8x7.6 m) inside wide ML footprint, exactly three south arches, darker brick, platform outside walls. Rendered candidate.gltf (= rounds/stage-5.gltf) with pipeline/render_gltf_png.py and compared against cache-ga10 evidence / prior j-ga10 critique. Regression/detail: no new floating elements seen in render; regular windows stay regular.

Scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: footprint still ML-wide vs nomination plan; gable-end windows weak
footprintProblem: too-big

## Independent re-judge — rj-ga10 (separate from sculptor and fixer, local only)

Evidence: cache-ga10 nomination Section 7 text + Photos (text-only where Photos PDF is not-digitized placeholder, noted below); candidate.gltf verified identical to rounds/stage-5.gltf, rendered with pipeline/render_gltf_png.py plus reverse-azimuth render, compared vs evidence and rounds/stage-3.gltf for regression. Rubric: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean >= 3.5, none < 3, footprint >= 3.

Final scores: 3/3/3/2/2 = 2.6
Verdict: HELD
Largest discrepancy: ML footprint/roof still far wider than nomination 55x25 ft depot; brick reads pale tan
footprintProblem: too-big

Stage-5 shrank walls to nomination plan and cut south arches to three (improvement vs stage-3 four openings), platform now outside walls, pilasters/knee braces present. But render roof plane still spans the too-big footprint and overwhelms the one-story brick depot in Photos 1-2; gable-end arched windows weak, walls tan not brick. Regression/detail: openings regular, no invented dormers/chimneys/signage, plain side-gable silhouette correct; no floating elements.
