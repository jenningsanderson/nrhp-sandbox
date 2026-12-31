---
nrhp_ref: '72000015'
name: Bristol Customshouse and Post Office
state: rhode-island
county: Bristol
city: Bristol
address: 420-448 Hope St.
gers_id: 96005301-6652-4a8d-b46a-9359dd257adc
overture_version: 2
status: held
lon: -71.274791
lat: 41.66626975
eave_height_m: 8.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000015
sculpt: sculpt.py
anchor:
  lon: -71.274791
  lat: 41.66626975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000012bf620d97d151c08e3a3aae46d544408a5759db94d151c058c51b9947d54440075f984c95d151c0c2137afd49d544408fc6a17e97d151c0280d350a49d5444012bf620d97d151c08e3a3aae46d54440
  bbox:
  - -71.2748715
  - 41.6662195
  - -71.2747105
  - 41.6663205
publishable: false
held_reason: assumptive match score 37.6 small margin; footprint smaller than documented
  dimensions
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: assumptive match score 37.6 small margin; footprint smaller than documented
    dimensions
  sculptor_agent: 13ca682f-2f7f-499a-9dd0-4a0ed951681c
  judge_agent: 78e283ea-5b69-4154-a0d5-c243c948fae3
  fix_agent: 103dad3d-b0a3-4285-8cda-c29fdcf95a25
  rejudge_agent: fd7ab70b-7c42-40c8-bd78-ea248aa1648b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000015 — Bristol Customshouse and Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- 1858 Ammi B. Young Renaissance Revival rectangular palazzo, deep red brick on granite base, low hipped roof behind heavy decorated entablature/cornice.
- Front (west) wall three large arched openings on each of two stories, greyish sandstone arch moldings and belt course; centre first-floor doorway flanked by iron-barred windows.
- Second-story arches with granite sills and shallow iron balcony on brackets across them; sides/rear similar with some blind recesses, browner sandstone; one altered rear chimney extant, front dormer gone.
- Photo p.1 entrance front: 3+3 arches, balcony, cornice, hip roof; upper ceiling about 17 ft (Text continuation).

## Match decision

Chosen 96005301 score 37.6 dist 2.4m area 95.4m2, rectangular palazzo plan on Hope St frontage. Margin over next is small, so identity is flagged assumptive/moderate: rejected e3b01545 (score 34.9, 5.1m, irregular plan east/south) as the attached modern YMCA/annex fabric described in Section 7, and 3a939657/ada176b6/5ed3fe87 as neighbouring houses. Footprint 11.6x8.4m is smaller than the roughly 46x32ft building reported elsewhere, an ML/OSM under-read noted as a gap. Anchor = footprint ring vertex-mean (-71.274791, 41.66626975),
never the NRHP point (-71.27477144599999, 41.666212474000076).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.6m from two tall stories (17ft upper ceiling) in photo; hip ridge 10.4m, rear chimney 11.0m. Overture height 5.67m rejected as ML under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is not modelled.

## Stage-5 fix round (judge HELD, 2.90)

Addressed largest discrepancy first: footprint frontage (8.4 m) is too small
for the documented palazzo (~46x32 ft reported). GERS/footprint/anchor
unchanged; massing rooted on the footprint centre and widened partway toward
documented size to an 11.2 m front x 10.0 m deep block — still short of the
~14.0 m documented front, gap noted honestly rather than stretching fully
beyond the footprint. Wall material now actually renders deep red brick
(light brick texture + wall baseColorFactor; previously texture-only wall
fell back to beige in renders), granite base grey and raised/plinth-like,
sandstone belt/entablature trim greyish-brown. Centre arch window behind the
door removed (one arched doorway), iron bars added to flanking first-floor
windows, torchere globes on the piers, blind recesses on side/rear lower
bays (positions inferred — text says only "some blind recesses"), hip
lowered/flattened (ridge 9.7 m) behind a stronger projecting entablature/
cornice. Regression check vs stage-3: regular 3+3 arch rhythm kept, no
dormer/spire/finial invented, one rear chimney. Unimplemented: footprint
rematch against latest Overture/annex candidate (identity remains
assumptive/moderate as flagged above; no new footprint evidence in hand, and
GERS was not to be changed this round). Verified `uv run python sculpt.py`
exit 0, `rounds/stage-5.gltf` = candidate, rendered and compared with
stage-3 and nomination photo p.1. Front-matter quality/status untouched.

