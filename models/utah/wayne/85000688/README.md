---
nrhp_ref: 85000688
name: Teasdale Tithing Granary
state: utah
county: wayne
city: Teasdale
address: Off UT 117
gers_id: 2ab89775-fdc3-4317-b4db-f2eed2b30507
overture_version: 1
status: finished
lon: -111.47395216
lat: 38.28414166
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000688.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000688.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000688
anchor:
  lon: -111.47395216
  lat: 38.28414166
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004c1aa37554de5bc0bdc458a65f244340e05d786f56de5bc0b791578c5f2443408643256456de5bc0a7a267695d244340f3ff4f6a54de5bc0181692825d2443404c1aa37554de5bc0bdc458a65f244340
  bbox:
  - -111.4740256
  - 38.2841007
  - -111.4739023
  - 38.284169
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 780bb1bf-f2c7-4a12-bff1-fbeb60102309
  judge_agent: 35796838-de68-470f-9dfa-60fd43e0add4
  fix_agent: 2408df0a-deaa-46d9-b5c0-7fc39eb3ced5
  rejudge_agent: 583e1246-d275-4ed0-8d73-d15036cc7028
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
footprint_problem: none
---

# 85000688 — Teasdale Tithing Granary

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Teasdale Tithing Granary (c.1895, moved 1950s), Teasdale. Section 7 + Photos pp.1,3 viewed. Two-story frame rectangular gable roof exposed balloon frame 2x4 studs, interior horizontal siding crib ('inside-out' granary), west gable door flanked window, centered second-story door above, single second-story east door, small side openings, metal roof in photo, stovepipe.

## Match decision

Top candidate score 36.4 (>=34, margin 16.0), 3.6m, 76m2 10.8x7.5m E-W rectangle converging granary.
Anchor = footprint ring vertex-mean (-111.47395216, 38.28414166), never the NRHP
point [-111.47398025299998, 38.28419926000004]. Footprint 76.1 m2, dist 3.6 m,
score 36.4, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche UT-4: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/chimneys/signage panels as documented; lettering not modelled.

Heights: eave 6.4 m, total 9.2 m. Eave 6.4/ridge 9.2m two full stories photo; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (HELD judge round, largest discrepancy first): Exposed balloon-frame studs wrapped around all elevations including west/east gable ends and into gable triangles over dark horizontal crib siding (clapboard texture removed); invented side slot windows deleted (documented west door/window + centred upper W/E doors only), slim stovepipe, weathered colours. Regression/detail: massing/footprint fit (judge 4/4) unchanged. Saved `rounds/stage-5.gltf` = candidate; rendered and viewed. Pending independent re-judge (stage-6 gate); quality scores in JUDGE.md are the stage-3 scores, not updated.

## Judge reviews

# Judge review — 85000688 Teasdale Tithing Granary (Utah, wayne)

Independent judge (did not sculpt this model), UT-4 tranche. Rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared against nomination Section 7 text and photos in the UT-4 evidence cache, plus the building README match/evidence notes. Very critical pass; renderer painter-sort diagonal artifacts were not scored as geometry. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

## Scores (/5)

- Massing/roof: 4/5
- Openings/bays: 3/5
- Features: 2/5
- Materials/color: 2/5
- Footprint-fit: 4/5

Final scores: 4/3/2/2/4 = 3.00
Verdict: HELD
Largest discrepancy: The exposed balloon-frame 'inside-out' construction — the granary's defining feature, dominant on the photographed west gable end — is missing from both gable ends; studs appear only as sparse strips on the long sides.
footprintProblem: none

## Critique

- Two-story rectangular gable massing and footprint fit are good; roof is a plain grey slab with token stovepipe block.
- West door+window and centred upper doors east/west follow Section 7, but side openings are invented small slots and no crib/siding texture distinguishes the walls.
- Materials are pale clapboard-textured walls, not weathered horizontal interior siding seen through exposed 2x4 studs; colour is far too light/clean vs photo.

## Fix instructions (next round)

- Wrap exposed stud framing around all elevations, especially west/east gable ends, over darker horizontal crib siding; remove clapboard texture.
- Evidence-check side openings (delete invented slots or document them), slim the stovepipe, and weather roof/wall colours to the photo.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model), UT-4 HELD tranche. Rendered `candidate.gltf` (verified identical to `rounds/stage-5.gltf`) and `rounds/stage-3.gltf` from two azimuths with a z-buffer renderer, and compared against the cache-ut4 nomination Section 7 text/photos, the building README, and the prior JUDGE.md above. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Categories: massing/roof, openings/bays, features, materials/color, footprint-fit.

Re-judge scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Upper/lower west doors render as cross-glazed windows rather than the open/solid doors in the photos, and the long sides are blank where the northwest photo shows small upper openings.
footprintProblem: none

- Exposed balloon-frame studs now wrap all elevations including both gable ends and gable triangles over dark horizontal crib siding — the defining 'inside-out' feature is dominant as photographed.
- Two-story gable massing, footprint fit, metal roof and slim stovepipe are good; siding/stud grid is more regular and darker than the weathered photo, hence materials only 3.

Regression check: Stage-3 to stage-5: major improvement (sparse side strips/pale walls replaced by full stud wrap); minor regression in door treatment (stage-3 solid doors became cross-glazed), openings remain regular and correctly placed.
