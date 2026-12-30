---
nrhp_ref: 83004184
name: Carson Valley Improvement Club Hall
state: nevada
county: douglas
city: Minden
address: 1606 Esmeralda Ave.
gers_id: fe9d22a3-2de2-492d-8e6e-d18d8609a3bb
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.76417601666667
lat: 38.95319366666667
eave_height_m: 8.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004184.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004184.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004184
anchor:
  lon: -119.76417601666667
  lat: 38.95319366666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000fe555e7e2f05dc0f8302020047a4340281fcc37ecf05dc072207fc40a7a4340fdf26ed1eef05dc0588748f2017a43408f0dee18e8f05dc0c6ab0727fd7943407872970ee7f05dc059e9a4ad007a4340977d0d77e4f05dc072d586d4fe7943400fe555e7e2f05dc0f8302020047a4340
  bbox:
  - -119.7645763
  - 38.9530381
  - -119.7638491
  - 38.9534536
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.5
  - 3.0
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 18892964-59e5-4f4c-8719-3aa906bab923
  judge_agent: 16e6467a-13a7-45cc-a124-a331fa67029b
  fix_agent: 42b896cb-b5c0-451c-a205-775676ec4ea8
  rejudge_agent: 524aac28-ad3c-41e9-a16a-771d28b2e5bc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004184 — Carson Valley Improvement Club Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Section 7 read; Photos PDF viewed (cache tranche2-1). 1912 CVIC Hall 2-story brick vernacular Classical Revival, rectangular 50x105ft, low-pitch hip roof, semi-elliptical arched double-door entry fan tympanum central symmetric facade, parapet cornice rowlock brick, herringbone brick 2nd story, double-hung sash (Photo 1).

## Match decision

score 38.5 at 1.5m BUT merged block footprint 1585m2; 50x105ft hall modelled near NRHP point, fit low. Duplicate candidate fe9d22a3 also listed for 00000338 (rejected there). Chosen fe9d22a3-2de2-492d-8e6e-d18d8609a3bb v1, 1585.0 m2, dist
1.5 m, score 38.5, sources ['OpenStreetMap'], evidence
['dist 1.5m']. Anchor = footprint ring vertex-mean (-119.76417601666667, 38.95319366666667),
never the NRHP point. No Mapillary used (NPS photos sufficient).

## Model / stages / heights

1. Massing: footprint-rooted main volume 32.0x15.2 m
   (frame u at 156 deg) + wings/roof per evidence.
2. Openings/features: 7 front / 3 side bays,
   2 stories, principal entry.
3. Materials/refinement: brick texture, palette from text/photos,
   features: archdoor, parapet, band, steps; sign lettering not modelled.

Heights: eave 8.2 m, total 9.6 m (text/photos;
Overture height None). Gaps/inference labelled in sculpt.py
docstring; unseen elevations follow documented bay rhythm.

## Stage 5 (fix round)

Judge largest discrepancy addressed first: centred semi-elliptical arched entry enlarged with fan tympanum, symmetric bays (centre bay removed), hip roof raised above parapet with rowlock cap, herringbone cue band; orientation verified vs 50x105 ft text, merged-footprint flag retained. Regression/detail pass: generic all-elevation grids reduced where they contradicted documented openings; window regularity/bay rhythm retained; no new silhouette features without nomination evidence. `rounds/stage-5.gltf` = `candidate.gltf` (hash-verified in run report); package rebuilt with stage 5. Still HELD pending independent re-judge; quality scores unchanged until re-judged.

## Judge reviews

# Judge review — 83004184 Carson Valley Improvement Club Hall

Independent judge (did not sculpt this model; stage-3 candidate judged as-is,
no geometry changed by the judge). Render of `candidate.gltf` compared
against nomination Section 7 evidence and Photos PDF (cache tranche2-1),
plus footprint/match record in README/tranche2-1.json. Regression/detail
pass: window regularity/bay rhythm and silhouette details checked against
NPS text/photos; generic all-elevation bay grids and token features were
penalised where they contradict documented openings/features. Note: the
pipeline PNG renderer painter-sorts triangles, so some diagonal/X artefacts
in renders were discounted where sculpt.py geometry is sound.

Final scores: massing/roof 2.5, openings/bays 2.5, features 2.0, materials/color 3.0, footprint fit 1.5 (mean 2.30)

footprintFit: 1.5
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Merged block footprint (1,585 m2) and model is 32.0x15.2 m vs documented 50x105 ft (15.2x32.0 m — check orientation); arched entry/fan tympanum not on readable front, hip roof sunken inside parapet cage.

Fixes for next round:
- Footprint problem: merged footprint, placement near NRHP point only; verify long-axis orientation vs street
- Semi-elliptical arched double-door entry with fan tympanum centred on symmetric facade
- Low-pitch hip roof above parapet cornice (rowlock brick); herringbone 2nd-storey brickwork cue

Stage-5 fix applied (sculptor, not a re-judge): centred semi-elliptical arched entry enlarged with fan tympanum, symmetric bays (centre bay removed), hip roof raised above parapet with rowlock cap, herringbone cue band; orientation verified vs 50x105 ft text, merged-footprint flag retained. Scores/verdict above remain the stage-3 gate result pending independent re-judge of stage 5.

## Re-Judge (stage-5, independent)

Independent re-judge (did not sculpt/judge/fix this model; stage-5 `rounds/stage-5.gltf` = candidate rendered with pipeline renderer and compared against nomination Section 7 evidence/README and Photos cache tranche2-1 thumbs; painter-sort diagonal/X artefacts discounted where geometry is sound, far-side features credited only where visible or documented in stage-5 fix).

Re-Judge scores: massing/roof 2.5, openings/bays 2.0, features 2.5, materials/color 3.0, footprint fit 1.5 (mean 2.30)

footprintFit: 1.5
footprintProblem: true

Verdict: **HELD** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; shipped with quality noted either way)

Largest discrepancy: Arched entry/fan tympanum not legible on visible elevation under a huge dark hip slab; merged 1,585 m2 block footprint remains controlling.
