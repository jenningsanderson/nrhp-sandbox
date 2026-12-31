---
nrhp_ref: '86000785'
name: Shadow Farm
state: rhode-island
county: Washington
city: South Kingston
address: Kingstown Rd.
gers_id: ad6ef17d-7fff-4ff1-b7e7-f56cedab3281
overture_version: 4
status: held
lon: -71.49068062143
lat: 41.43733542143
eave_height_m: 6.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000785.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000785.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000785
sculpt: sculpt.py
anchor:
  lon: -71.49068062143
  lat: 41.43733542143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000008a9b093c66df51c0b72ae4a5f6b74440a930b61064df51c0b2c9d067f6b744403e7d5fb763df51c08446b071fdb74440f04fa91265df51c043b34698fdb74440ea61c32e65df51c07f8fb05efbb7444090cb6e1c67df51c0dff30d96fbb744401f6f4d1567df51c0206dd223fcb74440655af67f69df51c0ccca9b68fcb74440f4fdd47869df51c00d4460f6fcb744401d1b26bf6adf51c0a231491bfdb74440a0e238f06adf51c0b0613c39f9b74440b916d28668df51c0040473f4f8b7444095b31c8d68df51c03903c875f8b744406105532866df51c02265d531f8b744408a9b093c66df51c0b72ae4a5f6b74440
  bbox:
  - -71.490902
  - 41.4372072
  - -71.4904612
  - 41.4374266
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: unsure-match
review_status: stage-7 fix round applied per JUDGE.md stage-5 re-judge; awaiting independent
  re-judge; no score claimed
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e26ff035-60f1-4a50-910a-7453d9559172
  judge_agent: 60d3e22d-f2c7-40f9-9681-fcce2b84390e
  fix_agent: 1e2fe4d7-3374-4cd2-89ae-d9df5eaa676c
  rejudge_agent: 964b8291-84bd-4442-9f26-91dda58e00ee
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000785 — Shadow Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- Main house 1884, enlarged c.1904: horizontally spreading symmetrical 2.5-storey entrance front focused on porte-cochere and cross-gabled entrance pavilion; first story granite rubble with brick trim, double dentillated beltcourse, twin square-fronted triad bay windows flanking entrance, second story wood shingle, 24/2 sash, wide eaves, roof in two steps to high central ridge, shed dormers, central pilastered brick chimney plus four matching chimneys (Section 7).
- South lake elevation bolder cross-gabled central pavilion, herringbone brick terrace partly glassed porch, gable-on-hip roof with recessed flanking gabled wings, 1.5-storey west ell c.1904. Photos/rendering pp.1,3 viewed. Outbuilding complex west not modelled.

## Match decision

Reassigned by size/form: rejected top 46990420 score 66.1 dist 3.9m area 226.1m2 and 36c16699 east as northern condominium/segment masses, a0698b18 small block; chosen ad6ef17d score 48.0 dist 22.0m area 523.7m2 as spreading main-house footprint south of NRHP point. Identity: assumptive/reassigned within estate polygon, held.
Chosen GERS ad6ef17d-7fff-4ff1-b7e7-f56cedab3281 (Overture version 4, score 48.0,
dist 22.0m, area 523.7m2). Anchor = footprint ring vertex-mean
(-71.49068062143, 41.43733542143), never the NRHP point (-71.49067905397219, 41.43759836237817).
Mapillary panorama search around the NRHP point returned no coverage, so no
Mapillary imagery was used and no Mapillary attribution applies.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 10.6m from 2.5 storeys, low wide eaves and high central ridge in text/photos; Overture ML height 5.09m under-reads.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering, if any, is a plain band, not modelled text.

## Stage-5 fix round (per JUDGE.md concrete fixes)

Roof rebuilt two-step/gable-on-hip with recessed flanking gabled south
wings and prominent cross-gabled entrance pavilion; twin square triad bays
glazed (granite below, shingle above) flanking lattice-sided porte-cochere;
shed dormers both slopes bracketing cross gable; materials split granite-
rubble/brick first story, dentil beltcourse, wood-shingle second story;
south brick terrace and glassed porch. Reassigned footprint vs northern
segment candidates remains unverified, held.
Tranche-wide: long walls/roof slopes segmented into bays and opening planes
offset proud of walls so regular sash no longer bowtie-triangulates in
painter-sorted renders; accent colour no longer misused for chimneys/
foundations (glazing uses roof-dark). Verified: `uv run python sculpt.py`
exit 0, `rounds/stage-5.gltf` hash matches `candidate.gltf`, `render.png`
(z-buffer, principal facade) viewed against nomination photo. Status held,
publishable false, no scores.

## Stage-7 fix round (per JUDGE.md stage-5 re-judge)

