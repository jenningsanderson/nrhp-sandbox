---
nrhp_ref: '80004590'
name: Protection of the Theotokos Chapel
state: alaska
county: Kodiak Island
city: Akhiok
address: In Akhiok
gers_id: 4d5310ac-60e3-4f74-82f5-4b97fd618544
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: unsure-match'
lon: -154.1681028
lat: 56.9448533
eave_height_m: 3.7
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004590
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  footprint_problem: unsure-match
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: unsure-match'
  sculptor_agent: tranche-c sculptor
  judge_agent: null
  fix_agent: a113a899-41ab-4e7e-bac2-16995ca41ae4
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -154.1681028
  lat: 56.9448533
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000009930f54e604563c049111956f1784c400a14b188614563c0a8b7f589f2784c40bf5653a3614563c01f78c608f2784c40b6cd9e15624563c072005878f2784c4095a6f743624563c00db1b096f1784c402dd38aca614563c0142c6920f1784c4078d503e6614563c00e6f319af0784c402b6c06b8604563c06802ea72ef784c40e08096ae604563c0cd6b36a0ef784c4049fb7a19604563c0a334400eef784c4002c2e2cb5f4563c0af38e686f0784c40e729615c604563c0f0b1aa14f1784c409930f54e604563c049111956f1784c40
  bbox:
  - -154.1682586669922
  - 56.944793701171875
  - -154.16793823242188
  - 56.944908142089844
publishable: false
---

# 80004590 - Protection of the Theotokos Chapel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "The 30'4\" long and 20'5.5\" wide nave, and, east of that, the 15'7\" long and 14'3.5\" wide altar chamber... three double-hung 12-pane windows on each of the north and south walls of the nave and one on each of the longitudinal walls of the altar section"
- "roofs of both sections are medium-angle gable roofs, the longer ridge line surmounted by a rather plain fenestrated cupola surmounted by a medium angle pyramidal roof, from which spires a R.O. cross"
- "At the west end of the nave is a rectangular two-tier bell tower... double-leaf doors to the tower are on the south face, over a wide open porch and balustraded stairway. Above the door is a 6-segment round light"
- Photo p.1: white siding, dark shingle gables, west tower with open arched cupola + pyramidal roof + cross, nave cupola, round window with ornament over south door, three 12-pane nave windows

## Match decision

Explicit reassignment: nearest candidates (26-39 m, unnamed houses) rejected; candidate 4d5310ac named 'Protection of the Theotokos Church' at 131.6 m accepted on exact name convergence plus church-shaped plan (west tower bump, nave, narrower altar). NRHP locator point is evidently imprecise for the village. Flagged unsure-match until judge verifies.

## Stages

1. Massing: footprint-locked volumes/roof forms per Section 7 dimensions.
2. Openings/features: doors/windows and identity features named in evidence.
3. Materials/refinement: palette, trim/bands, chimneys/crosses.
4. Independent judge review (JUDGE.md), FAIL -- see Judge reviews.
5. Stage-5 fix addressing the judge's largest discrepancy (see Judge reviews). Candidate = stage 5.

## Palette / heights

White siding, near-black shingle roofs, grey trim. Nave eave 3.7 m, ridge 6.6 m; tower cupola top 9.2 m + cross.

## Gaps

- Identity rests on OSM name + plan shape at 132 m from locator point (unsure-match).
- Round-light ornament approximated with disc window; porch/balustrade simplified.
- Stage 5: Position/identity still unverified (unsure-match, 131.6 m from locator point); no geometry change made for identity.

## Judge reviews

Independent judge 2026-12-30 (`JUDGE.md`, stage-3 candidate): massing 3.5 / openings 3 / features 3.5 / materials 4 / footprint 2.5, mean 3.30, FAIL (pass bar mean >= 3.5, no category < 3, footprint >= 3). footprintProblem: `unsure-match`.

Stage 5 fix 2026-12-30 (fix agent a113a899-41ab-4e7e-bac2-16995ca41ae4, did not judge): identity left as judge accepted it (exact-name reassignment, `unsure-match` kept until position is verified -- no relocation invented); nave and altar resized to documented dimensions (30'4"x20'5.5" and 15'7"x14'3.5", narrowing the stage-3 nave/altar widths); tower and nave cupolas fenestrated with arched openings on all four faces per text, round lights enlarged, porch side balustrade and altar foundation skirt added. Rendered (`render.png`) and compared against the nomination photo/text and the stage-3 render.

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.6 (massing/openings/features/materials/footprint 4.0/3.5/4.0/4.0/2.5), footprintProblem `unsure-match`.
