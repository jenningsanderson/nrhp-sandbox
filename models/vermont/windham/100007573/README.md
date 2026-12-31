---
nrhp_ref: '100007573'
name: Governor Hunt House
state: vermont
county: Windham
city: Vernon
address: 322 Governor Hunt Rd.
gers_id: d2667cd1-0e29-467b-9c98-42977be1bbf8
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; 1764 colonial separated
  at west end with 5-bay front/center door/huge central brick chimney and conference wing as distinct
  lower east mass fixes the 42m barn-like block. Still held: colonial position is inferred within the
  merged footprint, wing is a very long blank low mass, colonial fenestration is sparse, and footprint
  fit cannot pass.'
lon: -72.5153201
lat: 42.77587795
eave_height_m: 6.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007573.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007573.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007573
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; 1764 colonial
    separated at west end with 5-bay front/center door/huge central brick chimney and conference wing
    as distinct lower east mass fixes the 42m barn-like block. Still held: colonial position is inferred
    within the merged footprint, wing is a very long blank low mass, colonial fenestration is sparse,
    and footprint fit cannot pass.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.0
footprint_problem: merged footprint includes house + attached conference wing; modelled as main block
  within merged outline
sculpt: sculpt.py
anchor:
  lon: -72.5153201
  lat: 42.77587795
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000069b812cbf72052c02ed3e58354634540f426d071ff2052c0376046674f634540ef833d37fe2052c0eb5edd674b63454064158090f62052c0b34de08c5063454069b812cbf72052c02ed3e58354634540
  bbox:
  - -72.5155911
  - 42.7757387
  - -72.5150491
  - 42.7760167
publishable: false
---

# 100007573 — Governor Hunt House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Governor Hunt House 1764: center-chimney colonial, post-and-beam, 2 stories+attic, paneled rooms, huge central brick chimney, attached conference wing from Vermont Yankee visitor-center era. Nomination PDFs not digitized; published summaries used.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen d2667cd1 score 90.0, dist 0.0m, area 623m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 7cd18a54 (22, 18m), 0ee1d0d6 (0, 278m). Anchor = footprint ring vertex-mean (-72.5153201, 42.77587795), never
the NRHP point ([-72.51547723899995, 42.77581414400004]). Identity: confident.
Footprint problem: merged footprint includes house + attached conference wing; modelled as main block within merged outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 24°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   5 front bays, 3 side bays, window bands [(1.0, 2.8), (3.9, 5.5)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.25, 0.25, 0.27];
   eave 6.0 m, roof ridge 9.4 m, overall 9.4 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.0, HELD): Nomination PDFs not digitized: house+conference-wing merged footprint extruded as a single 42x15.1m long barn-like block; the 1764 2-story center-chimney colonial is not separable from the wing, huge central chimney is a small ridge stub, 5-bay front rhythm is lost on blank long walls.

Fix applied: 1764 colonial separated at the west end (position inferred, flagged) with 5-bay front, center door and huge central brick chimney; attached conference wing as a distinct lower east mass with its own window rhythm and entrance, instead of one 42m barn-like block.
