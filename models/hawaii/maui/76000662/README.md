---
nrhp_ref: 76000662
name: Hale Pa'i
state: hawaii
county: Maui
city: Lahainaluna
address: Lahainaluna High School
gers_id: 78caa0a7-09a3-4742-b607-d5a935ff724e
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; merged/oversize footprint; body in NE strip only, anchor unverified
lon: -156.65938763
lat: 20.89117071
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000662.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000662.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000662
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; merged/oversize footprint; body in NE strip only, anchor
    unverified
  sculptor_agent: 739971ce-923f-49bb-b736-c5f39e3deea4
  judge_agent: 22116aa5-2b3f-445b-9e5f-928d12ab45b0
  fix_agent: 2f9b3629-368e-4f51-b300-581e83dbc870
  rejudge_agent: 8809c482-49cc-459d-8920-5d81735bc59b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.65938763
  lat: 20.89117071
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000affe19ef189563c084413e8d20e43440e4b5b700199563c0cbb9b99d22e4344044bef0ef189563c0e2299abd22e43440a93e462f199563c0cd727e2f2ae43440c3e7983d1a9563c07af0243328e434409c5fde2d1a9563c040deab5626e4344081542f641a9563c07b1002f225e434408a39083a1a9563c0420af9fb20e43440c09481031a9563c03057506221e4344028b0a5ec199563c04a2fc5b01ee43440affe19ef189563c084413e8d20e43440
  bbox:
  - -156.6594716
  - 20.8910933
  - -156.6592937
  - 20.8912687
publishable: false
---

# 76000662 - Hale Pa'i

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly, with a
`FOOTPRINTS` literal carrying GERS ID, Overture version 1 and
lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the
nomination photos. No generic generator, no photo textures. Index/county
README are the coordinator's; not touched here.

Evidence label: Text Section 7 read (OCR scan); Photos PDF 3 photos viewed (facing SW; HABS HA-8 NE front elevation and SW-from-south, July 1966).

## Evidence (nomination Section 7, read; photos, viewed)

- "rectilinear structure approximately 22 ft. x 60 ft. with bearing walls of coral and lava rubble approximately 2' in thickness covered with cement plaster ... two-story structure with full basement. The high pitched gable roof has clipped eaves and is covered with wood shingles"
- "northeast elevation ... main entry ... five windows at the first floor, the southwest elevation has six windows"; SE end two double-hung + louvered attic panels, NW end single + louver; basement smaller windows same placement
- "northwest elevation ... small wooden gabled projection enclosed on the sides with wood lattice, concrete steps down to basement entry"; "main entry gained by way of a wood frame bridge on the northeast elevation"
- HABS photos: long white-plastered block, steep shingled gable, small dark windows, ditch along SW wall, entry bridge

## Match decision

Only candidate within range `78caa0a7` (34.8 m, 250.0 m2, irregular merged outline) chosen with flag: its straight NE edge is 16.5 m, close to documented 60 ft (18.3 m), so the body is modelled 16.5 x 6.7 m (documented 22 ft width) along that edge in a 101-deg frame; the rest of the blob SW of the body is treated as merged neighbouring mass and not modelled as Hale Pa'i. Anchor unverified; judge/coordinator should confirm no better footprint exists in latest Overture.

## Stages

1. Massing: footprint-locked volumes and roof forms per Section 7/photos (see sculpt.py comments).
2. Openings/features: documented bay/window/door counts and identity features.
3. Materials/refinement: palette, bands/trim and signature details; candidate judged next by a separate agent.
5. Stage 5 fix (judge HELD 2.90): entry bridge rebuilt at entry level (deck on four posts, side rails with balusters, steps at far end); NW projection rebuilt as an open lattice frame inside the footprint edge (u <= 9.4) with concrete steps, not a solid protruding block; basement windows added on NE/SE/NW in first-floor placement, first-floor sash smaller and regular (front as boxes), cement-plaster (stucco) walls, wall panelization. Merged/oversize footprint, 16.5 m vs documented 18.3 m length, and unverified anchor flags retained.

## Palette / heights

Eave 4.6 m / ridge 7.4 m from HABS photos proportion (basement+first floor, steep gable); no Overture height. Wall/roof/accent colours in sculpt.py from photos and Section 7 materials.

