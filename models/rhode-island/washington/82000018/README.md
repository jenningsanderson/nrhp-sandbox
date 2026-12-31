---
nrhp_ref: '82000018'
name: Gardencourt
state: rhode-island
county: Washington
city: Narragansett
address: 10 Gibson Ave.
gers_id: 9af01d44-498f-42fa-a3e7-569b1ae0de98
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.46010337272727
lat: 41.42249058181818
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000018.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000018.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000018
sculpt: sculpt.py
anchor:
  lon: -71.46010337272727
  lat: 41.42249058181818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000006bf5300f74dd51c00fd253e410b6444059e6632d74dd51c0f8d73c5810b64440309b00c372dd51c0e0af13a80fb6444048c6c5ac72dd51c0cefc6a0e10b644403d635fb271dd51c08179c8940fb644406d5dc53d71dd51c02d2d7eae11b644404320973872dd51c07ab0202812b64440a8d19ad571dd51c0558c4ef113b64440c6ede1dc70dd51c00809ac7713b644406111685570dd51c0bf5076e915b644401f1f3efa70dd51c08f28fe3916b64440d20ec9da70dd51c024a01dcb16b644406786e86b71dd51c08f3c6b1217b64440ea08e06671dd51c0adb13a2817b64440fb2b1a2172dd51c07784d38217b64440ae49b72572dd51c0c44f2d6c17b644402b68ffa872dd51c0f42feeab17b64440e3fdb8fd72dd51c072b32e2416b644407e1ea33c73dd51c060a4614216b644407259e08673dd51c06c109ce914b64440b35f77ba73dd51c0dd83c60215b64440ad29da6674dd51c02151b2e611b644406bf5300f74dd51c00fd253e410b64440
  bbox:
  - -71.4602296
  - 41.4223505
  - -71.4599813
  - 41.4225974
publishable: false
footprint_problem: unsure-match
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
  sculptor_agent: 26ede3a7-b6a4-4a53-a66f-be93219a1f87
  judge_agent: e8814abe-073c-426b-b15c-bb38d17e31d8
  fix_agent: 1b0786b8-22cf-4794-8bd7-2961e7eed280
  rejudge_agent: 594b5d35-f0c6-49a5-ab82-d58d58f87b50
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000018 — Gardencourt

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`,
cache render-82000018.png) and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- c.1888 William Gibbons Preston Shingle Style, 2.5 storeys, far back from street; fieldstone ground-floor walls, dark-stained shingles above; gable roof sweeps down east to cover veranda (now enclosed), small eyebrow window and polygonal dormer in east slope, polygonal dormer centred west slope with small pavilion south of it; north gable overhangs truncated corners of two lower floors; two-storey shingled service wing attached south (later). Garage/caretaker near street not modelled.
- Photo 1 viewed: east veranda with stone base, steep shingled gable, polygonal dormer, eyebrow, north gable overhang.

## Match decision

Candidate 9af01d44 score 30.3, dist 9.7 m, area ~324 m2, height 6.80 m, elongated N-S footprint east/deep on lot converging with house+service wing; assumptive (score <34, margin small vs dc9b31e1 366.7 m2 west/northwest, likely 1987 Gibson Court condominium building now surrounding Gardencourt), held. Mapillary 300 m: 0 panoramas.
Chosen GERS 9af01d44-498f-42fa-a3e7-569b1ae0de98 (Overture version 4, area 330.5 m2,
height 6.804747581481934, sources ['OpenStreetMap', 'Microsoft ML Buildings']).
Anchor = footprint ring vertex-mean (-71.46010337272727, 41.42249058181818), never the NRHP
point (-71.46025915899997, 41.42259995100005). Candidates/matches from
rhode-island-matches.json + overture-ri-candidates.json (Overture 2026-12-16.0);
Block Island refs re-fetched same release (see match decision). Mapillary
panorama search checked where identity was in doubt; results in match
decision, no Mapillary imagery used, no attribution owed.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 7.6 m /
   total 11.2 m from documented storeys/form and photos
   (Overture height: 6.804747581481934).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text;
complex buildings outside the chosen footprint are flagged, not invented.

## Stage-5 fix (2026-12-31, fix agent; neither sculptor nor judge)

- Massing recomposed: main 2.5-storey gable block first, east slope sweeping continuously down over enclosed veranda, north gable overhanging truncated corners, service wing subordinate to south.
- Polygonal dormer + eyebrow window in east slope; polygonal dormer centred in west slope with small pavilion south of it.
- Fieldstone ground-floor walls (main, veranda base, service wing) and dark-stained shingle upper walls/roof, explicit base colours.
- Large regularly placed windows and veranda glazing/door restored.
- Judge fix 5 (verify footprint is Gardencourt not condominium) NOT applied from cache alone; remains held.
- Verification: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Stage-7 fix (2026-12-31, second fix iteration; neither sculptor, judge, nor stage-5 fixer)

- East sweep eave raised 3.45->4.3 m and enclosed veranda heightened to match, with an eave fascia separating roof from glazing; veranda glazing made full-height (1.3-3.95 m) with trim mullion posts and transom rail, veranda door heightened. The sweep no longer swallows the veranda as a near-ground dark slab.
- East polygonal dormer enlarged and set proud of the sweep with angled cheeks, front face and trim frame; eyebrow window set proud with trim frame and hood; west polygonal dormer enlarged. Colours/panelization/offsets, FOOTPRINTS/GERS/anchor unchanged; identity flag (unsure-match/assumptive) remains.
- Verification: `~/.local/bin/uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Stage-9 fix (2026-12-31, final fix iteration; neither sculptor nor judge)

