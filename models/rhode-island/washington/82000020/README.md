---
nrhp_ref: '82000020'
name: Perry, Commodore Oliver, Farm
state: rhode-island
county: Washington
city: South Kingstown
address: 184 Post Rd.
gers_id: 03c6394f-aec9-4e99-8554-67c586b42125
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.53068416818182
lat: 41.41906462272727
eave_height_m: 3.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000020.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000020.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000020
sculpt: sculpt.py
anchor:
  lon: -71.53068416818182
  lat: 41.41906462272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000006577dc4bf5e151c0fade9513a3b54440053ef5fef5e151c0a1db4b1aa3b54440dbbe47fdf5e151c0e226fe83a3b5444052efa99cf6e151c0f463dd89a3b544407c6e579ef6e151c0b2182b20a3b5444046860b2ff7e151c030963325a3b54440f98c9f21f7e151c075ac527aa6b54440521dbcc0f6e151c022aef776a6b54440644392b4f6e151c0af2e5d77a9b54440450da661f8e151c091e79f85a9b544409f27f96cf8e151c0518eb8b6a6b54440751b79c5f8e151c0a58c13baa6b544407b3771cdf8e151c0cf87c2c2a4b5444034a2b437f8e151c0be4ae3bca4b54440ab1ace46f8e151c07eaf7cf1a0b54440ed99ca47f7e151c0197442e8a0b544404cb90c49f7e151c013e51c86a0b54440e827e66af5e151c072ed5575a0b54440bea83869f5e151c0787c7bd7a0b54440428d8c1ff4e151c05402bdcba0b54440b3d2a414f4e151c006a1bc8fa3b544407198c349f5e151c0945ba49aa3b544406577dc4bf5e151c0fade9513a3b54440
  bbox:
  - -71.5308107
  - 41.4189593
  - -71.5305225
  - 41.4192359
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 26ede3a7-b6a4-4a53-a66f-be93219a1f87
  judge_agent: e8814abe-073c-426b-b15c-bb38d17e31d8
  fix_agent: 754d2f64-32f4-4d73-b5f5-e280c3acf980
  rejudge_agent: 9bdb5fee-a06b-47ac-ae52-3fbd818435a0
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000020 — Perry, Commodore Oliver, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`,
cache render-82000020.png) and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Farmhouse: picturesque 1.5-storey gambrel-roof shingle-clad dwelling, massive stone centre chimney, three-room main block, one-storey gable ell complex extending northerly from west side (1860s section, 1920s/1950s north wing, c.1971 solarium south of 1860s ell with sliding plate-glass walls). Barn/guest house west, caretaker house and outbuildings nearby not modelled.
- North and south main sides each central entrance flanked by asymmetrically spaced windows; south doorway five-light transom originally main; north plain doorway + gabled dormer through eaves are 1950s. Site/floor plans and photos viewed: main house east of barn, caretaker south-west, gambrel mass with centre chimney.

## Match decision

Matches candidates polygon-overlap-only (scores 30/25.2). Chosen by reassignment 03c6394f v2, area ~349 m2, footprint shape = south main block + north ell complex, at published 41.41889,-71.53056, converging with site plan (barn abc36cb9 west, caretaker e949ab8f/8a985715 southwest rejected as outbuildings). Partial-complex, held.
Chosen GERS 03c6394f-aec9-4e99-8554-67c586b42125 (Overture version 2, area 355.9 m2,
height 3.350026845932007, sources ['OpenStreetMap', 'Microsoft ML Buildings']).
Anchor = footprint ring vertex-mean (-71.53068416818182, 41.41906462272727), never the NRHP
point (-71.53056477685955, 41.41988293462367). Candidates/matches from
rhode-island-matches.json + overture-ri-candidates.json (Overture 2026-12-16.0);
Block Island refs re-fetched same release (see match decision). Mapillary
panorama search checked where identity was in doubt; results in match
decision, no Mapillary imagery used, no attribution owed.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 3.6 m /
   total 7.2 m from documented storeys/form and photos
   (Overture height: 3.350026845932007).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text;
complex buildings outside the chosen footprint are flagged, not invented.

## Stage-5 fix (2026-12-31, fix agent; neither sculptor nor judge)

- Main block rebuilt as clear 1.5-storey gambrel with steep lower slopes, gambrel gable-end profiles and massive stone centre chimney.
- Ell complex subordinated to one storey: 1860s section gable parallel to gambrel, 1920s/1950s north wing perpendicular with garage overhead door, solarium south of 1860s ell with plate-glass walls and bubble skylights.
- Central north/south entrances with asymmetric flanking windows, south five-light transom, north gabled dormer through eaves.
- Shingle cladding throughout, stone chimney/foundations. Partial/one-of-several flag kept.
- Verification: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-5.gltf` (hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Stage-7 fix (2026-12-31, second fix iteration; neither sculptor, judge, nor stage-5 fixer)

- North ell/garage subordinated: 1860s ell and 1920s/1950s north wing eaves 2.9->2.55 m, ridges 4.35->3.65/3.55 m, with ell/garage openings lowered to match, so the wing no longer rivals the gambrel main block.
- Solarium sequence legibilised: roof lowered (2.45-3.0 m), stone base raised, trim fascia and glazing rail added, plate glass/skylights reset to the lower roof; five-light transom mullions added, north dormer enlarged, chimney slab cap replaced with stepped cap. Colours/panelization/offsets, FOOTPRINTS/GERS/anchor unchanged; identity flag (one-of-several/partial-complex) remains.
- Verification: `~/.local/bin/uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match); `render.png` re-rendered facing principal facade and visually compared with nomination photo. Status remains held, publishable false, no scores. JUDGE.md unchanged.

## Judge reviews

# Judge — 82000020 Perry, Commodore Oliver, Farm (Rhode Island, Washington County, tranche W5)

Final scores: 2.5/2.5/2.5/2.5/3 = 2.60
Verdict: HELD
Largest discrepancy: The picturesque 1.5-storey gambrel main block is flattened into low roof slabs while the one-storey ell complex behind it rises as a larger gabled block, reversing the documented hierarchy.
footprintProblem: one-of-several

Independent critical judge: README match decision, nomination Section 7 text and main photo(s) in the W5 evidence cache, and render.png were compared. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Provisional/assumptive identity is flagged where the README indicates it; verdict follows the score bar.

## Justification

- Massing 2.5/5: Section 7: gambrel-roof main block with massive stone centre chimney and a one-storey gable ell complex extending north from the west side. Render gambrel profile barely reads and the ell/garage mass dominates; solarium is indistinguishable.
- Openings 2.5/5: North and south central entrances flanked by asymmetrically spaced windows, south five-light transom, north 1950s gabled dormer through the eaves: render south windows are oversized/grouped and the north door/dormer do not read.
- Features 2.5/5: Chimney is a small pale block, not massive stone; solarium sliding plate-glass walls and bubble skylights absent; garage overhead door not shown.
- Materials 2.5/5: Beige walls and uniform dark roofs versus shingle-clad dwelling in text/photo; no stone chimney material.
- Footprint 3/5: Reassigned footprint shape (south main block + north ell) converges with the site plan, but identity is partial-complex: barn/guest house, caretaker house and outbuildings unmodelled, hence one-of-several.

## Regression / detail pass

Gambrel silhouette simplified toward a hip/low slab (silhouette-detail loss). Asymmetric window spacing regularised into grouped oversized units on the south front.

## Concrete fixes

1. Rebuild the main block as a clear 1.5-storey gambrel with steep lower slope and massive stone centre chimney.
2. Subordinate the ell complex to one storey: 1860s section parallel to the gambrel, 1920s/1950s north wing perpendicular, solarium with plate-glass walls south of the 1860s ell.
3. Restore central north/south entrances with asymmetric flanking windows, south five-light transom and north gabled dormer through the eaves.
4. Apply shingle cladding throughout and stone to the chimney.
5. Keep one-of-several/partial flag until barn/caretaker/outbuildings are modelled or explicitly scoped out.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: The north ell/garage wing behind still rivals the gambrel main block in bulk, and the solarium/ell sequence is not legible.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: 1.5-storey gambrel main block with steep lower slopes and massive stone centre chimney now dominates the foreground, hierarchy largely restored vs stage-3. Openings 3.5: central entrance with flanking windows and gable-end windows read; documented asymmetry and five-light transom are faint. Features 3: chimney is a boxy grey mass with slab cap; north dormer, solarium plate glass and skylights not legible in this view. Materials 3: shingle cladding and stone chimney/foundation tones plausible but uniform brown. Footprint 3: footprint shape converges with main block plus north ell complex at published coords, but barn/guest house, caretaker house and outbuildings unmodelled (one-of-several). Gambrel fix is a clear gain, no major regression; mean falls short of the bar.
Candidate hash verified equal to rounds/stage-5.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3/3 = 3.30
Verdict: HELD
Largest discrepancy: The barn/guest house, caretaker house and outbuildings are unmodelled, and the lowered ell/garage wing still stretches as a large roof mass behind the gambrel block.
footprintProblem: one-of-several
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: 1.5-storey gambrel main block with steep lower slopes and massive stone centre chimney dominates the foreground, and the lowered 1860s/north ell-garage eaves and ridges subordinate that wing vs stage-5, though its roof still rivals the main block in extent. Openings 3.5: central south entrance with five-light transom mullions, flanking windows and gable-end windows read; documented asymmetry remains faint. Features 3.5: stepped chimney cap replaces the slab, and the lowered solarium at the left with plate glass, fascia/rail and bubble skylight is now legible in sequence with the ell. Materials 3: shingle cladding and stone chimney/foundation tones plausible but uniform brown. Footprint 3: footprint shape converges with main block plus north ell complex at published coords, but the wider farm complex is unmodelled (one-of-several). Ell/garage subordination and solarium legibility improve on stage-5 with no regression; mean still falls short of the bar.
Candidate hash verified equal to rounds/stage-7.gltf; README, prior JUDGE.md, nomination Section 7/main photo and render.png compared fresh.