Granite/shingle split differentiated: accent (granite-rubble first story,
triad-bay bases) changed from brown [0.53, 0.41, 0.34] to cool granite
grey [0.58, 0.57, 0.54] against the warm brown wood-shingle wall; brick
chimneys, entrance door and south terrace reassigned to the warm wall
brown so they stay brick-toned. No geometry, footprint, GERS or anchor
change. Reassigned main-house identity remains unverified, held — not
resolved here.
Stage-5 panelization, opening offsets and base colours otherwise kept.
Verified: `uv run python sculpt.py` exit 0, `rounds/stage-7.gltf` hash
matches `candidate.gltf`, `render.png` (z-buffer, principal facade) viewed
against nomination photo. Status held, publishable false, no scores.

## Judge reviews

# Judge — 86000785 Shadow Farm

Final scores: 2.5/2.5/2.5/2.5/2.5 = 2.5
Verdict: HELD
Largest discrepancy: Spreading symmetrical entrance front with porte-cochere, cross-gabled pavilion and twin triad bays is replaced by a broad hip-roof slab with brown panelled bays.
footprintProblem: unsure-match

Independent critical judge (did not sculpt); nomination Section 7 text and main photo(s) in cache-washington-6 viewed, render.png viewed. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Categories: massing/openings/features/materials/footprint.

## Justification
- Massing 2.5: Wide 2.5-storey block, central cross-gable, west ell and five chimneys are attempted, but single huge hip roof flattens the documented two-step roof/high central ridge and gable-on-hip with recessed wings (Section 7, rendering p.1).
- Openings 2.5: Windows coded both fronts, but triad bay windows read as solid brown panelling, 24/2 sash and shed dormers (one token dormer visible) do not read.
- Features 2.5: Porte-cochere is a brown box on columns, not an entrance pavilion focus; dentillated beltcourse is a plain band, terrace/glassed porch is a brown shed.
- Materials 2.5: Granite-rubble first story/brick trim vs shingled second story collapsed into beige walls with brown lower band; no granite/brick/shingle distinction.
- Footprint 2.5: README: reassigned by size/form from higher-scoring northern candidates, 523.7 m2, estate complex, outbuildings unmodelled — assumptive identity flagged.

## Regression / detail pass
Over-simplification with over-complicated roof triangulation: regular triad bays made into irregular brown panels; cross-gable silhouette lost under hip slab (no spire/statue analogue).

## Concrete fixes
1. Rebuild roof as two-step/gable-on-hip with recessed flanking gabled wings and prominent cross-gabled entrance pavilion.
2. Model twin square triad bays as glazed bays flanking a readable porte-cochere; add shed dormers both slopes.
3. Split materials: granite rubble + brick trim below, wood shingle above, dentil beltcourse band.
4. Verify reassigned main-house footprint vs northern segment candidates before publish.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.2
Verdict: HELD
Largest discrepancy: The reassigned main-house footprint (chosen by size/form over higher-scoring northern segment candidates) remains unverified within the estate complex.
footprintProblem: unsure-match

Justification: Hash verified candidate.gltf == rounds/stage-5.gltf. Massing 3.5: horizontally spreading symmetrical 2.5-storey entrance front focused on cross-gabled pavilion, two-step/gable-on-hip roof with recessed flanking gabled wings and west ell now approximate Section 7/rendering, a large gain over stage-3's hip slab, though the left roof planes still collide chaotically and a stray cross-gable peak shows behind the ridge. Openings 3.5: twin square triad bays are glazed (granite below, shingle above) flanking the entrance, shed dormers bracket the cross gable on both slopes, sash regular with bowtie fixed; 24/2 subdivision not legible. Features 3.5: lattice-sided porte-cochere, dentil beltcourse band, five chimneys (central pilastered plus four matching) and south terrace/glassed porch all present per Section 7. Materials 3: granite-rubble/brick first story vs wood-shingle second story is split in code but renders as two browns with weak distinction — the stage-3 material collapse is only partly repaired. Footprint 2.5: assumptive/reassigned identity unverified vs northern candidates, outbuildings unmodelled (README), so HELD. No new over-complication beyond roof-plane complexity.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.4
Verdict: HELD
Largest discrepancy: The reassigned main-house footprint (chosen by size/form over higher-scoring northern segment candidates) remains unverified within the estate complex.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Hash verified candidate.gltf == rounds/stage-7.gltf. Massing 3.5: horizontally spreading symmetrical 2.5-storey entrance front focused on the cross-gabled pavilion, two-step/gable-on-hip roof with recessed flanking gabled wings and west ell approximate Section 7/rendering, though left roof planes still collide and a stray cross-gable peak shows behind the ridge, unchanged from stage-5. Openings 3.5: twin square triad bays are glazed flanking the entrance and shed dormers bracket the cross gable on both slopes, sash regular; 24/2 subdivision is not legible. Features 3.5: lattice-sided porte-cochere, dentil beltcourse band, five chimneys and south terrace/glassed porch are present per Section 7. Materials 3.5: the granite/shingle fix is verified — the first story and triad-bay bases now render cool granite grey clearly distinct from the warm brown wood-shingle second story, with chimneys staying brick-toned, repairing the stage-5 two-browns collapse. Footprint 2.5: assumptive/reassigned identity unverified versus northern candidates, outbuildings unmodelled (README), so HELD. No regression versus stage-5 beyond the pre-existing roof-plane complexity.
