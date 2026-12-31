---
nrhp_ref: '84002051'
name: Gladstone Springhouse and Bottling Plant
state: rhode-island
county: Washington
city: Narrangansett
address: 145a Boon St.
gers_id: 376ce3e0-58cc-41a7-ac8c-5e84fd23c4e7
overture_version: 4
status: held
lon: -71.45643152609
lat: 41.42649411304
eave_height_m: 3.2
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002051
sculpt: sculpt.py
anchor:
  lon: -71.45643152609
  lat: 41.42649411304
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000180000005ae5531138dd51c0b35da10f96b6444054e0641b38dd51c09c919ca795b644401f717e7937dd51c0c5e2378595b6444031ae5d7f37dd51c07ec0a84995b6444020329bb635dd51c0e371ace694b644407f7fefdb35dd51c02034716193b64440d413f13133dd51c0cd7dcdcd92b6444016061b8d32dd51c064e2fb8799b64440ec9ada6333dd51c05e0b1fb699b64440e695eb6d33dd51c0b27f434d99b644401bd423b234dd51c0f39ce39299b64440260c14c234dd51c0296e26f098b644402c0e677e35dd51c0a619411999b644405cd71eac35dd51c09a6b877599b644403e1a982636dd51c0a09e888f99b64440202fff7c36dd51c02fcf392e99b64440cc47ad8b36dd51c04759bf9998b644407918a42a37dd51c01d0824bc98b64440c0232a5437dd51c0485ff70c97b644402b33a5f537dd51c0b3cd323097b644405ace4aff37dd51c05a40b2ca96b6444090b3fa3438dd51c0654a90b696b6444048ed8f4138dd51c0068a0e3796b644405ae5531138dd51c0b35da10f96b64440
  bbox:
  - -71.4565586
  - 41.4263551
  - -71.4562104
  - 41.4265659
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
review_status: stage-5 fix round applied per JUDGE.md; awaiting independent re-judge;
  no score claimed
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e26ff035-60f1-4a50-910a-7453d9559172
  judge_agent: 60d3e22d-f2c7-40f9-9681-fcce2b84390e
  fix_agent: 62b721f1-e920-47eb-96b2-9a48b43d2d1a
  rejudge_agent: 4a1a37f5-5449-49a8-96f8-686e4105feb7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002051 — Gladstone Springhouse and Bottling Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- 1899 springhouse: round low stone base about 30ft diameter, tall flared conical shingle roof, south dormer as small temple front with pediment, pilaster corner posts, vertical wainscot boarding and flush door (Section 7, photo p.1).
- Bottling plant about 25ft southwest: rectangular clapboard Colonial Revival, gambrel roof, long full-length dormers front/back, pedimented entrance projections east and south, 4/1 upper and large 1/1 lower windows, concrete-block garage/bottling addition west with rolling doors.

## Match decision

Chosen top 376ce3e0 score 32.7 dist 7.3m area 434.1m2 as merged footprint containing springhouse west lobe plus adjacent eastern commercial mass; bottling plant is separate candidate f1de5621 (29.6, 10.4m, 150.1m2) southwest, included as second FOOTPRINTS entry and modelled. Rejected small square ab2c421c/d27797fd south as not converging with documented southwest bottling-plant relation. Identity: complex/merged, held.
Chosen GERS 376ce3e0-58cc-41a7-ac8c-5e84fd23c4e7 (Overture version 4, score 32.7,
dist 7.3m, area 434.1m2). Anchor = footprint ring vertex-mean
(-71.45643152609, 41.42649411304), never the NRHP point (-71.45657918899997, 41.42655150300004).
Mapillary panorama search around the NRHP point returned no coverage, so no
Mapillary imagery was used and no Mapillary attribution applies.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.2m bottling plant, conical springhouse apex 5.9m/finial 6.2m from 30ft diameter and photo proportions; Overture ML height 4.83m is merged-mass average, not used as total.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering, if any, is a plain band, not modelled text.

## Stage-5 fix round (per JUDGE.md concrete fixes)

Continuous full-length dormers front/back with 4/1 windows replace the three
gabled dormers; temple-front dormer enlarged (wide pediment, pilaster posts
with capitals/bases, vertical boarding, flush door); stone base/garage now
stucco-stone/concrete-block grey (Section 7: stonework now stucco-covered),
rolling doors panel-lined. Eastern merged mass explicitly excluded as
non-historic commercial mass, not modelled. Spacing verified in plan:
bottling east wall to springhouse west edge ~6.9 m (~23 ft, cf. documented
~25 ft southwest); positions kept footprint-grounded.
Tranche-wide: long walls/roof slopes segmented into bays and opening planes
offset proud of walls so regular sash no longer bowtie-triangulates in
painter-sorted renders; accent colour no longer misused for chimneys/
foundations (glazing uses roof-dark). Verified: `uv run python sculpt.py`
exit 0, `rounds/stage-5.gltf` hash matches `candidate.gltf`, `render.png`
(z-buffer, principal facade) viewed against nomination photo. Status held,
publishable false, no scores.

