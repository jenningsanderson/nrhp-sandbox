---
nrhp_ref: '79001756'
name: Tyrrell County Courthouse
state: north-carolina
county: tyrrell
city: Columbia
address: Main and Broad Sts.
gers_id: df1e8969-9415-4424-a6c1-c1f5ab6ac0ed
overture_version: 1
status: finished
held_reason: null
lon: -76.25194315
lat: 35.917562525
eave_height_m: 7.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001756.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001756.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001756
sculpt: sculpt.py
anchor:
  lon: -76.25194315
  lat: 35.917562525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c5ff1d51211053c0eefec23c75f541408aa251cb201053c03895568d6ff54140fcd9345b1e1053c0de49552470f54140383701e11e1053c0fff3ead275f54140c5ff1d51211053c0eefec23c75f54140
  bbox:
  - -76.2520335
  - 35.9174668
  - -76.2518528
  - 35.9176582
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 77ab2823-cb50-4bfe-b96d-a422043dae6e ncA
  judge_agent: dd416701-3708-4e80-8337-67aa9f04ec3c J1 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001756 — Tyrrell County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text/Photos in cache-shared are not-digitized placeholders (76-byte text). Substitute NC HPO/NARA thematic nomination text read via web extract, no photos viewed: 1903 B.F. Smith two-story Italianate/Romanesque brick courthouse, hipped roof, gabled parapeted wall dormers centered on each elevation interrupting dentil/modillion cornice, first-floor segmental-arch windows with decorative brick labels, second-floor tall round-arch 2/2 sash with labels/sills joined by corbeled belt courses, three-bay front with round-arch doors and tinted-glass fanlights/transoms, chimney stacks flanking side frontispieces with corbeled panels, modern one-story flat-roof front porch on paired/grouped classical columns on brick piers. Front taken as north short elevation (+v, Main St) - flagged inference; side bay count inferred.

## Match decision

Chosen GERS `df1e8969-9415-4424-a6c1-c1f5ab6ac0ed` v1, score 52.1, dist 12.9 m,
area 265.2 m², sources OpenStreetMap. score 52.1, dist 12.9m, area 265.2m2, named exactly 'Tyrrell County Courthouse' (name-sim 1.00), margin 32.3 over next (19.8, Wheless & Whelees PLLC, rejected as named law office). Identity strong, not identity_held.
Anchor = footprint ring vertex-mean (-76.25194315, 35.917562525), never the NRHP point (-76.25217598599994, 35.91764070800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at 8.4°), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7 / substitute text.
3. Refinement: cornice/bands, porch/dock/steps, chimneys/flues as documented; ornament simplified.

Eave 7.8m, hip ridge 10.6m inferred from documented two stories + hip roof; no Overture height. Palette wall [0.52, 0.26, 0.2, 1], roof [0.32, 0.33, 0.36, 1], accent [0.16, 0.18, 0.22, 1], texture brick.
Gaps/inference flagged above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — tyrrell/79001756

Scores: 4/3/3.5/3.5/4.5 = 3.7
Verdict: PASS
Largest discrepancy: front orientation (north short elevation) and five-bay sides are inferred, and the centre front arch/door are duplicated/overlapping in openings()
footprintProblem: none

Massing/roof: two-storey block, hipped roof and centred parapeted gable wall-dormers on all four elevations match text; modern flat front porch present. Openings/bays: documented three-bay front approximated, but centre bay gets both loop arch windows and door/taller arch overlaid; side five-bay rhythm invented. Features: belt/cornice bands, porch piers/steps and four chimney stacks flanking side frontispieces; porch columns are single, not paired/grouped, dentils/modillions/labels simplified. Materials/color: red-brown brick palette and dark roof plausible from text, exact roof color unverified. Footprint fit: exact-name match, score 52.1, 265.2m2, strong margin; porch/dormers project slightly beyond footprint as documented features.

Evidence quality: text-only for this judge (README/sculpt.py evidence summary from substitute nomination text; NPS photos not digitized/not viewed, no real photos, no Mapillary). Confidence is therefore capped; unseen elevations, exact colors, heights and some bay counts are inference. Render viewed: render.png via pipeline/render_gltf_png.py (isometric painter render; wall texture not shown, some openings occluded by sorting, so code was checked alongside render).
Judge independence: NC independent judge J1, did not sculpt this model; local only, no GitHub. Sculpt.py/README/index not edited.
Regression/detail check: windows are regular arches with no irregular overlap except centre-front duplication; silhouette dormers are gabled wall dormers (not spires/statues), chimneys prominent and documented in kind, no signage expected, porch roof flat.
