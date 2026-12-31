---
nrhp_ref: 03001259
name: Colby City Hall
state: kansas
county: thomas
city: Colby
address: 585 N. Franklin Ave.
gers_id: 4e96440a-c652-4230-8cbe-3d60e522fdcd
overture_version: 3
status: held
held_reason: score30.6 size convergence, nearest rejected fire addition
lon: -101.04552757
lat: 39.39882377
eave_height_m: 5.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001259
sculpt: sculpt.py
anchor:
  lon: -101.04552757
  lat: 39.39882377
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e1a018b4eb4259c048a1d1c20ab34340f9e2e6afeb4259c0d200de0209b34340bf60dcb2e84259c072f8a41309b343401e801eb4e84259c0c680368309b343401f9d5f39e74259c096fc998b09b3434084d89942e74259c029c46d7e0db34340b33ff5b4e84259c0d5c5127b0db343409bfd26b9e84259c0cdc8207711b34340287e8cb9eb4259c0c290306711b343400a20c6b5eb4259c08ddfcac80fb34340abbb687eeb4259c016399f950fb343408841aa72eb4259c072207fc40ab34340e1a018b4eb4259c048a1d1c20ab34340
  bbox:
  - -101.0456375
  - 39.3987125
  - -101.0453628
  - 39.3989705
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: score30.6 size convergence, nearest rejected fire addition
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001259 — Colby City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate.

## Evidence

Section 7 read; Photos PDF viewed (front + wing detail). c.1936 one-story+basement Art Deco native limestone, original 94x52 ft, 25.5x42.5 ft SE ell, west front, stepped chevron parapet, pointed-arch centre window with 1936 keystone over double doors, three-light wing windows with segmented lintels, basement windows, smooth water table, deck roof originally tile now white latex. 1950 NE fire addition, 1960s ell second story, 1976 connector are non-contributing.

## Match decision

Rejected nearest GERS 3163cd0b-23e1-48dc-a1a9-0c73177a35e8 (score 32.9, dist 7.1 m, 298 m2, NE of centre) as the 1950 fire-department addition footprint. Chose GERS 4e96440a-c652-4230-8cbe-3d60e522fdcd v3, score 30.6, dist 9.4 m, area 530.4 m2: its main block is 15.8 x 28.5 m = documented 52 x 94 ft with east ell, west front on Franklin. Margin -2.3 vs rejected nearest; identity confidence high by size/address convergence, but score<34 so identity_held flagged. Anchor = footprint ring vertex-mean, never NRHP point.

## Model / stages / palette / heights

1. Massing: original block + SE ell, deck-roof slabs, chevron projection/parapet.
2. Openings: west wing/basement windows, arched centre window + double door, north/south pairs, ell windows/door.
3. Refinement: water table + lintel bands, pilasters, chevron band, steps, chimney. Lettering not modelled; pointed arch approximated by arch primitive; unseen elevations follow documented rhythm. Fire addition (separate footprint) not modelled. Mapillary not used - NPS sufficient.

Heights eave 5.2 m / total 7.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above.

## Judge reviews

# Judge — 03001259 Colby City Hall (independent judge, stage-3 candidate)

Scores: 4/4/3/4/4 = 3.8
Verdict: PASS
Largest discrepancy: The west facade is flat — Section 7 describes stepped setbacks (centre chevron forward, inner wing segments set back, outer segments far forward), but the model has one facade plane with shallow pilaster boxes, so the Art Deco stepping reads only in the chevron parapet.
footprintProblem: none

Evidence checked: Section 7 (c.1936 one-story + basement Art Deco native limestone, original 94x52 ft, 25.5x42.5 ft SE ell, west front lengthwise to street, stepped chevron parapet, large pointed-arch centre window with segmented arch/1936 keystone over double doors, three-light wing windows with segmented lintels, basement windows, smooth water table, deck roof originally tile now white latex; 1950 NE fire addition and 1976 connector non-contributing) and Photos PDF west facade; render of candidate.gltf (viewed from SE, front verified in sculpt.py: u=east, front at west u=-9.4).

Critique: Main block (15.8x28.3 m = documented 52x94 ft) and SE ell dimensions, one-story-plus-basement height, white deck-roof slabs, limestone palette, water-table/lintel bands, centre chevron projection with arched window over double doors, three windows per wing plus basement windows, and ell openings all match the evidence; correctly rejecting the nearer NE fire-addition footprint gives a convincing identity despite score 30.6. Features are capped at 3: pointed arch is approximated by a round arch, 1936/Colby City Hall lettering is only a band, segmented lintels/keystones and rusticated coursing are bands not detail, facade setbacks are missing (above), and the small roof chimney is not documented in Section 7.

Regression/detail check: Window rhythm regular with no irregular overlap; silhouette check — chevron parapet (not a tower/spire) correct, no dormers or signage invented beyond the lettering band. No regression-style complexity; remaining gaps are simplifications, not inventions.
