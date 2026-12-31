---
nrhp_ref: '70000112'
name: Church of the Holy Ascension
state: alaska
county: Aleutian Islands
city: Unalaska
address: In Unalaska
gers_id: 5dfe8f5b-61e7-4ca1-9851-bbae2b623772
status: held
held_reason: 'below judge pass bar (mean 3.7, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: one-of-several'
lon: -166.538242125
lat: 53.8768117875
eave_height_m: 5.4
total_height_m: 15.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000112
quality:
  verdict: HELD
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 3.5
  - 4.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  footprint_problem: one-of-several
  held_reason: 'below judge pass bar (mean 3.7, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: one-of-several'
  sculptor_agent: tranche-c sculptor
  judge_agent: null
  fix_agent: a113a899-41ab-4e7e-bac2-16995ca41ae4
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -166.538242125
  lat: 53.8768117875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000002e89586937d164c09316d3f13df04a408a21399938d164c0c132dbba40f04a402d8320f638d164c0d9603cde3ff04a40dd61139939d164c062e2ea5b41f04a40655c27e439d164c0790a140c42f04a40c76c24643bd164c0aa10ea7d3ef04a40cd2cf8233bd164c0045cebe63df04a40f7c54a713ad164c0e7ec53443cf04a401718682d3bd164c02f8be4863af04a40e5d022db39d164c03197546d37f04a403b67b04e3ad164c014e0055b36f04a400c14c2b439d164c0151450f234f04a407ecfa33d39d164c00247020d36f04a40ae7081ba37d164c0f28b5c8132f04a40087d9f6035d164c078431a1538f04a4090fbb1a437d164c0e75ce5643df04a402e89586937d164c09316d3f13df04a40
  bbox:
  - -166.53851318359375
  - 53.87654113769531
  - -166.5377655029297
  - 53.87702178955078
publishable: false
---

# 70000112 - Church of the Holy Ascension

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "designed in the shape of a cruciform, with apse and bell-tower... facade measures 79 feet, 8.5 inches; its depth is 86 feet, 11 inches... wood framed with 8 3/4 inch redwood shiplap siding painted white"
- "bell tower is the western-most portion... extends 13 feet 8 inches from the body of the church and is 14 feet, 6.5 inches wide. The tower is approximately 52 feet high... octagonal cupola... drum is composed of eight eight-paned arched windows... onion-shaped dome, topped by a three-bar Orthodox cross"
- "narthex... 37 feet 7 inches wide... gabled roof"; "nave... 37 feet 7 inches wide by 63 feet 4.5 inches deep... capped by a pyramidal roof. At its peak is an octagonal cupola" with onion dome
- "Chapels extend from the nave on both the north and south elevations... extend 21 feet from the nave and are 32 feet 4.5 inches deep... hip roof tops the chapels peaking at the cornice height of the nave with a small three-bar Orthodox cross"
- "apse... extends 9 feet, 10.5 inches from the nave, having the same width as the nave... hipped roof"; "All roofs of the church are wood shingles painted red, with the exception of the two onion domes which are wood covered with tarpaper, which is painted green"
- Photo (north elevation, 1984): white shiplap, chapel wing foreground left, pyramidal nave roof with cupola/onion, tall tower right with circle-and-crosses motif, onion dome

## Match decision

Candidate 5dfe8f5b contains the NRHP point (0.0 m), score 90.0, accepted; but its 1295.0 m2 / 55.2 x 41.8 m polygon merges the church with neighbouring dwellings east of the site, so footprintProblem=one-of-several. The cruciform church is modelled at documented dimensions (facade 79'8", depth 86'11") centred near the NRHP point. Complex: Bishop's House (contributing, 457 ft away) is a separate building and not modelled; only the church ships.

## Stages

1. Massing: footprint-locked volumes/roof forms per Section 7 dimensions.
2. Openings/features: doors/windows and identity features named in evidence.
3. Materials/refinement: palette, trim/bands, chimneys/crosses.
4. Independent judge review (JUDGE.md), FAIL -- see Judge reviews.
5. Stage-5 fix addressing the judge's largest discrepancy (see Judge reviews). Candidate = stage 5.

## Palette / heights

White shiplap, red-painted wood shingle roofs, green tarpaper onion domes, white trim. Nave eave 5.4 m, pyramidal peak 9.6 m; tower 13.2 m to cornice, dome top 15.9 m (52 ft) + cross.

## Gaps

- Merged polygon: church siting/orientation within it approximate (axis along polygon PCA, centred near NRHP point).
- Bishop's House contributing building not modelled (separate footprint needed).
- Circle-and-crosses tower motif approximated with disc; interior blue trim not exterior.
- Stage 5: Chapel dimensions now documented; siting within the merged polygon still approximate.

## Judge reviews

Independent judge 2026-12-30 (`JUDGE.md`, stage-3 candidate): massing 4 / openings 3.5 / features 4 / materials 3.5 / footprint 2, mean 3.40, FAIL (pass bar mean >= 3.5, no category < 3, footprint >= 3). footprintProblem: `one-of-several`.

Stage 5 fix 2026-12-30 (fix agent a113a899-41ab-4e7e-bac2-16995ca41ae4, did not judge): chapel wings resized to the documented dimensions (extend 21 ft from the nave, 32'4.5" deep; stage 3 had 5.75x6.0 m), restoring the documented 79'8" facade width, with chapel doors/windows and crosses re-seated; all nave/narthex/chapel/apse/tower windows regularized as arched openings and arched drum windows added to both octagonal cupolas; church offset within the merged polygon remains unverified -- no shift invented, footprintProblem stays `one-of-several`, Bishop's House still excluded. Rendered (`render.png`) and compared against the nomination photo/text and the stage-3 render.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.7 (massing/openings/features/materials/footprint 4.5/3.5/4.5/4.0/2.0), footprintProblem `one-of-several`.