## Gaps

- Merged/oversize footprint - modelled body occupies only NE strip; length 16.5 m vs documented 18.3 m
- Basement daylighting/slope and ditch not modelled; lattice simplified to solid accent projection

## Judge reviews

# Judge review - 76000662 Hale Pa'i

Independent judge (did not sculpt this model). Judge id: 22116aa5-2b3f-445b-9e5f-928d12ab45b0
Date: 2026-12-30. Evidence: README.md, sculpt.py, render.png, nomination Section 7 and photos in .cache-nrhp-text/76000662.pdf / .cache-nrhp-photos/76000662.pdf (pages rendered to PNG and viewed; placeholder/invalid Photos PDFs noted in README where applicable). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Scores are massing/roof, openings/bays, features, materials/color, footprint fit, each /5 in 0.5 steps.

Final scores: 3.5/2.5/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Modelled body occupies only the NE strip of a merged/oversize footprint (anchor unverified, 16.5 m vs documented 60 ft=18.3 m), and its signature entry bridge/lattice projection do not read in the render.

## Justification
- Massing/roof 3.5: simple rectilinear block with high-pitched gable and clipped eaves is the right form and matches HABS photos; 6.7 m width matches documented 22 ft. Length 16.5 m is 1.8 m (10%) short of documented 60 ft, and basement/full two-storey reading is weak because the body sits flat with no slope/ditch daylighting on the SW side (Photo 5 in photos PDF, ditch elevation).
- Openings/bays 2.5: coded counts follow Section 7 (NE five + entry, SW six, SE two + louvers, NW one + louver), but render.png shows distorted triangular windows, about three readable on the visible long side, end elevation reads as one door-like opening plus louver, and basement smaller windows are coded only on the SW/back side, not reflecting first-floor placement on NE/SE/NW as Section 7 states. Windows at 2.35-4.05 m are taller than the small double-hung sash in the HABS front photo.
- Features 2.5: entry bridge deck/posts, NW gabled projection and foundation/string bands are attempted. In the render the bridge is a tiny slab on two detached black posts floating below the wall, with no rails/steps, and the NW lattice projection is a solid accent block protruding beyond the body end (u to 10.5, beyond footprint u max 9.4) rather than a lattice-enclosed basement entry with concrete steps.
- Materials/color 3.5: pale cement-plaster walls and brown wood-shingle roof match the black-and-white HABS photos in value; stone texture label overstates exposed rubble, which Section 7 says is plaster-covered inside and out.
- Footprint fit 2.5: only candidate is a 250 m2 merged blob; body u -7.5..9.0 / v -8.6..-1.9 uses its NE edge while the footprint extends to v +7.9, so most of the footprint is empty and the model is offset from the footprint centroid/anchor. That may be the right call for a merged footprint, but it is unverified and the short length compounds it; coordinator must confirm no better footprint exists in latest Overture.
- Regression/detail: candidate.gltf hash-matches rounds/stage-3.gltf. Stage-3 bridge/projection additions introduced floating posts and a protruding solid block - detail regression against the clean stage-1 massing. Fix first: verify footprint/length, rebuild bridge with rails/steps at entry level, lattice (not solid) NW projection inside footprint, basement windows on all sides, regular rectangular sash.

Ship with quality noted per SKILL.md; HELD here means below the pass bar and queued for another fix round, not withheld.

## Re-judge (independent, stage-5 fix)
Re-judge scores: 3.5/3.0/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Modelled body still occupies only the NE strip of the merged/oversize 250 m2 footprint (anchor unverified, 16.5 m vs documented 60 ft = 18.3 m), leaving most of the footprint empty; footprint fit remains 2.5 pending coordinator confirmation that no better footprint exists.
Regression check: candidate.gltf hash-matches rounds/stage-5.gltf (ac3ab739...), differs from stage-3; entry bridge rebuilt at entry level with deck, four posts, rails/balusters and steps and now reads in render.png, NW projection is an open lattice frame inside u <= 9.4 with concrete steps, basement windows added NE/SE/NW, cement-plaster walls — no regression, though front sash still render partly triangular. Below pass bar (mean 3.20, footprint 2.5); ship with quality noted.
