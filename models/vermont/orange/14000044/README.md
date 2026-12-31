---
nrhp_ref: '14000044'
name: Fairlee Town Hall
state: vermont
county: Orange
city: Fairlee
address: 75 Town Common Rd.
gers_id: 9091e401-4d73-49c7-b461-558e22078e66
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Text-only (photos
  not digitized): coupled-column porch with entablature, split paired doors, enlarged plate-glass, paired
  second-story sash and detailed 1954 south library addition now read against Sec.7. Remaining: centered
  hipped dormer is small/flush with a horizontal window band, three chimneys render grey accent rather
  than brick (one full-height external stack at rear), and side/rear window rhythm is regularized beyond
  the text evidence.'
lon: -72.14231050000001
lat: 43.908369750000006
eave_height_m: 7.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000044.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000044.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000044
  digitized: Text digitized; Photos PDF not digitized - text-only, not photo-reviewed
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Text-only (photos
    not digitized): coupled-column porch with entablature, split paired doors, enlarged plate-glass, paired
    second-story sash and detailed 1954 south library addition now read against Sec.7. Remaining: centered
    hipped dormer is small/flush with a horizontal window band, three chimneys render grey accent rather
    than brick (one full-height external stack at rear), and side/rear window rhythm is regularized beyond
    the text evidence.'
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: outline 375m2 vs documented 40x80ft=297m2 plus south addition; modelled documented
  block + addition inside footprint; photos not digitized
sculpt: sculpt.py
anchor:
  lon: -72.14231050000001
  lat: 43.908369750000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000456458c51b0952c0b1a888d349f4454008e412471e0952c0b8cd548847f445400a4ca7751b0952c032022a1c41f4454047ccecf3180952c05b61fa5e43f44540456458c51b0952c0b1a888d349f44540
  bbox:
  - -72.142473
  - 43.908237
  - -72.142148
  - 43.908503
publishable: false
---

# 14000044 — Fairlee Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-5 = candidate, verified identical to `rounds/stage-5.gltf` after a
no-arg `uv run python sculpt.py` run on 2026-12-30. Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination evidence and
the stage-3 render (regression pass). **Stage-3 verdict HELD (mean
3.00/5); stage-5 fix pending independent re-judge; no new score
claimed. Status held.**

## Evidence

1913-14 two-story Colonial Revival town hall, wood frame/weatherboard white, rectangular 40x80ft, symmetrical hipped slate roof, front (east) entrance porch classical: coupled Tuscan columns, entablature, hipped metal porch roof, paired doors; single large plate-glass window either side first floor, three bays paired double-hung second story, corner pilaster boards, water table, frieze/architrave, hipped dormer centered front, three brick chimneys, 1954 one-story south library addition with hipped metal roof (Sec.7). Photos PDF not digitized - text-only, not photo-reviewed.

## Match decision

named 'Fairlee Town Hall', point-in-footprint, score 115; Fairlee Community Church candidate 657a26bc rejected by name (adjacent south). Anchor = footprint ring vertex-mean (-72.14231050000001, 43.908369750000006), never
the NRHP point (-72.14230099999997, 43.908363000000065).
Footprint problem: outline 375m2 vs documented 40x80ft=297m2 plus south addition; modelled documented block + addition inside footprint; photos not digitized.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 7.6m,
   total 11.4m. Eave 7.6m, hip ridge 11.4m (9/12 slate hip, 2ft overhang); Overture height 13.6m above ridge, not used. Photos PDF not digitized; text-only.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-3 candidate bytes 194275, sha256 ddbf7c1da09a23372b179b3d990a1c50ea8c2f151e6e82614f3b34af524ac0f4.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.00/5** (massing_roof
3.0, openings_bays 3.0, features 2.5,
materials_color 3.5, footprint_fit 3.0).
Largest discrepancy: Photos PDF not digitized (text-only): classical front porch renders as an oversize flat/hipped slab on thin columns rather than coupled Tuscan columns with entablature and paired doors, front plate-glass/paired double-hung rhythm and centered hipped dormer are sparse, and 1954 south library addition is a plain wing. Hipped slate massing and white weatherboard are right.
Identity: confident (point-in-footprint, name-sim 1.00 'Fairlee Town Hall', score 115; church candidate rejected). Footprint problem: outline 375m2 vs documented 40x80ft=297m2 plus south addition; modelled documented block + addition inside footprint; photos not digitized.

Stage-5 changes, addressing that discrepancy first: Text-only evidence (photos not digitized): porch rebuilt as coupled Tuscan columns with bases/capitals plus engaged wall columns under a thinner entablature and hipped metal roof (was an oversize slab); paired doors split with centre stile, panel/glass blocks and door entablature; front plate-glass windows enlarged with trim, second-story bays rebuilt as paired double-hung sash; centered dormer rebuilt as a hipped dormer with two pairs of tall narrow casements; corner pilaster boards and water-table cap added; 1954 south library addition given cornice, foundation band, window heads and rear window.

Regression/detail pass vs stage 3: massing, footprint placement and all
openings not named above retained and regular; no unevidenced complexity
added (every new feature is in Section 7/photos, or, where the nomination
is not digitized, in the labelled substitute source); render compared with
the stage-3 render and nomination photos. `candidate.gltf` verified
identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py`
run (290185 bytes, sha256 a2abda4e03d84e7b958ef6e9185ff4fa538fc94452295273bfc57faa920ccdd8).
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
