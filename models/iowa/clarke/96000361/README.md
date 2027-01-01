---
nrhp_ref: '96000361'
name: Temple, Marcellus Luther and Julia Protzman, House
state: iowa
county: Clarke
city: Osceola
address: 502 S. Main St.
gers_id: 22fd558d-23b3-4a54-9523-4ba251c95005
status: finished
held_reason: null
footprint_problem: none
lon: -93.76605687
lat: 41.02933327
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000361.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000361.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000361
quality:
  verdict: PASS
  score: 3.50
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 4.0}
  footprint_fit: 4.0
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-7 stage-5 PASS; see JUDGE.md Re-Judge"
  footprint_problem: none
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.76605687
  lat: 41.02933327
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12.json (geometry supplied for wave)
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000a4e4d539067157c062d119bdbf8344405602733e067157c044280010c18344402dcb7cac057157c0c1a50815c18344400968c7b2057157c031410ddfc28344406c38d153097157c0d80fb1c1c2834440dd7de948097157c0861dc6a4bf834440a4e4d539067157c062d119bdbf834440
  bbox: [-93.76619720458984, 41.0292854309082, -93.7659683227539, 41.02938461303711]
publishable: true
---

# 96000361 - Temple, Marcellus Luther and Julia Protzman, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement, judged HELD), `stage-5.gltf` (fix round =
candidate, held pending re-judge). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. Regular strip-built windows throughout (no bowtie/X openings); wall
material carries `baseColorFactor`. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Status: **held, independent-judged HELD at stage 3; stage-5 fix done, held pending re-judge**. Nomination fetched cache-first (not in iowa nps-cache;
sequential paced fetch, no 429) and Section 7 read, photos viewed as noted
below; Mapillary not needed.

## Evidence (nomination description read; photos viewed)

1892 Queen Anne, 2.5-storey wood frame on brick foundation over partially raised full basement, cross-gabled asphalt roof, asymmetrical massing, fish-scale shingles in gables, tall chimney with decorative inset panels, porches with grillework/curvilinear trim/turned balustrades. East facade: three vertical bays, recessed middle, left recessed porch, right pedimented projecting dormer (3 windows) over extended porch (3 windows), top gable with bracketed hood, lattice and semicircular small-paned window. South facade: large gable, upper sash bordered by small lights in fish-scale, three windows beneath and one each side, gabled porch. Horizontal wood siding. Photos: east, south, north, west elevations and porch detail; noncontributing garage not modelled.

## Match decision / footprintProblem

Index candidate kept: point at north edge of 18.7x10.9 m L-shaped footprint (182 m2), east projection + SE porch notch matches east-bay/porch plan and corner-lot orientation (east facade to Main St). No reassignment; footprintProblem none. Anchor vertex-mean, unverified.

## Stages

1. Massing: footprint-locked volumes/roofs/towers/porches as evidenced.
2. Openings/features: regular rectangular/arched openings at documented bay counts.
3. Materials/refinement: bands/cornice/coursing/trim, palette below. Judged HELD (see JUDGE.md).
5. Fix round addressing judge's largest discrepancy (regular windows kept, wall `baseColorFactor` kept): east gable fish-scale rows + lattice fields, bracketed hood over enlarged semicircular small-paned window, pediment/entablature over dormer 3 windows, denser turned balusters + porch grillework frieze, south-porch balustrade, ridge caps separating cross-gable planes. Candidate = stage 5 (`rounds/stage-5.gltf`), held pending independent re-judge; scores above are stage-3 judge scores, not re-judged.

## Palette / heights

Warm tan siding (B/W photos; colour unverified), dark asphalt roof, white trim, brick foundation/chimney. Eave 7.2 m, total 10.6 m (photo proportion). Wall [0.82, 0.74, 0.6, 1] (baseColorFactor set, texture clapboard), roof [0.3, 0.27, 0.25, 1], accent [0.18, 0.24, 0.3, 1].

## Gaps

- Paint colour unverified from B/W photos; porch grillework/lattice simplified to trim/brackets; interior not modelled.
- Independent judge complete 2026-12-31 (see JUDGE.md); footprint verdict confirmed by judge.

## Independent judge (2026-12-31, did not sculpt)

**HELD** mean 3.40 — massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 4.0; footprint_problem `none`. Largest discrepancy: East identity gable is simplified: fish-scale field, lattice/bracketed hood and semicircular small-paned window barely read, and porch grillework/curvilinear trim/turned balustrades are token rails; roof planes merge so cross-gabled asymmetry is weaker than photos. Full review in `JUDGE.md`.

## Stage-5 fix (2026-12-31, held pending re-judge)

East gable fish-scale rows + lattice fields, bracketed hood over enlarged semicircular small-paned window, pediment/entablature over dormer 3 windows, denser turned balusters + porch grillework frieze, south-porch balustrade, ridge caps separating cross-gable planes. Regular strip-built windows throughout (no bowtie/X/irregular-overlap regression); wall material carries `baseColorFactor`. Render `render.png` regenerated from stage-5 candidate. Not re-judged yet; verdict/scores remain stage-3 HELD.

## Independent re-judge — stage 5 (2026-12-31, did not sculpt)

Verdict **PASS**, mean 3.50 (massing/roof 3.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 4.0); status `finished`, publishable: true, footprint_problem: none. Prior stage-3 mean 3.40. See JUDGE.md Re-Judge for critique/fixes. No sculpt edits made by re-judge.
