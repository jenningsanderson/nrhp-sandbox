---
nrhp_ref: 05000897
name: Ketchikan Federal Building
state: alaska
county: Ketchikan Gateway
city: Ketchikan
address: 648 Mission St.
gers_id: 8658e703-6b58-4de4-ba97-8ed414c2a7cd
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: too-big'
lon: -131.64277828333334
lat: 55.341506591666665
eave_height_m: 19.0
total_height_m: 19.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000897.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000897.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000897
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: too-big'
  sculptor_agent: tranche-d sculptor
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -131.64277828333334
  lat: 55.341506591666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000a3d4b9fd8d7460c0a7d887abb9ab4b40aaaa86b3917460c00e7162fec0ab4b40b25b15f2927460c093d1b7bbbdab4b4020347161937460c02350583dbbab4b404968cbb9947460c0fb52e4b5b7ab4b40ea37b819937460c0626c7c81b4ab4b400529c297937460c05191f936b3ab4b40fda8e1b6917460c0c42a3982afab4b4048c5ff1d917460c0abe23213b1ab4b409b3924b5907460c0110a0044b0ab4b40d5d6e3198f7460c0bb6fc67ab4ab4b404ee72f998f7460c091329875b5ab4b40a3d4b9fd8d7460c0a7d887abb9ab4b40
  bbox:
  - -131.643155
  - 55.3412936
  - -131.6423329
  - 55.3418272
publishable: false
---

# 05000897 - Ketchikan Federal Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/3.5/4.0/2.5), footprintProblem `too-big`.

## Evidence (nomination Section 7, read; Photos viewed)

- "six-story L-shaped structure. The main section measures 50 by 117 feet. A single story wing on the northwest side of the facade measures 49 by 51 feet"
- "flat, plane-like surfaces, no ornamentation, a flat roof, and large window openings"
- Materials: foundation steel piles/concrete, roof concrete, walls cast-in-place reinforced concrete.
- Photo p.1: north elevation looking south — tall plain concrete block, regular punched-window grid, low wing to the right, flagpole, central entry.

## Match decision

Top-scored candidate was a 194m2 house-size footprint 15.6m away (rejected: wrong building). Chosen 8658e703 by exact name match "Ketchikan Federal Building" (name-sim 1.00, edge 35.1m); its 1,622m2 area is ~2x the documented ~776m2, so footprintProblem=too-big and the documented L-plan is modelled inside it.
footprintProblem: `too-big` (provisional, sculptor assessment).

## Stages

1. Massing: six-story main block (35.7x15.2m documented) + 1-story wing, flat roof slabs.
2. Openings: 8-bay punched-window grid x 6 floors on north facade, 5-bay rear, 2-bay ends, central entry, wing windows/door.
3. Materials/refinement: stone base, cornice band, entry canopy/steps, flagpole, rooftop penthouses.

5. Judge fix (stage 5): front reassigned to the north short end (pair/single/single/pair x 6 floors, recessed central entry, no canopy), 1-story wing moved to the northwest/west side at the north end, undocumented rooftop penthouses removed, flagpole at the north front. Panelized walls, proud-box openings and wall baseColorFactor fix diagonal window clipping. Footprint remains too-big/merged; placement inside it and anchor remain unverified (wing corner crosses the merged outline notch), so no footprint pass is claimed.

## Palette / heights

Cast concrete warm gray, dark flat roof, dark glazing. Eave/parapet 19.0m (6 stories), wing 4.2m.

## Gaps

- Footprint too-big: model placement inside merged footprint is approximate; anchor unverified.
- Window count per floor from photo grid, not a measured elevation; rear/ends inferred.

## Judge reviews

Independent judge 2026-12-30 (JUDGE.md): FAIL/held, mean 2.8. Stage-5 fix above addresses its largest discrepancy/fix list. Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.4 (massing/openings/features/materials/footprint 3.5/3.5/3.5/4.0/2.5), footprintProblem `too-big`.