## Judge reviews

# Judge — 84002051 Gladstone Springhouse and Bottling Plant

Final scores: 3/2.5/2.5/3/2 = 2.6
Verdict: HELD
Largest discrepancy: Bottling plant's documented long full-length gambrel dormers are replaced by three small gabled dormers and a chaotic roof, so the second building does not read as documented.
footprintProblem: one-of-several

Independent critical judge (did not sculpt); nomination Section 7 text and main photo(s) in cache-washington-6 viewed, render.png viewed. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Categories: massing/openings/features/materials/footprint.

## Justification
- Massing 3: Springhouse cone (9.2 m diameter, low base, finial) matches Section 7's ~30 ft round stone base with tall flared conical roof and photos 1/3/5; bottling plant is present southwest as a gambrel block with west garage addition. But the two masses sit far apart in render, the cone reads steep/narrow, and the bottling roof planes collide.
- Openings 2.5: Flush springhouse door and bottling windows/rolling doors exist, but upper 4/1 and large lower 1/1 rhythm (Section 7) is sparse and bowtie-triangulated; pedimented east/south entrance projections are not legible.
- Features 2.5: Temple-front dormer is a plain gabled box — the wide pediment on pilaster corner posts dominating photo 1 is missing at scale; columns are token.
- Materials 3: White clapboard/grey shingle palette is right; stone springhouse base and concrete-block garage read dark green-grey (accent), not stone/block.
- Footprint 2: README flags merged footprint (springhouse lobe + eastern commercial mass, 434 m2) plus separate bottling GERS — identity provisional/complex, extra eastern mass unmodelled/unexplained.

## Regression / detail pass
Regular dormer rhythm was made irregular/chaotic: three discrete gabled dormers per side instead of one long dormer each side; no spire/statue-type error, but temple pediment shrunk to a generic gable (silhouette-detail loss). Window bowtie triangulation throughout.

## Concrete fixes
1. Replace bottling dormers with continuous full-length shed/gambrel dormers front and back, with 4/1 windows in them.
2. Enlarge springhouse dormer to photo proportions: wide triangular pediment, pilaster posts with capitals, vertical-board wall, flush door.
3. Give stone base and concrete-block garage stone/block colours distinct from roof/accent; add rolling-door panel lines.
4. Resolve merged eastern mass: either model it labelled non-historic or document exclusion; verify springhouse-to-plant spacing (~25 ft) in plan.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.2
Verdict: HELD
Largest discrepancy: The merged-footprint identity remains unresolved — the eastern commercial mass in the chosen GERS polygon is excluded rather than verified, so the springhouse sits on a provisional footprint.
footprintProblem: one-of-several

Justification: Hash verified candidate.gltf == rounds/stage-5.gltf. Massing 3.5: round low base with tall flared conical roof and finial (Section 7: ~30 ft diameter, ~18 in stone base, tall conical roof; photos 1/3) plus gambrel bottling plant southwest with west concrete-block garage now read as the documented pair, though in render the cone is partly swallowed behind the enlarged dormer and the pair still sit visually far apart. Openings 3.5: the stage-3 regression is fixed — continuous full-length dormers front/back with regular 4/1 upper windows and large 1/1 lower windows replace the three gabled dormers, bowtie triangulation gone; pedimented east/south entrance projections are present but small. Features 3.5: temple-front dormer now has the wide pediment, pilaster corner posts and vertical boarding/flush door of photo 1, a clear gain over stage-3's plain gable box; rolling-door panel lines are not legible from this angle. Materials 3: white clapboard/grey shingle correct, stone base and garage now grey stucco/concrete-block per Section 7 (stonework stucco-covered) rather than dark accent, but both read flat grey with no stone/block distinction. Footprint 2.5: fix 4 only partly implemented — eastern merged mass is now explicitly documented as excluded non-historic commercial mass and spacing verified (~6.9 m wall-to-edge vs documented ~25 ft), which improves on stage-3's unexplained mass, but identity is still a merged polygon plus a separate bottling GERS, unverified; footprint < 3 holds it regardless of the improved model. No new over-complication.
