---
nrhp_ref: '76000009'
name: Greene Inn
state: rhode-island
county: Washington
city: Narragansett
address: 175 Ocean Rd.
gers_id: ce6ef1a4-4c2f-42c3-a8dc-1221082afeeb
overture_version: 4
status: held
lon: -71.45617058
lat: 41.4232705
eave_height_m: 9.2
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000009.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000009.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000009
sculpt: sculpt.py
anchor:
  lon: -71.45617058
  lat: 41.4232705
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000520dfb3d31dd51c0595d3ddd2fb644402eef607a31dd51c0a6fa84a22fb64440dbf0057731dd51c0592f2bb92fb64440b19cce5f32dd51c0820afd0230b6444063ba6b6432dd51c09419cae42fb644409252753433dd51c082380f2730b644408143a85233dd51c0aca34f502fb64440c779a46634dd51c0b83764a82fb6444003d770ec34dd51c0fb4c07fc2bb644407adff8da33dd51c08478c9a42bb6444009b1e9f733dd51c0fcdc75db2ab6444087ef0e3a32dd51c026a4da4c2ab64440fe220d1332dd51c05cd141f229b64440f8aaf0c231dd51c0569e40d829b64440405a52a431dd51c0afcf9cf529b6444041608a1730dd51c0e5cef17629b64440a69e605a2fdd51c0b8f5e4ab2eb64440b21b6ca02fdd51c059a5f44c2fb6444011f3f63130dd51c053ce177b2fb6444088b02b7730dd51c0d0effb372fb644407ceb68c130dd51c0aca34f502fb64440283229f430dd51c07ca9e9c42fb64440520dfb3d31dd51c0595d3ddd2fb64440
  bbox:
  - -71.4563552
  - 41.4231404
  - -71.4560152
  - 41.4233445
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
review_status: sculptor only - awaiting independent judge; no score claimed
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 657db26d-d1c2-4e99-81c7-1f9e3141e4a5
  judge_agent: c70a1f7a-0aba-4428-a1e6-4773c57f6d10
  fix_agent: 9fba944c-22f3-4918-b09c-c84af1da749b
  rejudge_agent: e18430c1-d3b7-4c04-abb8-452a51f7f309
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76000009 — Greene Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- 1887-88 Shingle Style, 3.5-storey main section roughly H-shaped in plan, longitudinal axis N-S, facing east at NW corner of Ocean/South Pier Rds; plain wooden shingles (patterned originally in gable peaks/band), complex intersecting gambrel roofs with hipped/gabled dormers.
- SE semi-octagonal tower equal height, hipped roof, fieldstone to first-floor sills; L-shaped east verandah (NE wing glazed later), massive stone chimney centre of east front with iron G, south shed-roofed porte-cochere with cross gable, 2.5-storey cross-gabled NW service wing (remnant Southern Hotel), glazed passageway. Photo p.1 general view facing NW viewed.

## Match decision

Chosen nearest ce6ef1a4 score 32.9 dist 7.1m area 449.7m2, nearest <=25m on Ocean Rd frontage, flagged assumptive; rejected d3794606 (20.6, 19.4m, similar 452.1m2) as southern neighbour across South Pier Rd and 139e3b1d (29.0m) north neighbour. H-plan/service wing within footprint approximated, identity provisional.
Chosen GERS ce6ef1a4-4c2f-42c3-a8dc-1221082afeeb (Overture version 4, score 32.9,
dist 7.1m, area 449.7m2). Anchor = footprint ring vertex-mean
(-71.45617058, 41.4232705), never the NRHP point (-71.45597187199996, 41.42314198100007).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Main eave 9.2m/gambrel ridge 13.2m, tower 13.6m from 3.5 storeys and NW photo; Overture height 5.80m is ML fragment, not used.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text. No
Mapillary imagery used, so no Mapillary attribution applies.

## Stage-5 fix round (2026-12-31)

