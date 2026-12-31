---
nrhp_ref: '80000329'
name: Fairbanks, Franklin, House
state: vermont
county: Caledonia
city: St. Johnsbury
address: 30 Western Ave.
gers_id: 6d4eddc7-d722-43ac-8183-08b05168a101
status: held
held_reason: 'below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Stage-5 fix partly
  lands: villa compacted from c.42m of abutting blocks, arched entry/arcaded loggia/polygonal bays on
  front facade, gable dormers with finials/semicircular windows, bracketed cornice/hoods, articulated
  chimneys. Remaining: masses still sprawl and read as three cream blocks, walls cream where photos show
  a dark-painted villa, porch/bay detail token, eastern inn additions not modelled inside the merged 1,194m2
  footprint, so footprint fit cannot pass.'
lon: -72.027373225
lat: 44.4174836125
eave_height_m: 7.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000329
quality:
  verdict: HELD
  score: 2.5
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Stage-5 fix partly
    lands: villa compacted from c.42m of abutting blocks, arched entry/arcaded loggia/polygonal bays on
    front facade, gable dormers with finials/semicircular windows, bracketed cornice/hoods, articulated
    chimneys. Remaining: masses still sprawl and read as three cream blocks, walls cream where photos
    show a dark-painted villa, porch/bay detail token, eastern inn additions not modelled inside the merged
    1,194m2 footprint, so footprint fit cannot pass.'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 2.5
  - 2.0
footprint_problem: 'merged/oversize: 1,194m2 footprint spans house + inn additions; model is historic
  main section + 3-story wing + barn portion only, eastern additions not modelled'
sculpt: sculpt.py
anchor:
  lon: -72.027373225
  lat: 44.4174836125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000cadc216ac70152c0ff7d213f76354640283b472ec90152c024a82be9723546403244a918c20152c0466925636b35464090b3fa34b80152c0e28f47156a35464049a8740bb80152c0c8b19a536e354640b32781cdb90152c062d284926e3546407d87eccdb90152c080bd1d3c6e3546402d90453fbf0152c0af2715e86e3546403fcd2445bf0152c062b8df466f354640b559ab2cc00152c0d32b0a606f35464027b6cc33c00152c0023addc36f35464014179172c10152c079e008f76f354640d252793bc20152c01abe2abc70354640b422c55bc20152c0bb59cd8470354640e2975533c60152c09b1a0d8574354640faab110bc60152c0acb310d374354640cadc216ac70152c0ff7d213f76354640
  bbox:
  - -72.0279041
  - 44.4172999
  - -72.0268582
  - 44.4176711
publishable: false
---

# 80000329 — Fairbanks, Franklin, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 2.5-story 3x4-bay balloon-frame hip-roofed Italian Villa house, asphalt shingles, clapboards, brick foundation, irregular plan: asymmetrical main section, three-story wing, two-level gable barn (nomination description).
- Decked hip roof, gable dormers with turned finials and semicircular windows, bracketed cornice, roll mouldings, bracketed door/window hoods, bay windows, articulated chimneys with recessed panels.
- Chosen footprint is a merged 84.7m-long complex (1,194m2) including later inn additions; historic house masses modelled in western/central portion rooted at NRHP point. Photos show villa massing/bays/dormers.

## Match decision

confident identity (point-in-footprint + name 'Fairbanks Inn') but footprint merged/oversize. Chosen 6d4eddc7-d722-43ac-8183-08b05168a101 score 106.2, dist 0.0m,
area 1193.6m2, Overture height 10.9, name 'Fairbanks Inn',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.65 'Fairbanks Inn'"]. Anchor = footprint ring vertex-mean
(-72.027373225, 44.4174836125), never the NRHP point [-72.02704233899993, 44.41731492800005].
Footprint problem: merged/oversize: 1,194m2 footprint spans house + inn additions; model is historic main section + 3-story wing + barn portion only, eastern additions not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.6m/main ridge 10.8m, wing to 12.2m; Overture height 10.9m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.5 (massing/roof 2.5,
openings/bays 2.5, features 2.5, materials/color
3.0, footprint fit 2.0). Largest discrepancy:
Historic villa is stretched into three abutting blocks totalling c.42m inside the merged 1,194m2 inn footprint, losing the compact asymmetrical Italian Villa composition in the photos; the arched entry, arcaded porch and polygonal bay windows of the front facade are absent (bay windows are flat boxes on a side face), gable dormers with finials/semicircular windows are token boxes, and fenestration is uniform across all three blocks. Eastern inn additions are not modelled. Identity: confident identity (point-in-footprint + name 'Fairbanks Inn') but footprint merged/oversize. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Historic villa compacted from three abutting blocks totalling c.42m to the photographed asymmetrical composition (main section, three-story wing, two-level barn, c.28m) inside the merged inn footprint, eastern inn additions still not modelled; arched entry, arcaded loggia porch with pierced railing and chamfered posts, and polygonal bay windows modelled on the front facade (was flat boxes on a side face); gable dormers with turned finials and semicircular windows, bracketed cornice and window hoods, articulated chimneys with recessed panels; fenestration varied by mass instead of uniform across all three blocks; wall colour written as baseColorFactor.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
