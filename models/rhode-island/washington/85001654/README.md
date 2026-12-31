---
nrhp_ref: '85001654'
name: Gardner, Ezekial, House
state: rhode-island
county: Washington
city: North Kingstown
address: 297 Pendar Rd.
gers_id: e04c42ec-d97d-47b7-829b-d6bf5be7ea85
overture_version: 4
status: held
lon: -71.47688935417
lat: 41.52967435
eave_height_m: 3.0
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001654.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001654.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001654
sculpt: sculpt.py
anchor:
  lon: -71.47688935417
  lat: 41.52967435
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000000e982c9386de51c064b2b8ffc8c34440394b242c85de51c06f46cd57c9c344406fd4af1985de51c0d59bacacc8c344406f641ef983de51c04038faf3c8c34440f830202084de51c0aa44d95bcac344409fd1b1de83de51c0b67cc96bcac34440c87e710484de51c0aa108fc4cbc34440abc486b883de51c08c811a63ccc344409fd1b1de83de51c067d311c0cdc3444016bdf84784de51c0e4da5031cec344408d35125784de51c0a8d60cbacec344408d07003384de51c00d1247c3cec344408730236184de51c07e7f3969d0c34440875e358584de51c01844ff5fd0c344402756fc9584de51c07d3782f9d0c34440d9f7979386de51c0ddb5847cd0c3444044f3a55c86de51c09c700a86cec344403711a22188de51c0dea74f17cec34440ead21ade87de51c0f7dbe8adcbc34440c72de6e786de51c0d3bd4eeacbc3444056a3b2bc86de51c0fe42345fcac344400937195586de51c06fb65e78cac344405602733e86de51c0d4dd2ba9c9c344401ad01ca386de51c0636a0190c9c344400e982c9386de51c064b2b8ffc8c34440
  bbox:
  - -71.4770588
  - 41.5295616
  - -71.4767896
  - 41.5298149
publishable: false
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
review_status: stage-7 fix round applied per JUDGE.md stage-5 re-judge; awaiting independent
  re-judge; no score claimed
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e26ff035-60f1-4a50-910a-7453d9559172
  judge_agent: 60d3e22d-f2c7-40f9-9681-fcce2b84390e
  fix_agent: 1e2fe4d7-3374-4cd2-89ae-d9df5eaa676c
  rejudge_agent: 964b8291-84bd-4442-9f26-91dda58e00ee
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001654 — Gardner, Ezekial, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- Mid-18th-century 1.5-storey south-facing house, tall gambrel roof over one-storey base, dormers north, central-chimney five-room plan, front door with sidelights centred in clapboarded five-bay facade of original section, one-storey gable wing west about 1800 (Section 7).
- Early-20th-century barn/garage west in Colonial Revival style repeats gambrel roof. Photo p.1 viewed: white clapboard, gambrel main right, lower west wing left, two brick chimneys.

## Match decision

Polygon candidates all score 30.0: chosen nearest e04c42ec dist 74.5m area 387.7m2 as merged house/wing/barn footprint; rejected aef5145b (506.6m2) and 4c940e24 (317.8m2, 126.7m) as other farm masses within 97-acre polygon. Identity: complex/merged, held.
Chosen GERS e04c42ec-d97d-47b7-829b-d6bf5be7ea85 (Overture version 4, score 30.0,
dist 74.5m, area 387.7m2). Anchor = footprint ring vertex-mean
(-71.47688935417, 41.52967435000), never the NRHP point (-71.47589961569196, 41.52981170349853).
Mapillary panorama search around the NRHP point returned no coverage, so no
Mapillary imagery was used and no Mapillary attribution applies.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.0m/gambrel ridge 6.6m from 1.5 storeys and photo; Overture ML height 6.18m supports ridge scale.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering, if any, is a plain band, not modelled text.

## Stage-5 fix round (per JUDGE.md concrete fixes)

Barn reduced and detailed as secondary mass (paired panelled doors with
panel lines, windows all faces, gambrel trim); main gambrel steepened;
centred front door given sidelights; north dormers rebuilt readable;
clapboard whitened, chimneys brick. Merged-footprint house/barn positions
remain assumptive within the large polygon, unverified on aerial/ground.
Tranche-wide: long walls/roof slopes segmented into bays and opening planes
offset proud of walls so regular sash no longer bowtie-triangulates in
painter-sorted renders; accent colour no longer misused for chimneys/
foundations (glazing uses roof-dark). Verified: `uv run python sculpt.py`
exit 0, `rounds/stage-5.gltf` hash matches `candidate.gltf`, `render.png`
(z-buffer, principal facade) viewed against nomination photo. Status held,
publishable false, no scores.

## Stage-7 fix round (per JUDGE.md stage-5 re-judge)