Gambrels rebuilt as single clean two-slope forms per H-plan leg (redundant gable layer removed); SE tower rebuilt semi-octagonal attached to corner at reduced diameter with fieldstone base to first-floor sills; verandah given L-shape with glazed NE wing and bracketed second-storey projection; patterned-shingle band cue added at second/third-storey level.
Wall material carries explicit base colour; long walls/roofs segmented and openings offset proud to avoid bowtie clipping. `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and compared with nomination photo. Status held, publishable false, no score claimed; awaiting independent re-judge.

## Stage-7 fix round (2026-12-31)

SE tower fieldstone base raised from a low plinth to first-floor sills (1.7 m, coursing bands, tower sills lifted above it); gambrel break raised/inset narrowed (mid 11.6 m, inset 1.6 m) so the steep lower and shallow upper slopes read as a two-slope gambrel; glazed NE verandah wing rebuilt in dark shingle wall instead of a pale cream box, verandah beam/columns strengthened; massive east stone chimney given coursing bands and a larger pale iron-G cue proud of its east face; patterned-shingle band toned from white strips to accent. Identity-provisional flag unchanged.
Stage-5 colours/panelization/opening offsets, FOOTPRINTS/GERS/anchor unchanged. `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (hash match); `render.png` re-rendered facing principal facade and compared with nomination photo. Status held, publishable false, no score claimed; awaiting independent re-judge.

## Stage-9 fix round (2026-12-31)

