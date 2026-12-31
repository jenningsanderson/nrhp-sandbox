---
nrhp_ref: '80000334'
name: L'Ecole Saintes-Anges
state: vermont
county: Franklin
city: St. Albans
address: 247 Lake St.
gers_id: 471f4528-7a2b-46d3-b591-15fbf60f05ac
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Brick walls, corner
  towers with conical caps, dormers, belt courses and regular arched windows now read, and a lower rear
  ell mass is added; still held because the five-bay Romanesque front/round-arch entrance reads as a black
  slab in some views, roof is a flat hip slab, and footprint remains main-block only without the full
  T-plan.
lon: -73.09419846818182
lat: 44.81145296818182
eave_height_m: 10.2
total_height_m: 16.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000334.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000334.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000334
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Brick walls, corner
    towers with conical caps, dormers, belt courses and regular arched windows now read, and a lower rear
    ell mass is added; still held because the five-bay Romanesque front/round-arch entrance reads as a
    black slab in some views, roof is a flat hip slab, and footprint remains main-block only without the
    full T-plan.
  sculptor_agent: 741b14da-7dcd-44f3-a12b-a3830ac5c584
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: 'duplicate/undersize: chosen footprint is main block only, rear ell and full T-plan
  not captured'
materials_note: NPS nomination Text/Photos PDFs in cache-franklin; placeholders labelled in README where
  applicable
sculpt: sculpt.py
anchor:
  lon: -73.09419846818182
  lat: 44.81145296818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000c1148a19064652c0b7d672c2df674640741b1e0c064652c09fa8119fe0674640eb7c2e09064652c0c350e2cee06746403e7b890c064652c0c350e2cee0674640a382797e074652c0d4bbd3f8e0674640323d6189074652c0dbda673ae0674640447a408f074652c058ce39d3df67464014aeec27084652c08d85d7e4df67464072ca92ef084652c06a392bfddf6746401f115322094652c0ee9980badc674640376a2a30094652c0364c7ed5db674640c624123b094652c0f5a4a723db674640e970be22094652c0a2a64c20db6746407f614381084652c0d72fd80ddb67464049c44abb074652c025fb31f7da6746402c802903074652c0078662e1da674640dfce7465064652c0d2cec4cfda67464080af3264064652c0ae8218e8da67464092d50858064652c00d9fbeafdb674640267ed646064652c0774f79cfdc6746406e44413a064652c0652607a2dd674640cd4c7a29064652c0d5dbb0b7de674640c1148a19064652c0b7d672c2df674640
  bbox:
  - -73.0943134
  - 44.8113651
  - -73.0941184
  - 44.8115531
publishable: false
---

# 80000334 — L'Ecole Saintes-Anges

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (see judge/fix section below); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from cache-franklin (Text/Photos PDFs fetched sequentially from NPS).
**Stage-3 judged HELD; stage-5 fix shipped, awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 / photos / substitute as labelled)

- 1899 Holy Angels Convent, imposing brick Romanesque Revival, three-story rectangular main block, polygonal corner towers, two-story rear ell T-plan (old-form Section 7).
- Five-bay Lake Street facade, east belltower with iron crest/louvres, recessed round-arch entrance, granite keystones/sills.
- Segmental lower windows, round-arch third story, hipped wall dormers; photos confirm large brick convent/towers.

## Match decision

reassigned within candidates: 471f4528 height/plan chosen; small e89 and merged dc1 complex rejected. Chosen 471f4528-7a2b-46d3-b591-15fbf60f05ac score 29.3, dist 10.7m,
area 253.8m2, Overture height 9.7, name None,
evidence ['dist 10.7m']. Anchor = footprint ring vertex-mean
(-73.09419846818182, 44.81145296818182), never the NRHP point [-73.09406287599995, 44.81163548500007].
Footprint problem: duplicate/undersize: chosen footprint is main block only, rear ell and full T-plan not captured.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7/photos/substitute evidence above.
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 10.2m/ridge 13.4m/towers 16.0m; Overture height 9.7m eave scale.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.5 (massing/roof 3.0,
openings/bays 2.5, features 2.5, materials/color
2.0, footprint fit 2.5). Largest discrepancy:
Corner towers with conical caps and hip roof read, but towers are thin, five-bay Romanesque facade/round-arch entrance/belltower crest do not read, windows sparse arched slashes, walls tan vs brick, rear ell/T-plan not captured. Identity: reassigned within candidates: 471f4528 height/plan chosen; small e89 and merged dc1 complex rejected. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0, hashes identical): Corner towers fattened to full polygonal volumes with stacked arched windows, trim bands and conical caps; east tower carries louvres and an iron crest finial; five-bay Romanesque facade reads with segmental/round-arch windows in three levels, granite bands, recessed round-arch entrance with steps and three hipped wall dormers; the documented two-story rear ell is modelled to complete the T-plan (beyond the main-block footprint, as the footprint problem records); walls render brick with dark glazing instead of tan with arched slashes.
Wall colour is now written as baseColorFactor over a near-white texture so
renders show the documented material instead of the renderer's tan fallback.
Regression check: stage-5 render compared with stage 3 — opening rhythm kept
regular and on the documented bays, no unevidenced complexity added,
silhouette details checked against Section 7/photos in `cache-franklin`.
No self-score claimed; awaiting independent re-judge.
