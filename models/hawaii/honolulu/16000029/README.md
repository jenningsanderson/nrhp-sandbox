---
nrhp_ref: 16000029
name: Ward, George R., House
state: hawaii
county: Honolulu
city: Honolulu
address: 2438 Ferdinand Ave.
gers_id: f00d19c4-24f7-4208-9f80-2a5948819d90
status: held
held_reason: "assumptive unverified; main house only; H split approximate"
footprint_problem: unsure-match
lon: -157.8220517142857
lat: 21.308855285714287
eave_height_m: 3.3
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000029.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000029.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000029
  materials_status: digitized-text+photos-viewed
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3, openings_bays: 3, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: unsure-match
  held_reason: "assumptive unverified; main house only; H split approximate"
  review_status: "independent re-judge after stage-5 fix (rejudge-2.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.8220517142857
  lat: 21.308855285714287
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000008445459c4eba63c04243ff04174f354007978e394fba63c0242a5437174f3540c0d023464fba63c0bddf68c70d4f35409c8713984eba63c0dbf813950d4f35406d0377a04eba63c0fce1e7bf074f3540eab12d034eba63c0bbf2599e074f35400e15e3fc4dba63c0354415fe0c4f3540ccb227814dba63c0f35487dc0c4f3540f015dd7a4dba63c05d6f9ba9104f3540494739984dba63c0fd6662ba104f354085ecbc8d4dba63c0acc5a700184f3540f0fb372f4eba63c08eacfc32184f3540d8b969334eba63c0b3ea73b5154f354079245e9e4eba63c0f5d901d7154f35408445459c4eba63c04243ff04174f3540
  bbox: [-157.822177, 21.30871, -157.821958, 21.308963]
publishable: false
---

# 16000029 - Ward, George R., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement),
`stage-5.gltf` (judge fix round, = candidate, pending re-judge). Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with nomination evidence. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Quality verdict PENDING-JUDGE.

## Evidence

One-story H-plan bungalow 3319sqft, complex steep gable asphalt-shingle roof six gable ends, flat porch/rear roofs, weatherboard-as-shingle + brick, recessed front porch 4 columns metal awning, plate-glass + octagonal bay, jalousies, shutters, brick chimney. Photo viewed NE facade roofline/chimney. Servants/garage/bomb shelter/pond not modelled.

## Match decision

Chosen f00d19c4 nearest 21.2m (assumptive <=25m), 430.9m2 irregular ML incl porches vs 308m2 floor - size/form convergence for H-plan main house. 74362028 small west rejected as outbuilding-scale. Identity unverified by name tag.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/lanai/tower features.
3. Materials/refinement: trim bands, posts/rails/steps, palette.

## Palette / heights

Wall [0.93, 0.91, 0.85, 1], roof [0.36, 0.32, 0.3, 1], accent [0.45, 0.28, 0.22, 1], texture
clapboard. Eave 3.3 m, total 6.6 m.

## Gaps

assumptive nearest; complex - main house only; H-plan split approximate. Footprint problem: assumptive-nearest.

## Judge round (stage 3) and stage-5 fix

Independent judge: mean 2.80, HELD. Largest discrepancy: blank walls — the
jalousie/shutter/bay-window facade of Section 7 and the photos mostly
absent, detached shutter rectangles. Full review in JUDGE.md (intact).

Stage 5 (pending independent re-judge; no new verdict/score set): regular
jalousie windows (0.95 m, even rhythm) populated on every elevation;
octagonal bay built at the west gable with plate-glass centre lite, jalousie
flanks and attached shutters; east-gable plate glass kept with attached
shutters (detached/overlapping shutter rectangles removed); louvered vent
panel added in each of the six gable ends with cornice returns at the front
ends, centre-bar gable lowered so the six ends articulate; sloped metal
awning added over the full porch width above the four columns and sliding
entry doors; wall palette whitened to the photos; panelization/X-muntin look
removed; foundation/grillwork base as edge strips (no floating band).
FOOTPRINTS/GERS unchanged; identity still assumptive-nearest/unverified and
servants' quarters/garage/bomb shelter remain unmodelled (complex) — flagged,
not rematched. Regression pass: windows regular, silhouette vs text/photos
checked, no complexity without evidence. Build verified
`uv run python sculpt.py` exit 0; render viewed; saved rounds/stage-5.gltf.
