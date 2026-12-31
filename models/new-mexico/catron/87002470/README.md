---
nrhp_ref: '87002470'
name: Mogollon Baldy Lookout Cabin
state: new-mexico
county: catron
city: Mogollon Baldy Peak
address: Gila National Forest
gers_id: e1850317-b0bb-481d-8299-96dc0331f506
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
lon: -108.59435655
lat: 33.27164945
eave_height_m: 3.1
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002470.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002470.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002470
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 15cf118c-2399-4971-a84a-f09f8c7a614b
  judge_agent: c53bdb1c-4caf-42f4-aaa5-430c03bf9b9b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.59435655
  lat: 33.27164945
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000556ccceb08265bc06cddbc27c5a2404030629f000a265bc0d6a1e41fc7a2404095c84ff40a265bc089dcc2a9c5a24040b9d27cdf09265bc01f189bb1c3a24040556ccceb08265bc06cddbc27c5a24040
  bbox:
  - -108.5944186
  - 33.2715971
  - -108.5942945
  - 33.2717018
publishable: false
---

# 87002470 — Mogollon Baldy Lookout Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Status held awaiting
independent judge; no judge scores claimed. Index/county README are the
coordinator's; not touched here.

## Evidence (Section 7 read; photos viewed where digitized)

Lookout cabin beside steel fire tower: log cabin with steep gable roof, small window in gable end, chimney; tower is separate alt footprint and not modelled under cabin ref. Text PDF not digitized (placeholder); Photos PDF viewed (tower + cabin). Form details beyond photo are inferred, flagged.

Nomination PDFs cache-first in tranche cache-nm1 (previous attempt's cache
reused; no new NPS fetch needed). Mapillary not used.

## Match decision

Chosen GERS `e1850317-b0bb-481d-8299-96dc0331f506` v2, score 58.4,
dist 2.5 m, area 65.7 m², Overture name
'Mogollon Baldy Cabin', evidence ['dist 2.5m', "name-sim 0.83 'Mogollon Baldy Cabin'"]. Score 58.4 dist 2.5m name Mogollon Baldy Cabin; tower alt 55.5 rejected as separate structure. Footprint 9.1x7.3m may include porch. Anchor vertex-mean.
Anchor = footprint ring vertex-mean (-108.59435655, 33.27164945), never the
NRHP point (-108.59438542499998, 33.27159377100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof form as documented (u axis
   -47.2°; see sculpt.py Stage 1).
2. Openings/features: doors/windows/bays per Section 7/photos (Stage 2).
3. Refinement: bands/parapets/porch/canopy/chimneys/steps/signage forms as
   documented; lettering not modelled (Stage 3).

Heights eave 3.1 m / total 5.2 m from nomination form,
photo proportion and Overture height None. Footprint problem:
may include porch; text not digitized. Gaps/inference are flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm.

## Stage 5 fix round (2026-12-30, HELD mean per JUDGE.md; no new scores)

Largest discrepancy addressed: Roof ridge lowered 5.2->4.6 and lightened to galvanized metal; horizontal log-course banding, stone foundation band, smaller dark windows, sloped porch roof. Tower remains excluded.
Regression check vs stage 3: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); silhouette identity
feature rebuilt at proper scale per Section 7/photos; FOOTPRINTS and anchor
unchanged. `rounds/stage-5.gltf` = no-argument `candidate.gltf` (verified
identical). Verdict remains HELD pending independent re-judge; no new scores
claimed here.

## Stage 6 fix round (2026-12-30, second fix; HELD per stage-5 re-judge in JUDGE.md; no new scores)

Largest discrepancy addressed: Roof overhang tightened and ridge eased (4.6->4.5) so the light metal roof no longer reads as an oversized slab; log courses now thin dark chinking lines between log walls (wall baseColorFactor carries the log brown) instead of regular pale stripes; projecting log ends at corners; porch given deck and three posts (duplicate stage-3 porch slab deleted); window trim frames.
Systemic material fix: wall colour is now carried as explicit glTF
`baseColorFactor` (evidence WALL colour) with a light material texture via
`write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6)`, so
walls no longer render beige in texture-blind renderers; roof/trim/accent
materials already carried baseColorFactor and were re-verified.
Regression check vs stage 5: window regularity/bay rhythm preserved or
regularized (no irregular/overlapping openings added); FOOTPRINTS, anchor
and GERS unchanged. `rounds/stage-6.gltf` = no-argument `candidate.gltf`
(verified byte-identical). Verdict remains HELD pending independent
re-judge; no new scores claimed here.

## Judge reviews

# Judge — 87002470 Mogollon Baldy Lookout Cabin (catron)

Independent judge (did not sculpt this model). Rendered candidate.gltf in two
opposite isometric z-buffer views (judge-nm1/87002470-render2.jpg, sheet
87002470-sheet2.jpg) and compared against nomination Section 7 text and
Photos PDF pages actually viewed (or not-digitized placeholder where noted).
Wall material judged from embedded texture colour, not the pipeline
renderer's default tan. Pass bar: mean>=3.5, no category<3, footprint>=3.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 2.5/3.0/2.5/3.0/3.5 = 2.9
Verdict: HELD
Largest discrepancy: Roof is an oversized dark slab versus moderate-pitch metal roof in photos
footprintProblem: too-big

## Critique

Photo-only (text not digitized); tower correctly excluded as separate structure. Porch posts, door/window placement, chimney and dark log-brown texture are recognizable. Horizontal log walls, stone foundation/piers and light metal roof absent; windows pale. Footprint may include porch = too-big.

Regression/detail check: window regularity, bay rhythm and silhouette
details (portico/pediment, parapet, tower/spire, dormers, chimneys,
signage/ornament) were checked explicitly against the photos/text above;
defects named there are the fix-round targets, in largest-discrepancy order.

## Re-judge (stage 5)

Independent re-judge (did not sculpt or fix this model). Rendered
rounds/stage-5.gltf in two opposite isometric z-buffer views
(judge-nm1-re/87002470-s5a.jpg, 87002470-s5b.jpg; sheet in judge-nm1-re/)
with stage-3 view 87002470-s3a.jpg for regression, and compared against
nomination Section 7 text and Photos PDF pages viewed (or
not-digitized placeholder where noted). Wall material judged from
embedded texture colour. Pass bar: mean>=3.5, no category<3,
footprint>=3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 3.0/3.0/3.0/3.0/3.5 = 3.1
Verdict: HELD
Largest discrepancy: Roof remains an oversized light slab and log-course stripes are over-regular
footprintProblem: too-big

### Re-judge critique

Photo-only (text not digitized); tower correctly excluded. Moderate-pitch light metal roof, log banding, stone base, porch, chimney and smaller dark windows improve on stage 3's dark roof slab. Regression: stripes read as siding rather than horizontal logs, porch support is sparse and footprint may include porch (too-big).

## Re-judge (stage 6)
Photo-only: moderate light metal roof, dark log walls with thin chinking and projecting log ends, stone base, three-post porch and chimney match the cabin photos; tower correctly excluded. Roof/chimney still read oversized and footprint may include porch.
Re-judge scores: 3.5/3/3.5/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Roof/chimney oversized; footprint may include porch
footprintProblem: too-big
