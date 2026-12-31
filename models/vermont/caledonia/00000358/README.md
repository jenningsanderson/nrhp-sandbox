---
nrhp_ref: 00000358
name: Building at 143 Highland Avenue
state: vermont
county: Caledonia
city: Hardwick
address: 143 Highland Ave.
gers_id: af04fbd6-28a2-43c4-a9fe-04d020b661dc
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stage-5 fix lands:
  three-sided 2-story front bays with paired centre/side sash, rear 2-story porch with posts/balustrades/decks
  and basement wall, shortened 5x4-bay block, white walls. Regression/remaining: centred entry is buried
  under a huge white triangular porch slab spanning bay to bay (stage 3 had a small canopy), dormers still
  read gabled/triangular not single-light shed, chimneys dark masonry not brick, gable-end fenestration
  sparse vs photo 1.'
lon: -72.36821745833333
lat: 44.50609440833333
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000358.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000358.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000358
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stage-5 fix lands:
    three-sided 2-story front bays with paired centre/side sash, rear 2-story porch with posts/balustrades/decks
    and basement wall, shortened 5x4-bay block, white walls. Regression/remaining: centred entry is buried
    under a huge white triangular porch slab spanning bay to bay (stage 3 had a small canopy), dormers
    still read gabled/triangular not single-light shed, chimneys dark masonry not brick, gable-end fenestration
    sparse vs photo 1.'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 3.5
footprint_problem: 'none: footprint bumps are the front bay windows / rear porch zone; model rooted in
  main rectangle'
sculpt: sculpt.py
anchor:
  lon: -72.36821745833333
  lat: 44.50609440833333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000e5652dd921752c08f99fa2fc6404640097140a6901752c0ef79596ec4404640e0675c38901752c0dcac0b89c5404640871ff708901752c048ed3488c5404640811da44c8f1752c0db300a82c740464004b7a4598f1752c0c94f4fc4c7404640f20698f98e1752c0b754efbac8404640b62a2e33911752c081f33d7eca4046408cc28943911752c004482355ca404640a4778599911752c01be61599ca404640d36bb3b1921752c0db8c2ecac74046403218c858921752c005b0b783c74046400e5652dd921752c08f99fa2fc6404640
  bbox:
  - -72.3683389
  - 44.5059946
  - -72.3681015
  - 44.5061828
publishable: false
---

# 00000358 — Building at 143 Highland Avenue

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 2.5-story 5x4-bay clapboard tenement (c.1889), eaves-front, asphalt gable roof, granite foundation, two brick ridge chimneys (Section 7).
- South front: centred entry flanked by 2-story three-sided bay windows in bays 2 and 4, each capped by a single-light shed dormer; 2/2 sash (1/1 in bay side panels).
- Rear (north): 2-story 5-bay shed-roofed porch over two-thirds of wall, centred two-light shed dormer, full-height basement wall. Photos 1-2 show front/rear and gable ends.

## Match decision

confident (nearest footprint 1.7m, 5x4-bay plan and bay-window bumps match). Chosen af04fbd6-28a2-43c4-a9fe-04d020b661dc score 38.3, dist 1.7m,
area 232.0m2, Overture height 12.6, name None,
evidence ['dist 1.7m']. Anchor = footprint ring vertex-mean
(-72.36821745833333, 44.50609440833333), never the NRHP point [-72.36810476899996, 44.50607799000005].
Footprint problem: none: footprint bumps are the front bay windows / rear porch zone; model rooted in main rectangle.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.2m/ridge 10.6m from 2.5 stories in photos; Overture height 12.6m is above ridge (ML), not used as eave.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.8 (massing/roof 2.5,
openings/bays 2.5, features 2.5, materials/color
3.0, footprint fit 3.5). Largest discrepancy:
Front bay windows are flat rectangular boxes with one window per floor, not 2-story three-sided bays with paired 2/2 centre and 1/1 side sash; shed dormers render as gabled dormers, rear 2-story porch is two floating slabs with no posts/rails/decks (columns misplaced inside the front wall), full-height rear basement is absent, and chimneys are green accent blocks, not brick. Main block is also too deep for the 5x4-bay photo proportions. Identity: confident (nearest footprint 1.7m, 5x4-bay plan and bay-window bumps match). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Main block shortened to the photographed 5x4-bay proportions; front bays rebuilt as 2-story three-sided bay windows (paired 2/2 centre sash, 1/1 side panels, panelled aprons, shed caps); gabled dormers replaced by single-light shed dormers front and two-light shed dormer rear; rear 2-story porch rebuilt with decks, six posts, balustrades both levels, shed roof and a full-height stone basement wall with windows/door below it; misplaced front columns removed; chimneys are dark masonry (brick-red is outside the 4-material palette) with trim caps; walls whitened and wall colour now written as baseColorFactor over a near-white clapboard texture so renders show it.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