- East dormer rebuilt with a true polygonal (half-octagon) plan -- angled cheeks, front face, sashes on the front and both angled faces, eave trim following the polygon -- and a faceted polygonal roof fanning to a single apex, replacing the gabled dormer body that read as gabled at stage-7; west dormer rebuilt the same way, mirrored. Colours/panelization, FOOTPRINTS/GERS/anchor unchanged; identity flag (unsure-match/assumptive) remains.
- Verification: `~/.local/bin/uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Judge reviews

# Judge — 82000018 Gardencourt (Rhode Island, Washington County, tranche W5)

Final scores: 2.5/2/2.5/2/2.5 = 2.30
Verdict: HELD
Largest discrepancy: A blank, hip-roofed service-wing block dominates the foreground while the documented fieldstone ground floor, dark shingles, sweeping east veranda roof, eyebrow and polygonal dormers are absent or token.
footprintProblem: unsure-match

Independent critical judge: README match decision, nomination Section 7 text and main photo(s) in the W5 evidence cache, and render.png were compared. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Provisional/assumptive identity is flagged where the README indicates it; verdict follows the score bar.

## Justification

- Massing 2.5/5: Section 7/Photo 1 show a 2.5-storey Shingle Style house whose gable sweeps down east over an enclosed veranda, north gable overhanging truncated corners, with a two-storey service wing south. The render is a jumble of beige blocks; the wing overwhelms the main house and the veranda sweep does not read.
- Openings 2/5: Windows are sparse, tiny and irregularly placed versus the large windows/doors and veranda glazing in the photo; eyebrow window missing, polygonal dormers barely suggested.
- Features 2.5/5: A dormer and chimney exist, but truncated-corner overhang, west polygonal dormer with pavilion south of it, and veranda are not legible.
- Materials 2/5: No fieldstone ground floor and no dark-stained shingles above; everything is pale beige with dark roofs, inverting the documented material contrast.
- Footprint 2.5/5: Assumptive match (score <34, small margin over a likely condominium footprint) per README; garage/caretaker unmodelled.

## Regression / detail pass

Over-complicated massing with under-detailed surfaces: multiple intersecting roofs without the documented dormer/eyebrow/veranda logic. Regular large openings were made small and irregular.

## Concrete fixes

1. Recompose massing: main 2.5-storey gable block first, east roof sweeping down over the enclosed veranda, north gable overhanging truncated corners, service wing subordinate to the south.
2. Add eyebrow window and polygonal dormer in the east slope; polygonal dormer centred in the west slope with small pavilion south of it.
3. Apply fieldstone ground-floor walls and dark-stained shingle upper walls/roof.
4. Restore large, regularly placed windows and veranda glazing/door as in Photo 1.
5. Verify the assumptive footprint is Gardencourt and not the surrounding condominium building.

## Independent re-judge — stage-5
Re-judge scores: 3/3/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: The sweeping east roof becomes a near-ground dark slab that swallows the veranda, eyebrow and polygonal dormer that define Gardencourt's east elevation.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3: 2.5-storey main block, north gable and subordinate south service wing present, but east slope over the enclosed veranda is exaggerated into a monolithic dark plane. Openings 3: veranda glazing/door and regular large windows restored, yet partly buried under the roof slab. Features 2.5: dormer reads as a small gabled box, not polygonal; eyebrow window and truncated-corner overhang not legible. Materials 3: dark-stained shingle above and stone-toned ground floor now explicit, but stone is a flat tan band and shingle near-black. Footprint 2.5: assumptive elongated footprint with nearby condominium alternative, garage/caretaker unmodelled (unsure-match). Stone/dark-shingle and veranda fixes improve on stage-3, but roof over-complication is a partial regression.
Candidate hash verified equal to rounds/stage-5.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: The assumptive footprint could still be the surrounding condominium building rather than Gardencourt, so identity is unverified.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: 2.5-storey main block, north gable and subordinate south service wing present, and the raised east sweep now clears the enclosed veranda instead of swallowing it as a near-ground dark slab at stage-5, closer to the east-elevation photo. Openings 3.5: full-height veranda glazing with mullions/transom, veranda door and regular large windows are legible. Features 3: enlarged east dormer and eyebrow are now visible with trim, but the dormer reads gabled rather than polygonal and the truncated-corner overhang remains faint. Materials 3: dark-stained shingle above and stone-toned ground floor explicit, though stone is a flat tan band and shingle near-black. Footprint 2.5: assumptive elongated footprint with nearby condominium alternative, garage/caretaker unmodelled (unsure-match). Sweep/veranda/dormer fixes improve on stage-5 with no regression; identity and dormer form keep it below the bar.
Candidate hash verified equal to rounds/stage-7.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.

## Independent re-judge — stage-9
Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: The assumptive footprint could still be the surrounding condominium building rather than Gardencourt, so identity is unverified.
footprintProblem: unsure-match
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: 2.5-storey main block, north gable and subordinate south service wing present, and the raised east sweep clears the enclosed veranda, closer to the east-elevation photo. Openings 3.5: full-height veranda glazing with mullions/transom, veranda door and regular large windows are legible, with sashes now on the dormer's front and both angled faces. Features 3.5: east dormer is now truly polygonal — half-octagon plan with angled cheeks, eave trim following the polygon and a faceted roof fanning to a single apex, matching the east photo instead of reading gabled as at stage-7 (west dormer rebuilt the same way, mirrored, not visible in this render); eyebrow and truncated-corner overhang remain faint. Materials 3: dark-stained shingle above and stone-toned ground floor explicit, though stone is a flat tan band and shingle near-black. Footprint 2.5: assumptive elongated footprint with nearby condominium alternative, garage/caretaker unmodelled (unsure-match). Polygonal-dormer fix improves on stage-7 with no regression; identity keeps it below the bar.
Candidate hash verified equal to rounds/stage-9.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.
