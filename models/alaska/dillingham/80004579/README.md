---
nrhp_ref: '80004579'
name: St. Nicholas Chapel
state: alaska
county: Dillingham
city: Igiugig
address: In Igiugig
gers_id: 497fe0a6-b20a-498b-b5f4-f618219a6edd
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
  footprintProblem: unsure-match'
lon: -155.889758125
lat: 59.32764205
eave_height_m: 2.6
total_height_m: 3.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004579.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004579.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004579
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 1.5
  footprint_fit: 1.5
  footprint_problem: unsure-match
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted, iteration continues;
    footprintProblem: unsure-match'
  sculptor_agent: 45fb3430-e3c4-4825-ac34-1f7614c354f3
  judge_agent: 021f2dc4-cd8c-4849-bda2-8242794bd063
  fix_agent: 9bef1f41-8191-4ad0-bc1e-5b2f6e1136a5
  rejudge_agent: 9133ed03-198e-4b91-81ac-8cbac86b4768
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.889758125
  lat: 59.32764205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008f238c55797c63c09666a9abf1a94d407138f3ab797c63c03e833c71efa94d40cec29e76787c63c0c724c8adeea94d4007fe0120787c63c0200835e8f0a94d408f238c55797c63c09666a9abf1a94d40
  bbox:
  - -155.88987731933594
  - 59.32759475708008
  - -155.88966369628906
  - 59.327693939208984
publishable: false
---

# 80004579 - St. Nicholas Chapel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round =
candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with the nomination photo. No generic generator, no photo textures.
Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/1.5), footprintProblem `unsure-match`.

## Evidence (nomination Section 7, read; Photos p.1 viewed (looking NNE); Section 7 p.16 read.)

- "rectangular building, 18' in length, 12' in width, surmounted by a low angle gable roof, with a shed roof vestibule at the entrance (west) end"
- "Three horizontal 6-pane windows on each of the north and south walls"
- "five-bell free-standing tower, built on four posts, stands near the west end of the south wall"

## Match decision

assumptive nearest 13.4m, identity unsure. Documented chapel 18x12ft (20m2) vs footprint 69.7m2; unsure-match/too-big, documented chapel centred in footprint.
footprintProblem: `unsure-match` (judge 2026-12-30; too-big footprint as symptom).

## Stages

1. Massing: footprint-rooted main mass(es) and roof form from Section 7/photo.
2. Openings/features: doors, windows, porch/tower/dormers as documented.
3. Materials/refinement: foundation band, chimneys/crosses/trim.
4. Independent judge review (JUDGE.md), HELD.
5. Stage 5 fix: horizontal windows, lower pitch, small crosses, open bell frame (see Judge reviews). Candidate = stage 5.

## Palette / heights

White walls, light metal roof, dark small ridge crosses. Eave 2.6m, ridge 3.35m, bell frame top 3.02m.

## Gaps

- IDENTITY UNSURE (unsure-match): footprint 69.7m2 vs documented 20m2 chapel; re-check of alaska-matches.json candidates found no ~20m2 footprint; may be enlarged/replaced church, merged outline, or wrong building. Held flag kept honest; do not upgrade without new evidence.
- Unseen elevations inferred; heights from documented dimensions/photo proportion (no Overture height).

## Judge reviews

Judge 2026-12-30 (`JUDGE.md`, agent 021f2dc4-cd8c-4849-bda2-8242794bd063): massing 3.0 / openings 2.5 / features 2.5 / materials 3.5 / footprint 1.5, mean 2.60, HELD.

Stage 5 fix 2026-12-30 (fix agent 9bef1f41-8191-4ad0-bc1e-5b2f6e1136a5, did not judge): identity re-checked first in alaska-matches.json (Overture 2026-12-16.0) before sculpt changes: candidates 69.7 m2 at 13.4 m (chosen, unnamed), 87.3 m2 at 31.1 m, remaining candidates >86 m2 at >120 m -- no ~20 m2 chapel footprint, so identity remains unsure-match and the model stays held with anchor unverified (69.7 m2 outline may be enlarged/replacement/merged/wrong; unresolved on present evidence). Sculpt: side windows made horizontal 6-pane units (1.15 x 0.5 m, three per long wall, regular), roof pitch lowered (ridge 3.9 -> 3.35 m, low-angle gable), ridge crosses shrunk/thinned onto small pedestals, invented tower cross removed, bell tower rebuilt as open four-post frame with top beams and five bells (no solid pyramidal cap).

Final independent re-judge 2026-12-30 (JUDGE.md): HELD, mean 3.1 (massing/openings/features/materials/footprint 3.5/3.5/3.5/3.5/1.5), footprintProblem `unsure-match`.
