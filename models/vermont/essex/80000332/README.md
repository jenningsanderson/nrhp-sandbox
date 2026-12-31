---
nrhp_ref: '80000332'
name: Jacobs Stand
state: vermont
county: Essex
city: Canaan
address: W. Park St.
gers_id: 9413264a-a9a0-4cd7-ab6c-77076f1c627e
status: finished
held_reason: null
lon: -71.53948815714286
lat: 44.99583259285714
eave_height_m: 5.6
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000332
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -71.53948815714286
  lat: 44.99583259285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000d3aaf12d87e251c0155223997a7f46402b8e5e6889e251c0916dcfe27b7f4640fb1d2f498ae251c00af258d8787f46403d16911788e251c09f138c94777f4640912bf52c88e251c07638ba4a777f464091007f4287e251c0dbbbabc3767f46406d10f7a287e251c077e2cd75757f46407fc39f3c87e251c0c47f153b757f4640f652c25d87e251c0b2b8ffc8747f46406fc0424184e251c0199e4dfd727f4640dbbeec4383e251c03a68c06a767f4640a4a2563d85e251c08dd6ac8e777f4640b66c08e984e251c0e04499b2787f464032f8455387e251c0f7521d177a7f4640d3aaf12d87e251c0155223997a7f4640
  bbox:
  - -71.5396903
  - 44.9956967
  - -71.5392618
  - 44.9959682
publishable: true
---

# 80000332 — Jacobs Stand

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence

- 1.5-story 6x5-bay timber-framed prostyle temple-form house (1846), clapboard, asphalt-shingle gable roof, rubble foundation (nomination description).
- Ionic portico, three-part Palladian composition with central elliptical arch, recessed upper porch with urn-splat railing, four fluted Ionic columns, central entrance with sidelights.
- 2/2 sash with louvered shutters; four pedimented dormers; SE wing and 1889 hip-roofed barn with two-stage cupola.
- Photos PDF pp.1,3 (1979 facade looking southwest; c.1895 facade).

## Match decision

Chosen 9413264a score 90, point-in-footprint, named 'Alice M. Ward Memorial Library' (the building's common name in the nomination); merged footprint covers main block + SE wing + 1889 barn, all modelled. Neighbouring candidates rejected as separate village buildings. Anchor = footprint ring vertex-mean (-71.53948815714286, 44.99583259285714), never
the NRHP point (-71.53938208999995, 44.99580034300004). Identity: confident.
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 5.6m,
   total 10.3m after stage 5 (see height note in `sculpt.py`).
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.10/5** (massing_roof 3.0,
openings_bays 2.5, features 2.5, materials_color 3.5, footprint_fit 4.0).
Largest discrepancy: the prostyle Ionic portico was not open — the four
columns sat behind the solid front wall, so the temple front read as a flat
gabled wall instead of columns, recessed upper porch and elliptical arch;
long side elevations were blank, and the wing/barn blocks dominated the main
block vs the nomination dimensions.

Stage-5 changes, addressing that discrepancy first: front wall recessed
1.83 m (the nomination's six-foot portico; main section read as 36 ft wide ×
30 ft 5 in deep, which with the portico fills the footprint depth) behind
four free-standing Ionic columns with capitals, entablature and returns;
pediment rebuilt with a real elliptical-arch opening (arch band, keystone,
raking cornice) onto a recessed upper porch with floor, urn-splat railing,
pilastered hall door and flanking sash on the recessed back wall; ground
entrance and shuttered sash moved onto the recessed wall. Regular shuttered
sash added to the long side elevations (main west side, wing both long sides
in a five-bay rhythm as in the 1979 photo, rear and gable ends). Wing
narrowed to the nomination's 16 ft 2 in width and the 1889 barn reduced to
32 ft square with a smaller two-stage cupola (total height now 10.3 m, was
11.6 m); the remaining merged-footprint area south of the wing/barn is
modelled as low ell/lean-to volumes (the nomination's ell and lean-to),
subordinate to the main blocks — the internal partition of the single merged
Overture footprint remains inferred.

Regression/detail pass vs stage 3: all openings are regular rectangular
sash/door panels with a consistent shutter rhythm; no unevidenced complexity
added. Rendered front elevation and isometric compared with the 1979 facade
photo: open columned portico, elliptical arch with railing, shuttered wing
side wall, smaller hip barn and cupola behind. `candidate.gltf` verified
identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py`
run. **Verdict pending independent re-judge; stage-3 scores above kept, no
new score claimed, status unchanged (held).**
