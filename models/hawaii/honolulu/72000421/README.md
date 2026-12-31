---
nrhp_ref: 72000421
name: Royal Brewery
state: hawaii
county: Honolulu
city: Honolulu
address: "553 S. Queen St."
gers_id: e7b4f984-967f-4679-a9df-7c8c5722f57a
status: held
held_reason: "assumptive match unverified; orientation inferred"
footprint_problem: unsure-match
lon: -157.85852889999998
lat: 21.303004650000002
eave_height_m: 17.0
total_height_m: 21.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000421.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000421.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000421
quality:
  verdict: HELD
  mean: 2.90
  scores: {massing_roof: 3, openings_bays: 3, features: 3, materials_color: 3, footprint_fit: 2.5}
  footprint_problem: unsure-match
  held_reason: "assumptive match unverified; orientation inferred"
  review_status: "independent re-judge after stage-5 fix (rejudge-2.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.85852889999998
  lat: 21.303004650000002
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture candidate tranche-3 (version 1)
  footprint_wkb_hex: 010300000001000000070000009fa05e3a77bb63c0df64c0fe904d35404804995378bb63c00e76d4e29d4d3540713557727abb63c02b52bc25944d3540308e80c079bb63c0f984ecbc8d4d35408c43a27579bb63c023f02ce68c4d3540b974273379bb63c0fa145b9c8c4d35409fa05e3a77bb63c0df64c0fe904d3540
  bbox: [-157.8586971, 21.3029268, -157.8583042, 21.3031904]
publishable: false
---

# 72000421 - Royal Brewery

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with nomination evidence. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here. Quality verdict
PENDING-JUDGE, status held pending independent judge.

## Evidence

Four-story steel-frame brewery (1899-1900, Honolulu Brewing and Malting Co.), concrete-encased frame, decorative brick facade fronting 105 ft on Queen St, three-story brick arches, corbels, intricate masonry, grand proportion. Photo viewed: brick facade with central gabled tower bay and tall arched window, flanking tall arched bays, stepped parapet, regular side windows (B/W, single exterior view). Nomination Text and Photos PDFs digitized (cache-first fetch,
2026-12-30); description read and photo pages rendered/viewed as noted.

## Match decision

ASSUMPTIVE flagged: top candidate 83bafe8b Kakaako Fire Station (score 34.3, 5.7 m, 498.9 m2, h8) REJECTED wrong-name/wrong building; 34e77446 Honolulu Fire Dept HQ and 3be52ec7 Honuakaha also rejected wrong-name. Chosen e7b4f984 unnamed, 23.2 m from point (<=25 m), area 655 m2, long face 31.4 m = 105 ft nomination Queen St frontage, depth ~26 m; size/frontage convergence is the defensible link. Overture height 8 m contradicts four-story photo, ignored.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py `massing`).
2. Openings/features: documented doors/windows/lanai/balcony features (`openings`).
3. Materials/refinement: bands, columns/piers, steps, palette (`materials`).

## Palette / heights

Eave 17.0 m, total 19.5 m. Wall [0.58, 0.3, 0.22, 1], roof [0.35, 0.33, 0.32, 1],
accent [0.16, 0.15, 0.14, 1], texture brick (evidence in sculpt.py/README).

## Gaps

Match assumptive (unnamed footprint, 23.2 m offset). Facade placed on footprint long face; orientation not independently verified. Height estimated from four-story photo, Overture 8 m rejected. Rear/side detail from single photo.

## Stage 5 fix round (pending re-judge)

Prior independent judge: mean 2.80, HELD; largest discrepancy was the
decorative brick facade reduced to a beige block with black arch voids,
central gabled tower/masonry detail illegible, on an unverified
assumptive footprint. Footprint identity/orientation could not be
independently verified from the cached nomination evidence alone, so
the match is left flagged assumptive (suggested footprint problem:
unsure-match; no rematch in this round) and the facade is rebuilt on
the existing footprint: central tower bay now projects 1.3 m from the
Queen St face with a higher gable (total 21.6 m) and stepped front
parapet with piers; front arches are rebuilt as masonry arch bays
(thin voussoir ring, brick ring, glazing with brick mullions and floor
divisions inside the three-story arches, narrower than stage 3);
a corbel table runs under the front cornice, a legend band with
central emblem sits on the tower below the gable (lettering itself is
illegible in the single photo and is not modelled as text), and the
wide pale trim bands are replaced with brick string courses. Roof cap
is inset so the parapet stands proud; roof monitor is gabled.
Regression pass: side/front window rhythms remain regular, arch bays
regular, no complexity added without photo/text evidence. No final
verdict/score set here; pending independent re-judge.
