---
nrhp_ref: '100007830'
name: Bridgewater Village School
state: vermont
county: Windsor
city: Bridgewater
address: 76 Southgate Loop
gers_id: 82e05eb3-e06c-4745-9f6e-d402ea311b24
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Stage-5 fix verified
  (substitute sources): entrance tower rebuilt with open arched belfry, pyramid cap, arched entrance with
  pilasters/entablature/steps, gabled bays articulate additions. Still held: one enormous shallow roof
  swallows original+additions, tower sits oddly at the rear in some azimuths, entrance treatment inferred.'
lon: -72.62428947058822
lat: 43.58819559117647
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007830.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007830.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007830
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Stage-5 fix verified
    (substitute sources): entrance tower rebuilt with open arched belfry, pyramid cap, arched entrance
    with pilasters/entablature/steps, gabled bays articulate additions. Still held: one enormous shallow
    roof swallows original+additions, tower sits oddly at the rear in some azimuths, entrance treatment
    inferred.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3
  - 2.5
  - 3
  - 2.5
footprint_problem: footprint merges original + additions; single mass modelled, entrance tower inferred,
  substitute sources, flagged
sculpt: sculpt.py
anchor:
  lon: -72.62428947058822
  lat: 43.58819559117647
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002300000001738813f32752c09fe1726149cb45406669a7e6f22752c051b4bcbc4acb4540d1a9d0e5f22752c0f8b072c34acb4540e3b89dc7f22752c098bca6ac4bcb4540663b95c2f22752c056293dd34bcb4540e9a683abf22752c0ebce6e884ccb454054e7acaaf22752c091cb248f4ccb454030c912e7f22752c09d03159f4ccb45405a17128bf32752c06ead8acb4ccb4540fadd2a3ef42752c091555bfb4ccb454083d83e89f42752c0854b7d0f4dcb454053b0c6d9f42752c0a3c04c254dcb454035c52d30f52752c0eab4c93c4dcb454077e2cd75f52752c0b52b3e4f4dcb4540e7b11cd7f52752c0bb5e3f694dcb45401dc5de30f62752c0971293814dcb454064fe767ef62752c020c88b964dcb454040f7e5ccf62752c0a97d84ab4dcb4540bde71b2cf72752c0afb085c54dcb4540c8618b38f82752c095cf978345cb45400c60257af42752c0adcfe68244cb45405f47776bf42752c0c511b57e44cb45407d8e345df42752c05a5bc2eb44cb454089af1b5bf42752c08f1260fd44cb454000fa2246f42752c0ee00f4a045cb454006ff113cf42752c0415b73ec45cb4540a7c8c628f42752c0e80f728346cb45404eae731df42752c088635ddc46cb45404e976a0bf42752c0e11ef06547cb4540cbfd69fef32752c0cf6b47cc47cb454006a3edf3f32752c076c4211b48cb4540189bb1c3f32752c081c8c79349cb454089b2b794f32752c034cf5b8649cb4540ef7ac443f32752c0ecdade6e49cb454001738813f32752c09fe1726149cb4540
  bbox:
  - -72.6245252
  - 43.5880278
  - -72.6241862
  - 43.5883109
publishable: false
---

# 100007830 — Bridgewater Village School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination PDFs placeholders; substitute: Bridgewater town report/RFP 2026-12-30.
- 1912/13 village school opened 1914, wood-frame two floors, concrete foundation, c.13,400 sq ft; additions 1948 (two classrooms) and 1991/92.
- Debate wood vs brick/one vs two stories resolved as built two-story wood frame; adjacent town offices separate.

## Match decision

confident (point-in-footprint, score 90). Chosen 82e05eb3-e06c-4745-9f6e-d402ea311b24 score 90.0, dist 0.0m,
area 581.3m2, Overture height 8.6, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.62428947058822, 43.58819559117647), never the NRHP point [-72.62439788599994, 43.58818310700008].
Footprint problem: footprint merges original + additions; single mass modelled, entrance tower inferred, substitute sources, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 9.8m from 2 stories; Overture height 8.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.30/5** (massing_roof 2.5, openings_bays 2.5, features 1.5, materials_color 2.5, footprint_fit 2.5).
Largest discrepancy: Substitute-source: original+additions merged into one long shallow-gabled block, entrance tower is a blank projecting slab (belfry cap detached-looking at rear), no documented entrance treatment, windows brown.

Stage-5 changes, addressing that discrepancy first: entrance tower rebuilt with walls, open arched belfry and pyramid cap, arched entrance with pilasters/entablature/steps; projecting gabled bays and junction strip articulate original vs additions. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