## Judge reviews

# Judge — 72000015 Bristol Customshouse and Post Office (independent, did not sculpt)
Final scores: 3/3.5/3/2.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Footprint/frontage too small and narrow (11.6x8.4 m, 8.4 m front) for the documented palazzo, so the 3+3 arches are squeezed onto a tall narrow block unlike the broad photo front.
footprintProblem: too-small

## Per-category justification
- Massing/roof 3: Rectangular two-storey palazzo, belt/cornice bands and low hip are present, but proportions read tall/narrow; hip (8.6->10.4 m) is more prominent than the photo's low roof behind a heavy entablature, and no raised granite base/plinth is legible.
- Openings/bays 3.5: Correct 3 arched openings per floor on front, regular rhythm, centre door, side/rear arches; centre door is overlaid on a full arch window (double opening), side 3-bay rhythm and rear 2-bay are inferred, some blind recesses in text are not shown.
- Features 3: Shallow balcony on brackets, belt course, cornice, steps, rear chimney and torchere blocks present; balcony/cornice ornament is coarse pale banding, iron bars/fence and arch moldings barely read, no signage (correctly not invented).
- Materials/color 2.5: Rendered walls are pale beige, not the documented deep red brick; granite base reads as a black band, sandstone trim is cream. Brick texture does not carry the colour.
- Footprint fit 2.5: README itself notes 95.4 m2 / 11.6x8.4 m is smaller than the reported ~46x32 ft building; front width is the main distortion.

## Identity / regression-detail
Assumptive/moderate identity explicitly flagged in README (score 37.6 vs 34.9 annex candidate) — not proven wrong, but anchor unverified and footprint under-read. Window regularity is good (no irregular/complexity regression); silhouette has one rear chimney, no dormer (correct, dormer gone), no spire/finial/statue invented.

## Concrete fix instructions
1. Re-check/rematch footprint against latest Overture and the annex candidate; if this GERS stands, document why frontage is 8.4 m or widen massing only with evidence — do not silently stretch beyond footprint.
2. Make wall material actually deep red brick in the rendered GLTF (baseColor/texture), granite base grey, sandstone arch/belt trim greyish-brown.
3. Remove the arch window behind the centre door; keep one arched doorway. Add blind recesses on side/rear where text says, iron bars on flanking windows.
4. Lower/flatten hip visual weight and strengthen entablature/cornice projection relative to roof.

## Re-judge stage-5 (independent, did not sculpt or fix)
Re-judge scores: 3.5/4/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Frontage still short of the documented ~46 ft front (model 11.2 m, widened partway from the 8.4 m footprint front) and identity remains assumptive/moderate with no footprint rematch; entablature/belt banding also reads fragmented/coarse in the render.
footprintProblem: too-small

Justification: Massing 3.5 — two-storey palazzo proportions much closer to the photo, hip lowered behind a stronger projecting entablature, raised granite plinth legible; still narrower than documented. Openings 4 — regular 3+3 arches, single centre arched doorway (double-opening gone), iron bars on flanking windows, blind recesses side/rear (positions inferred). Features 3.5 — balcony on brackets with rail, belt course, torchere globes, steps, one rear chimney; ornament coarse, no dormer/spire invented. Materials 3.5 — walls now render deep red brick, granite base grey, sandstone trim greyish-brown; red is flat/saturated and trim pale. Footprint 3 — compromise widening beyond the 95.4 m2 footprint toward documented size is honest and noted, but outline/frontage mismatch and assumptive identity remain.
Prior discrepancy fixed? Partially — colour, centre-door, bars/blind recesses, hip/entablature fixed; footprint frontage only partway, rematch not done.
Regressions vs stage-3: None material; arch rhythm regular, no added complexity without evidence. Render band fragmentation is a painter-sort legibility issue also present at stage-3, not new geometry. Candidate verified identical to rounds/stage-5.gltf; rendered rejudge-render.png and compared with stage-3 and nomination photo p.1.
