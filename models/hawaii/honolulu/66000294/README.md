---
nrhp_ref: 66000294
name: Kawaiahao Church and Mission Houses
state: hawaii
county: Honolulu
city: Honolulu
address: 957 Punchbowl St., 553 S. King St.
gers_id: 92082a5d-6ac0-4148-ac79-3c208195bbe8
status: held
held_reason: "church only complex; panelization grid"
footprint_problem: one-of-several
lon: -157.857815675
lat: 21.30434555
eave_height_m: 10.7
total_height_m: 23.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000294
  materials_status: digitized-text+photos-viewed
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3, features: 3.5, materials_color: 3, footprint_fit: 3.5}
  footprint_problem: one-of-several
  held_reason: "church only complex; panelization grid"
  review_status: "independent re-judge after stage-5 fix (rejudge-2.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.857815675
  lat: 21.30434555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007f9aa44371bb63c01956f146e64d3540c2bc6ce073bb63c0b79a75c6f74d354035c52d3075bb63c0ab871ee7ec4d35400df32f9372bb63c00d439a67db4d35407f9aa44371bb63c01956f146e64d3540
  bbox: [-157.8580552, 21.3041291, -157.8575762, 21.304562]
publishable: false
---

# 66000294 - Kawaiahao Church and Mission Houses

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 3,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with nomination evidence. No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Quality verdict PENDING-REJUDGE after stage-5 fix.

## Evidence

Church 143.5x78.8ft eaves 35ft, coral block basilican, tetrastyle Doric portico, clock/belfry tower castellated parapet over narthex, 12ft clock faces 3 sides, arched belfry openings louvered, semicircular arch doors, balcony arched windows, slate gable roof, pyramidal coral steps 33x11ft platform. Photo viewed front tower/portico. Mission Houses/school/mausoleum not modelled.

## Match decision

REJECTED top 2482bb2e (246.7m2 at NRHP point) - far smaller than church 143.5x78.8ft=1050m2, is a Mission House-scale building. Chosen 92082a5d named Kawaiahao Church 1098.3m2, 44.6x24.8m matching nomination, 69.5m from point. School/mausoleum rejected named different.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/lanai/tower features.
3. Materials/refinement: trim bands, posts/rails/steps, palette.

## Palette / heights

Wall [0.84, 0.78, 0.68, 1], roof [0.4, 0.42, 0.46, 1], accent [0.3, 0.27, 0.22, 1], texture
ashlar. Eave 10.7 m (35 ft), total 23.1 m (tower estimated).

## Gaps

complex - church only, mission houses/school/mausoleum not modelled;
tower height estimated from photo. Footprint problem: one-of-several
(church footprint itself fits 143.5x78.8 ft well).

## Stage 5 fix (pending re-judge)

Prior judge: mean 3.30, HELD (JUDGE.md). Largest discrepancy: near-blank
side walls, solid-black clock disc, fence-like merlons. Stage 5
(`rounds/stage-5.gltf`): side elevations rebuilt to read -- wider regular
semicircular-arch balcony windows over rectangular main-floor windows
(Section 7), pale plaster reveal strips and pilasters between bays;
12 ft clock faces on three sides now pale with dark rim, hands and centre
boss, belfry arches given louver bars; portico columns thickened with
capitals/bases, entablature slimmed and pediment added (front photo);
merlons scaled down to parapet crenellation (total height 24.5 -> 23.1 m,
roof ridge lowered); pyramidal steps rebuilt as tiers shrinking to the
33x11 ft platform. Mission Houses/school/mausoleum still not modelled --
complex-partial / one-of-several flag kept explicit. Verdict/score not
updated -- pending independent re-judge.
