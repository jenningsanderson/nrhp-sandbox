---
nrhp_ref: '72000196'
name: Tombstone Courthouse
state: arizona
county: cochise
city: Tombstone
address: 219 E. Toughnut
gers_id: 2d535ff6-f380-4bbf-a343-a1ccc63791cf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.06896591
lat: 31.71224106
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000196
sculpt: sculpt.py
anchor:
  lon: -110.06896591
  lat: 31.71224106
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e00000000ac8e1c69845bc0d1df956e5cb63f4047e28a306a845bc0ee201bed5db63f40ed516e916a845bc078b471c45ab63f40a59f70766b845bc03c9688015cb63f40632074756c845bc02ebf78ab53b63f409390a3946b845bc011da177552b63f40ab590cc36c845bc099c8169348b63f402f2af3a06a845bc059411da045b63f40e27bda3c69845bc048f3114251b63f40a77dce3868845bc048275cd94fb63f401ee27a6f67845bc0b6deca6d56b63f403c6bb75d68845bc0c7b94db857b63f40605b3ffd67845bc03d26f7e05ab63f4000ac8e1c69845bc0d1df956e5cb63f40
  bbox:
  - -110.0691383
  - 31.7119999
  - -110.0688132
  - 31.7123707
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000196 — Tombstone Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge. Judge scores in JUDGE.md are for stage-3.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Two-story red brick cruciform courthouse 76ft wide x 116ft long, white stone quoins/dripstone, dentilled eaves and gable pediments, front porch on four square pillars, one-story cupola/observation tower with mansard roof and gingerbread cresting/widow's walk, chimney in photo. Photo 1 viewed.

## Match decision

Chosen GERS `2d535ff6-f380-4bbf-a343-a1ccc63791cf` v2, score 25.0, dist 152.9 m,
area 679.6 m², name 'Tombstone Courthouse', sources ['OpenStreetMap', 'Microsoft ML Buildings']. Named exact 'Tombstone Courthouse' despite NRHP point 152.9m off (point error); area 679.6m2, 39.0x25.1m vs documented 35.4x23.2m convergence. Nearest unnamed rejected. Identity flag: point-error reassignment.
Anchor = footprint ring vertex-mean (-110.06896591, 31.71224106), never the NRHP point
(-110.07007962899996, 31.71092124200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 39.0×25.1 m on footprint axes
   (u at -112.3°, offset (6.7,0.2) within footprint), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows on the modelled walls per Section 7/photos.
3. Refinement: bands/cornices, attached porches/canopies, chimneys/crosses/signs only as documented;
   lettering not modelled.

5. Fix round (stage-5, vs stage-3 judge): massing set to documented 76x116ft with 40ft shaft; cupola enlarged to prominent mansard observation tower with windows on all faces and widow's-walk cresting rails; porch enlarged (4 square pillars); rear/side openings moved onto modelled shaft/wing walls (were on bbox). Regression check: no added
   complexity without nomination/photo evidence; window regularity retained/restored.

Heights eave 7.6 m / total 10.8 m from nomination form and photo proportion.
Wall [0.6, 0.36, 0.29, 1], roof [0.42, 0.4, 0.38, 1], accent [0.9, 0.87, 0.8, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or footprint identity was the limiting factor.

## Judge reviews

# Judge review — 72000196 (Cochise, az3-0)

Independent judge (did not sculpt). Evidence: nomination Text/Photos in cache-az3-0 (Section 7/inventory form as available; not-digitized cases noted in critique), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with photo sheets. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: cupola/observation tower is tiny and buried in intersecting roofs, losing the prominent mansard cupola with cresting that dominates the photo
footprintProblem: none

## Critique
Cruciform 2-storey red-brick mass, regular windows, front porch on pillars, bands and chimney are present; named footprint size converges with documented 76x116 ft despite erroneous NRHP point. But roof planes overwhelm the crossing, quoins/dripstone/gingerbread are token, porch is undersized.

## Regression/detail check
Windows regular, chimney present; silhouette failure is cupola scale/placement, not invented detail.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix). Evidence: nomination Text/Photos in cache-az3-0 (photo sheets viewed; text-only/not-digitized cases noted), stage-5 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with evidence and stage-3 render. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: cupola/observation tower is still small and partly buried in intersecting roofs versus the prominent mansard cupola dominating the photo
footprintProblem: none

### Critique
Cruciform 2-storey mass at documented 76x116ft, regular windows, enlarged porch on four square pillars and widow's-walk cresting rails are improvements. Quoins/dripstone/gingerbread remain token, walls render pale rather than red brick, and the mansard cupola lacks the photo's height/presence; named-footprint identity held due to erroneous NRHP point.

### Regression/detail check
Porch/cupola enlargement is evidence-based, no regression; windows regular, cresting present but token, chimney present, no signage issue.
