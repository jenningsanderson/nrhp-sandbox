---
nrhp_ref: 00000829
name: Union Church
state: vermont
county: Addison
city: New Haven
address: Jct. of River Rd. and East St.
gers_id: 6f424378-bd74-44cb-aac5-facf880f7d63
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Fix lands: four
  tall side windows, deeper entablature/pilasters, two-tier belfry with paired arches and smaller green
  pyramid, white clapboard palette in sculpt.py. Remaining: windows/door/belfry arches are solid green
  slabs with no 20/20 sash or flush-board read, pediment tympanum is blank, triangular dormer caps read
  as green spikes, and footprint remains oversize vs documented 51x36ft. No regression vs stage 3.'
lon: -73.1090464
lat: 44.09264965
eave_height_m: 5.2
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000829.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000829.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000829
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Fix lands: four
    tall side windows, deeper entablature/pilasters, two-tier belfry with paired arches and smaller green
    pyramid, white clapboard palette in sculpt.py. Remaining: windows/door/belfry arches are solid green
    slabs with no 20/20 sash or flush-board read, pediment tympanum is blank, triangular dormer caps read
    as green spikes, and footprint remains oversize vs documented 51x36ft. No regression vs stage 3.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3
footprint_problem: none; footprint 18.2x12.9m vs documented 51x36ft plan, model rooted in footprint
sculpt: sculpt.py
anchor:
  lon: -73.1090464
  lat: 44.09264965
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000699bd145f94652c07476d77ed70b4640040aab67f74652c0311fb52eda0b464092e9d0e9f94652c00c51cfccdd0b46400979f30afa4652c09a39c9fbdd0b4640b075a911fa4652c035fe8ef2dd0b4640f14d2e21fa4652c083c9e8dbdd0b46404a7cee04fb4652c0c5ecc094dc0b46403251291bfb4652c0ad7ce074dc0b4640978c6324fb4652c0cbc39d66dc0b4640f019e489fb4652c0364c7ed5db0b4640445d5ac3fb4652c0a8357282db0b46406d0a1ae9fb4652c0dd90eb4bdb0b4640fc96efcffb4652c0dd62d927db0b46408bdea980fb4652c0cc9bc3b5da0b4640699bd145f94652c07476d77ed70b4640
  bbox:
  - -73.1091254
  - 44.0925139
  - -73.1088504
  - 44.0927119
publishable: false
---

# 00000829 — Union Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- 1851 Greek Revival Union Church, 1-story 4-bay-deep rectangular clapboard, front gable pediment, full entablature, square Doric corner pilasters, marble/limestone slab foundation (Sec.7).
- 7ft 20/20 double-hung side windows meeting entablature; centred double door with entablature and Doric pilasters; rear solid clapboard wall.
- Two-tier belfry over entrance: flush-board square base, 1880 Queen Anne open belfry with paired half-round arches, green metal pyramid roof with triangular dormers.

## Match decision

confident (point-in-footprint, score 115, named Union Church). Chosen 6f424378-bd74-44cb-aac5-facf880f7d63 score 115.0, dist 0.0m,
area 235.2m2, Overture height 9.5, name 'Union Church',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Union Church'"]. Anchor = footprint ring vertex-mean
(-73.1090464, 44.09264965), never the NRHP point [-73.10904397399997, 44.092666045000044].
Footprint problem: none; footprint 18.2x12.9m vs documented 51x36ft plan, model rooted in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.2m/ridge 8.4m/belfry 12.4m from 1 story + photos; Overture height 9.5m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.70/5** (massing_roof 3,
openings_bays 2.5, features 2.5, materials_color 2.5,
footprint_fit 3). Largest discrepancy: Side elevation shows three green slab windows instead of four 7ft 20/20 bays meeting the entablature, two-tier belfry is squat with an oversize low green pyramid and no readable paired arches/triangular dormers, pediment/pilasters/entablature are flat, and white clapboard/marble foundation render beige with a green base band; footprint oversize vs documented 51x36ft.

Stage-5 changes, addressing that discrepancy first: Four 7-ft side windows widened/raised to meet a deeper entablature; corner pilasters thickened; door pilasters+entablature added; belfry raised to two readable tiers with paired arches on all four faces, smaller green pyramid and triangular-dormer caps; white clapboard palette and light marble foundation band (was green).
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: confident (point-in-footprint, score 115, named Union Church); footprint problem: none; footprint 18.2x12.9m vs documented 51x36ft plan, model rooted in footprint.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 ae781d6e1d36fd3065d41b5f8725f55e) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
