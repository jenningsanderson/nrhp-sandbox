---
nrhp_ref: "84000246"
name: Hocking, Alfred, House
state: hawaii
county: Honolulu
city: Honolulu
address: 1302 Nehoa St.
gers_id: 465ddefe-5efc-4d03-8591-1a4c60adff19
status: held
held_reason: "independent re-judge HELD mean 2.80; X/bowtie glazing persists; assumptive match score 33.2<34"
footprint_problem: unsure-match
lon: -157.83462086
lat: 21.310163940000002
eave_height_m: 6.4
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000246.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000246.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000246
quality:
  verdict: HELD
  mean: 2.80
  scores: {massing_roof: 3.0, openings_bays: 2.5, features: 3.0, materials_color: 2.5, footprint_fit: 3.0}
  footprint_problem: unsure-match
  held_reason: "independent re-judge HELD mean 2.80; X/bowtie glazing persists; assumptive match score 33.2<34"
  review_status: "independent re-judge after stage-5 fix (rejudge-4.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.83462086
  lat: 21.310163940000002
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 0103000000010000000b000000298d3d20b5ba63c08b76cbc4634f35400028356ab4ba63c0798fd893654f3540c4b0c398b4ba63c04713398e694f35409e842dd1b4ba63c071da9dff684f3540744a9b05b5ba63c0759fd2776d4f3540acde86bdb5ba63c00a09bda36b4f35404a6c2d82b5ba63c08a0e3796664f3540738c1a02b6ba63c0f6b0bc50654f3540d6743dd1b5ba63c045460724614f3540c4510317b5ba63c02d5a25fd624f3540298d3d20b5ba63c08b76cbc4634f3540
  bbox: [-157.8347178, 21.310076, -157.8345233, 21.3102641]
publishable: false
---

# 84000246 - Hocking, Alfred, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE,
held pending independent judge. No JUDGE.md (judge is a separate agent).

## Evidence

Two-story Queen Anne house with full attic (1904/05), irregular U plan (bottom of U south/makai), intersecting gables with projecting gabled ends, octagonal tower with turreted roof and finial centred over one-story polygonal porch, transite shingle roof (originally wood), one-story skylighted hipped rockery on Diamond Head side, leaded-glass double-hung windows, two-story segmented bay, projecting bays, diamond attic sash, ogee leaded verandah doors. Front photo (from south) + interior viewed; B/W, colours assumed.

## Match decision

Nearest candidate 465ddefe, 6.8 m, score 33.2, margin over garage (22.9) and neighbours; 220 m2 U-shaped plan matches nomination U plan. Assumptive nearest<=25 m convergence, flagged.

Footprint problem: assumptive match (score 33.2 <34); tower/porch position within footprint inferred from photo.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch/battery features.
3. Materials/refinement: trim bands, posts/brackets/parapets, palette.

## Palette / heights

Eave 6.4 m, total 11.4 m. Wall [0.88, 0.84, 0.72, 1], roof [0.36, 0.37, 0.38, 1],
accent [0.32, 0.2, 0.18, 1], texture clapboard. B/W nomination photos: colours
assumed unless documented above.

## Gaps

Tower placement and rockery extent inferred; shingled gable ends and varied Queen Anne textures simplified to palette/trim; colours assumed from B/W.

## Stage 5 fix round (2026-12-30, pending independent re-judge)

Prior independent judge (JUDGE.md, stage 3): mean 2.80, verdict
HELD. Blank polygonal porch block replaced with open porch: deck, 5 columns, glazed ogee (arched) leaded doors, porch roof disc; turret finial enlarged; leaded/diamond muntin sash throughout (no X), diamond attic sash, Palladian landing arch; segmented two-story bay with cone cap added front-east; shingled gable ends (accent gable material); rockery skylight with trim frame on hipped roof.

Regression/detail pass: windows regular with fine muntins (no X-muntin or
irregular complexity), silhouette details checked against nomination
Text Section 7 and Photos (cache) before editing. Build verified:
`uv run python sculpt.py` exit 0, writes candidate.gltf; rendered with
pipeline/render_gltf_png.py and viewed; saved as rounds/stage-5.gltf.
No final verdict/score set here — independent re-judge follows.