Final fix round addressing the stage-7 re-judge (3.2, held): SE tower fieldstone rebuilt in pale stone tone (trim) raised to 2.15 m with a dark stone cap at 2.32 m at the first-floor sills (first tower windows lifted to sit on the cap), dark coursing bands at 0.5/1.0/1.5 m and a wider proud offset, so it reads as a prominent fieldstone base against the dark shingles as in the photo, not a low dark plinth; massive east chimney likewise in pale fieldstone tone with dark coursing and a large dark iron 'G' (1.7 x 2.9 m, 0.34 m proud of the east face) replacing the faint pale ticks. Identity-provisional / assumptive-match flag unchanged.
Stage-7 colours/panelization/opening offsets otherwise kept, FOOTPRINTS/GERS/anchor unchanged. `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match); `render.png` re-rendered facing the east/south tower facade and viewed against the nomination photo (fieldstone to sills and iron G both legible). Status held, publishable false, no score claimed; awaiting independent re-judge. JUDGE.md untouched.

## Judge reviews

# 76000009 — Greene Inn — Independent Judge

Final scores: 3/3/3/3.5/3 = 3.1
Verdict: HELD
Largest discrepancy: Intersecting gambrel roofs collapse into overlapping slabs and the semi-octagonal SE tower is an oversized drum, so the H-plan Shingle Style massing does not read cleanly.
footprintProblem: unsure-match

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores are massing/openings/features/materials/footprint, 0.5 steps, 1-5. Independent judge; sculpt.py/README.md not edited. Evidence: README match decision, nomination Section 7 text and main photo(s) in cache-washington-3, render.png.

## Justification

- Massing 3: 3.5-storey main block, SE tower equal height, verandah, porte-cochere and NW service wing all attempted per Section 7/photo p.1, but two gambrel blocks + connector overfill the H-plan and roofs intersect messily in render.
- Openings 3: three-storey sash grids on east/south/tower present; regularised where photo shows varied groupings, dormers only four generic units for complex hipped/gabled dormer array.
- Features 3: stone tower base, east stone chimney block, verandah slab/columns, porte-cochere and brackets present; iron 'G', patterned shingle bands, glazed verandah wing and bowed front absent, verandah reads as flat canopy.
- Materials 3.5: dark plain shingles, stone accent base/chimney and dark roofs match photo.
- Footprint 3: ASSUMPTIVE/PROVISIONAL nearest match (7.1 m, 449.7 m2) with similar-scale southern neighbour rejected; H-plan/service wing approximated within footprint, hence unsure-match.

## Regression / detail pass

Over-complication in roof geometry without clarity: gambrel + gable layers create spurious ridges. Tower drum regularised to full octagon rather than semi-octagonal attached form.

## Concrete fixes

1. Rebuild gambrels as single clean intersecting forms per block; remove redundant gable layer.
2. Make tower semi-octagonal attached to SE corner at photo diameter, with stone base to first-floor sills only.
3. Give verandah L-shape, glazed NE section and bracketed second-storey projection; add patterned-shingle band cue.

## Independent re-judge — stage-5
Re-judge scores: 3/3/3/3.5/3 = 3.1
Verdict: HELD
Largest discrepancy: The semi-octagonal SE tower's fieldstone base is only a low dark plinth, whereas Section 7 and the photo show fieldstone rising to the first-floor sills as a prominent base.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3 — 3.5-storey H-plan legs, equal-height SE tower, verandah, porte-cochere and NW service wing are all present and the redundant gable layer is removed, but the gambrels still barely read as two-slope forms, collapsing into steep gabled/hipped slabs, so the complex intersecting gambrel roofs of Section 7 remain unresolved versus stage-3. Openings 3 — three-storey sash on tower and fronts and a few dormers are present, but groupings are regularised and tall where the photo shows varied Queen Anne groupings, and the dormer array is sparse. Features 3 — tower is now semi-octagonal attached at the corner and the verandah is L-shaped with a glazed NE wing and bracketed projection, but the glazed wing renders as a pale cream box, the verandah is a flat canopy on thin columns, the massive east stone chimney is a dark slab with a pale cap and no iron 'G', and the patterned-shingle band is fragmented white strips. Materials 3.5 — dark plain shingles and dark roofs match the photo; the pale glazed box and weak stone base detract. Footprint 3 — assumptive/provisional nearest match with a similar-scale southern neighbour rejected and H-plan/service wing approximated, hence unsure-match.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3/3/3.5/3 = 3.2
Verdict: HELD
Largest discrepancy: The SE tower's fieldstone still reads only as a low dark plinth below the first-floor sills and the massive east stone chimney carries no visible iron 'G'.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5 — 3.5-storey H-plan legs, equal-height semi-octagonal SE tower, L-shaped verandah, porte-cochere and service wing are present, and the gambrels now read more clearly as two-slope forms than at stage-5, though intersecting roofs remain heavy and simplified. Openings 3 — three-storey sash on tower and fronts plus dormers are present but tall and regularised where the photo shows varied Queen Anne groupings, and the dormer array is sparse. Features 3 — verandah with columns and glazed NE wing and patterned-shingle band cues are attempted, but the glazed wing is a plain brown box, the verandah is a flat canopy, the fieldstone tower base is not legible as fieldstone to the first-floor sills, and the iron 'G' on the east chimney is absent. Materials 3.5 — dark plain shingles and dark roofs match the photo; stone accents are weak. Footprint 3 — assumptive/provisional nearest match with a similar-scale southern neighbour rejected and H-plan/service wing approximated, hence unsure-match; no new regression, but features/openings keep it held.

## Independent re-judge — stage-9
Re-judge scores: 3.5/3/3.5/3/3 = 3.2
Verdict: HELD
Largest discrepancy: The fieldstone-to-sills and iron 'G' are now legible but rendered as flat cream panels rather than the mottled dark fieldstone of the photo, while the regularised openings and sparse dormers remain unresolved.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate verified identical to rounds/stage-9.gltf by hash. Massing 3.5 — 3.5-storey H-plan legs, equal-height semi-octagonal SE tower, L-shaped verandah, porte-cochere and service wing present, gambrels read as two-slope forms, though intersecting roofs remain heavy and simplified versus Section 7/photo p.1. Openings 3 — three-storey sash on tower and fronts plus dormers present but tall and regularised where the photo shows varied Queen Anne groupings, and the dormer array is sparse. Features 3.5 — stage-7 fix verified: pale fieldstone base with dark coursing and cap now rises to the first-floor tower sills, and a large dark iron 'G' is proud of the east chimney, with verandah/columns and patterned band cues; the 'G' reads somewhat blocky/C-like at render angle. Materials 3 — dark plain shingles and dark roofs match, but the fieldstone base and massive chimney are now over-pale flat cream, a tone regression versus stage-7 and versus the photo's mottled grey fieldstone, offsetting the feature gain. Footprint 3 — assumptive/provisional nearest match with a similar-scale southern neighbour rejected and H-plan/service wing approximated, hence unsure-match; identity provisional.