Barn loft windows relocated off the south/north gambrel roof slopes onto
the east/west gambrel gable-end walls; main gambrel break strengthened
(lower ~58 degrees / upper ~28 degrees, was ~42-44 degrees both) and barn
gambrel likewise (~55/~26 degrees), eaves/ridges, footprint, GERS and
anchor unchanged. Merged house/wing/barn identity remains assumptive and
unverified, held — not resolved here.
Stage-5 panelization, opening offsets and base colours otherwise kept.
Verified: `uv run python sculpt.py` exit 0, `rounds/stage-7.gltf` hash
matches `candidate.gltf`, `render.png` (z-buffer, principal facade) viewed
against nomination photo. Status held, publishable false, no scores.

## Judge reviews

# Judge — 85001654 Gardner, Ezekial, House

Final scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Merged house/wing/barn footprint is modelled with an oversized blank gambrel barn rivalling the house, while the house's tall gambrel and five-bay front read weakly.
footprintProblem: one-of-several

Independent critical judge (did not sculpt); nomination Section 7 text and main photo(s) in cache-washington-6 viewed, render.png viewed. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Categories: massing/openings/features/materials/footprint.

## Justification
- Massing 3: Gambrel main, one-storey west wing and separate gambrel barn attempt Section 7/photo (gambrel right, lower wing left, two chimneys); barn mass is too big/blank and detached-looking, main gambrel too shallow.
- Openings 3: Five-bay front, west-wing windows/door and north dormers coded; render shows sparse bowtie openings and barn doors as a single slit.
- Features 3: Two brick chimneys and north dormers present; front-door sidelights absent, dormers not legible.
- Materials 3: White clapboard plausible but renders beige; barn same palette with no Colonial Revival detail.
- Footprint 2: README: merged 387.7 m2 footprint 74.5 m from point within 97-acre polygon, identity assumptive — flagged.

## Regression / detail pass
Over-complication by inclusion: barn added at full scale without openings/detail, diluting house identity; regular five-bay front bowtie-shaded.

## Concrete fixes
1. Reduce/detail barn or label it secondary; add its doors/windows and gambrel trim.
2. Steepen main gambrel, add sidelights to centred front door, make north dormers readable.
3. Whiten clapboard; fix window shading.
4. Verify merged-footprint identity/positions of house vs barn on aerial/ground.

## Independent re-judge — stage-5
Re-judge scores: 3/3.5/3/3.5/2 = 3.0
Verdict: HELD
Largest discrepancy: The merged house/wing/barn footprint identity is assumptive within the 97-acre polygon, and the barn still looms behind the house with a window floating on its roof slope.
footprintProblem: one-of-several

Justification: Hash verified candidate.gltf == rounds/stage-5.gltf. Massing 3: gambrel main (steepened since stage-3, though the gambrel break is still faint and it reads near-gable), one-storey west wing and secondary gambrel barn attempt Section 7/photo (gambrel right, lower wing left, two chimneys); barn reduced but still rivals the house from this angle. Openings 3.5: five-bay south front reads regularly with sidelights at the centred door (Section 7), bowtie fixed; north dormers rebuilt but not visible in the south render, and one barn window sits on the roof slope — a placement regression. Features 3: two brick chimneys, panelled barn doors with panel lines and gambrel trim added; barn Colonial Revival detail still thin. Materials 3.5: clapboard whitened toward the photo's white, chimneys brick; foundation renders near-black. Footprint 2: merged 387.7 m2 footprint 74.5 m from the point, house/barn positions assumptive and unverified on aerial/ground (README), so HELD on identity. No other over-complication.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/2 = 3.2
Verdict: HELD
Largest discrepancy: The merged house/wing/barn footprint identity is assumptive within the 97-acre polygon, with house and barn positions unverified.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Hash verified candidate.gltf == rounds/stage-7.gltf. Massing 3.5: both gambrel fixes are verified — the main house's tall gambrel break (steep lower, shallow upper) and the barn's gambrel now read clearly, with the one-storey west wing subordinate as in Section 7/photo, though the barn still looms behind and rivals the house from this angle. Openings 3.5: five-bay south front reads regularly with sidelights at the centred door, and the barn-window fix is verified — loft windows now sit on the gambrel gable-end walls, none floating on a roof slope as at stage-5; north dormers are not visible in the south render. Features 3.5: two brick chimneys, panelled barn doors and gambrel trim are present, though barn Colonial Revival detail remains thin. Materials 3.5: whitened clapboard toward the photo's white with brick chimneys; foundation renders near-black and gable ends split grey/white two-tone. Footprint 2: merged 387.7 m2 footprint 74.5 m from the point, positions assumptive and unverified on aerial/ground (README), so HELD on identity. No regression versus stage-5.
