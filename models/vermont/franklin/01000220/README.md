---
nrhp_ref: '01000220'
name: First Congregational Church of Swanton
state: vermont
county: Franklin
city: Swanton
address: 42 Academy St.
gers_id: 01ca680d-0f9e-493a-ade3-479ab91c360a
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Fix lands: white
  clock tower with octagonal belfry and tall spire, pediment, projecting entry, red Flemish-bond brick.
  Remaining: multicoloured slate renders plain grey, roof reads hipped rather than pedimented gable, bracketed
  cornice weak, and compact duplicate footprint still squeezes 3x5 church plus rear addition. No regression.'
lon: -73.12181837307693
lat: 44.91739312307693
eave_height_m: 6.8
total_height_m: 19.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000220.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000220.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000220
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Fix lands: white
    clock tower with octagonal belfry and tall spire, pediment, projecting entry, red Flemish-bond brick.
    Remaining: multicoloured slate renders plain grey, roof reads hipped rather than pedimented gable,
    bracketed cornice weak, and compact duplicate footprint still squeezes 3x5 church plus rear addition.
    No regression.'
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 2
footprint_problem: 'duplicate/undersize: overlapping footprints, chosen plan still compact; rear addition
  merged'
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.12181837307693
  lat: 44.91739312307693
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b000000801b182fcc4752c0edc1ffb16b7546406ede3829cc4752c040c05ab56b754640d97d22aacb4752c0d5db55fe6b75464039865b99cb4752c03a1790076c7546405c8dec4acb4752c09f80dc346c754640330e3f49cb4752c03440b3356c7546402dad2b0bcb4752c0346ec5596c7546406336b7f8ca4752c02e69d6636c754640b0bcf5abca4752c0fe124c906c754640b6c1e4a1ca4752c010502b966c754640e77c676ac84752c0a4ada5db6d75464028525040c94752c0e4349fce70754640cdcccccccc4752c009fd4cbd6e754640851d6bebcc4752c0d345afab6e754640c1f00005cd4752c05ccd959c6e7546406ddb9cefcc4752c0097316516e754640507dd6ebcc4752c0513981446e75464068a89bd5cc4752c03fa07df66d7546406ead8acbcc4752c0d43142d36d754640a93b05afcc4752c0a4236f6f6d754640c17dd3aacc4752c0572a03626d754640a3080495cc4752c0da50d6146d7546401a530b80cc4752c0b17504cb6c754640df686c54cc4752c075012f336c75464050ae8449cc4752c04c546f0d6c754640d9356b3acc4752c0ab2e96d86b754640801b182fcc4752c0edc1ffb16b754640
  bbox:
  - -73.1218884
  - 44.9173491
  - -73.1216074
  - 44.9175051
publishable: false
---

# 01000220 — First Congregational Church of Swanton

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (largest-discrepancy fix, pending
independent re-judge). Candidate = stage 5, verified identical by hash and
by the package builder re-running `sculpt.py`. Section 7 read and nomination
photos viewed from cache-franklin (placeholder PDFs labelled where applicable).
**Stage 3 independently judged HELD (mean 2.10); no score claimed for stage 5.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1823 church remodelled Italianate 1869, north-facing 3x5-bay pedimented gable-front, red Flemish-bond brick, multicoloured slate roof (Section 7).
- Projecting central entry, segmental stained-glass windows, bracketed cornice, rear c.1900 brick addition.
- Central white clock tower, octagonal belfry and spire; photos confirm brick church and tall white spire.

## Match decision

defensible weak match: larger overlapping duplicate 01ca680d chosen over 3d199e9d for 3x5 church + rear addition plan. Chosen 01ca680d-0f9e-493a-ade3-479ab91c360a score 14.8, dist 25.2m,
area 210.4m2, Overture height 8.8, name None,
evidence []. Anchor = footprint ring vertex-mean
(-73.12181837307693, 44.91739312307693), never the NRHP point [-73.12199218699999, 44.91715111900004].
Footprint problem: duplicate/undersize: overlapping footprints, chosen plan still compact; rear addition merged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 10.8m/spire 17.5m from photos; Overture height 8.8m under-reads spire.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix (pending independent re-judge)

Judge largest discrepancy (stage 3): White clock tower/octagonal belfry/tall spire is a short cone on a beige shaft, red Flemish-bond brick and multicoloured slate render beige/grey, pediment, bracketed cornice and projecting entry are absent, and the compact duplicate footprint squeezes the 3x5 church plus rear addition.

Fix applied: white clock tower with octagonal belfry and tall spire, pediment, bracketed cornice, projecting entry, red Flemish-bond brick. Palette corrected so wall colour is carried as
glTF `baseColorFactor` over a light material-pattern texture and glazing
is dark glass/stained glass (stage 3 rendered uniform beige with pale
X windows). No other massing/opening rhythm changed except as stated;
regression check is the re-judge's. No score claimed for stage 5.
