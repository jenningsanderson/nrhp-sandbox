---
nrhp_ref: '83000006'
name: US Weather Bureau Station
state: rhode-island
county: Washington
city: New Shoreham
address: Beach Ave.
gers_id: 81058880-524f-410b-8630-bfef3aeb5b3f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.57065903333334
lat: 41.1781467
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000006.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000006.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000006
sculpt: sculpt.py
anchor:
  lon: -71.57065903333334
  lat: 41.1781467
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000002cae3b2787e451c0ae7fd767ce96444020d26f5f87e451c0317898f6cd964440038e4ea786e451c0979f6527cd964440e55d9ac786e451c0d3ffcde6cc9644407a4e1f2686e451c0d3197332cc9644405d97d01385e451c0e0b3bffdca96444098254bf784e451c06897ca36cb964440d4298f6e84e451c003a4479dca96444034a891f183e451c098a59d9acb964440462d286783e451c032daf4b1cc9644403aad80e783e451c032923d42cd964440bd186fd083e451c02cbb6070cd964440031ebd8685e451c07205ca5ccf964440d3b029a185e451c0d2dff027cf9644404a0f9e6486e451c09032e202d0964440d3f2a89d86e451c07e6bcc90cf964440264d28e986e451c0cbc05ce6cf9644405ba5057987e451c0a2d11dc4ce9644402cae3b2787e451c0ae7fd767ce964440
  bbox:
  - -71.5707686
  - 41.1780583
  - -71.5705202
  - 41.178223
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.0
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 26ede3a7-b6a4-4a53-a66f-be93219a1f87
  judge_agent: e8814abe-073c-426b-b15c-bb38d17e31d8
  fix_agent: 92c236c4-d673-4d09-aa4e-312005c4aee2
  rejudge_agent: 6f9d8e88-916b-452d-ace8-37d5c0d03d92
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000006 — US Weather Bureau Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`,
cache render-83000006.png) and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1903 Neoclassical former Weather Bureau: stark white block on red brick base, projecting cornice and parapet, two storeys, three bays wide, flat roof, high basement, frame originally clapboard replaced white asbestos shingles 1947.
- Single-storey portico on paired Doric columns and shallow pedimented central pavilion across southerly facade; channeled corner pilasters, full entablature, eared tablet in frieze; 12/1 sash with cornice moldings; central paneled oak door with large window and transom. Instrument/signal towers removed, flagpole remains. Photo 1 viewed from southeast: portico front left, easterly elevation right, parapet/balustrade, brick base.

## Match decision

No candidates in matches file (Block Island fetch cutoff, see 82000016). From re-fetched Overture Block Island: chosen 81058880 v2, area ~193 m2, ~11 m from published coords 41.17806,-71.57056, diagonal footprint matching Beach Avenue orientation; merged/oversize vs near-cubical block (porch/additions in footprint), identity provisional, held. Rejected c861215d southwest (255 m2) and smaller south cluster. Mapillary 300 m: 0 panoramas.
Chosen GERS 81058880-524f-410b-8630-bfef3aeb5b3f (Overture version 2, area 192.9 m2,
height 4.1281657218933105, sources ['OpenStreetMap', 'Microsoft ML Buildings']).
Anchor = footprint ring vertex-mean (-71.57065903333334, 41.1781467), never the NRHP
point (-71.56855934599997, 41.17660032200007). Candidates/matches from
rhode-island-matches.json + overture-ri-candidates.json (Overture 2026-12-16.0);
Block Island refs re-fetched same release (see match decision). Mapillary
panorama search checked where identity was in doubt; results in match
decision, no Mapillary imagery used, no attribution owed.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 8.6 m /
   total 9.4 m from documented storeys/form and photos
   (Overture height: 4.1281657218933105).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text;
complex buildings outside the chosen footprint are flagged, not invented.

## Stage-5 fix (2026-12-31, fix agent; neither sculptor nor judge)

- Flat roof closed inside solid projecting cornice and parapet with simple balustrade (top rail, square balusters, channeled piers); no inner-wall windows / open courtyard.
- Six 12/1 windows restored on easterly elevation (three per floor), three-bay southerly facade with central paneled oak door, large window and transom, black shutters.
- Single-storey portico strengthened: paired Doric columns, shallow pedimented central pavilion, attached brick podium/steps.
- Stark white walls, dark sash (not red), red brick base, channeled corner pilasters and eared frieze tablet.
- Judge fix 5 (separate block-only footprint) NOT applied: FOOTPRINTS/anchor unchanged; remains held too-big.
- Verification: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Judge reviews

# Judge — 83000006 US Weather Bureau Station (Rhode Island, Washington County, tranche W5)

Final scores: 3.5/2.5/3/2.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: The flat-roofed white block reads as an open courtyard: parapet/balustrade becomes lattice walls with windows on an inner wall, and the easterly elevation shows three red windows instead of six 12/1 sash.
footprintProblem: too-big

Independent critical judge: README match decision, nomination Section 7 text and main photo(s) in the W5 evidence cache, and render.png were compared. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Provisional/assumptive identity is flagged where the README indicates it; verdict follows the score bar.

## Justification

- Massing 3.5/5: Near-cubical two-storey block on a brick base with portico, parapet and flagpole matches Section 7/Photo 1 in outline, but the roof/parapet construction creates a hollow, courtyard-like top not in the building.
- Openings 2.5/5: Three bays wide, 12/1 sash with cornice moldings, central paneled oak door with large window and transom. Render side elevation has only three windows total and the front facade/door are hidden behind the portico slab; stray windows appear inside the parapet.
- Features 3/5: Paired-column portico, pedimented central pavilion, entablature/parapet and flagpole are suggested, but columns are spindly, steps detached, and channeled corner pilasters/eared frieze tablet are not legible.
- Materials 2.5/5: Stark white block on red brick base is documented; render walls are beige, windows red-brown, base only partly red. Asbestos-shingle/clapboard surface not distinguished.
- Footprint 2.5/5: Provisional, merged/oversize footprint (~193 m2, porch/additions included) versus the near-cubical block, per README; hence too-big.

## Regression / detail pass

Parapet/balustrade over-complicated into lattice walls and roof left open, creating false interior elevations. Regular 3-bay x 2-storey window rhythm made incomplete on the side elevation.

## Concrete fixes

1. Close the flat roof inside a solid projecting cornice and parapet with a simple balustrade; remove inner-wall windows.
2. Restore six 12/1 windows (three per floor) on the easterly elevation and three-bay southerly facade with central paneled door, large window and transom.
3. Strengthen the single-storey portico: paired Doric columns, shallow pedimented central pavilion, attached steps.
4. Recolour walls stark white, sash dark/white-trimmed (not red), base red brick, and add channeled corner pilasters and eared frieze tablet.
5. Separate a block-only footprint from the merged/oversize polygon or keep held as too-big.

## Independent re-judge — stage-5
Re-judge scores: 4.5/4/4/4/2.5 = 3.80
Verdict: HELD
Largest discrepancy: The merged/oversize footprint including porch and additions is larger than the near-cubical documented block.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 4.5: near-cubical two-storey block, closed flat roof inside projecting cornice/parapet with balustrade and flagpole match Section 7/Photo 1; open-courtyard error eliminated. Openings 4: six windows on the easterly elevation (three per floor) verified and three-bay southerly facade present, though central paneled door is hidden behind the portico in this view. Features 4: paired-column portico with pedimented central pavilion, attached steps, channeled corner pilasters and frieze tablet suggested. Materials 4: stark white walls, dark sash/shutters and red brick base now correct. Footprint 2.5: ~193 m2 merged/oversize polygon vs block alone (too-big), identity provisional. All stage-3 fixes landed with no regression; footprint alone fails the bar.
Candidate hash verified equal to rounds/stage-5.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.
