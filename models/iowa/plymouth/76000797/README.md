---
nrhp_ref: '76000797'
name: St. George's Episcopal Church
state: iowa
county: Plymouth
city: Le Mars
address: 400 1st Ave., SE
gers_id: 3271eac8-6181-430e-8b29-a1bf589928aa
status: finished
held_reason: null
footprint_problem: too-big
lon: -96.16473925
lat: 42.78797316
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000797.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000797.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000797
quality:
  verdict: PASS
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 4.0, footprint_fit: 3.0}
  footprint_problem: too-big
  held_reason: null
  review_status: "independent re-judge stage 5 (did not sculpt/fix), 2026-12-31; see Independent Re-Judge section"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -96.16473925
  lat: 42.78797316
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000f0000005be78475880a58c0fc3905f9d964454098c3ee3b860a58c00d77e4fed9644540a900ce41860a58c03b45fde4de644540582e652a8e0a58c0474fdbd0de644540f90e23298e0a58c07763e6a7dd644540edbc8dcd8e0a58c04de438a6dd6445408d9d4bcc8e0a58c03c09b65bdc64454040ec962e8e0a58c06688635ddc644540176de92c8e0a58c04975f002db644540b340bb438a0a58c04370010ddb644540727f3f468a0a58c089e87c1ddd6445403de24680890a58c0b3672a1fdd6445407ea3c27d890a58c00de7751fdb644540ba06c776880a58c0cb25fa21db6445405be78475880a58c0fc3905f9d9644540
  bbox: [-96.164966, 42.787902, -96.164443, 42.7880522]
publishable: true
---

# 76000797 - St. George's Episcopal Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script, FOOTPRINTS with gersId/version/outline,
anchor = footprint ring vertex-mean). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here (only this building directory).
Status: **held pending re-judge** — stage-5 candidate built per JUDGE.md; stage-3 judge scores in front matter unchanged, no new scores fabricated.
Nomination Text+Photos PDFs digitized, read/viewed (NPS pdfhost, paced fetch,
cache in iowa-2026-12-31/nps-cache); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1881 white 40x60ft clapboard church facing west, wood-shingle gable roof, limestone foundation, vertical-board band to bottoms of arched stained-glass windows, double door in attached west tower (narthex), steeple removed c.1900 and gable extended over tower (no steeple modelled), 1963 parish hall 48x50ft at rear (east). Photo: south side four tall lancets, tower west with cross and entrance stair.

## Match decision / footprintProblem

Top candidate 3271eac8 (score 37.9, dist 2.1m, 538m2, 42.9x16.6m) covers church + connector + 1963 parish hall, far longer than the 60ft church: footprintProblem too-big; church modelled at documented size at west end, hall as lower secondary east volume.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced above.
2. Openings/features: regular doors/windows/arches at nomination/photo counts.
3. Materials/refinement: foundation/bands/cornice/trim, palette below. Candidate was stage 3, judged HELD (see JUDGE.md).
5. Fix round per JUDGE.md (HELD 3.30, footprint too-big): large dark cross proud of west gable, double door widened to 1.9m with trim pilasters/lintel, tower lancet enlarged, entrance stair widened with cheek rails; connector narrowed/lowered as shadow gap and 1963 hall lowered (eave 3.1m, ridge 4.6m) in beige trim vs white church so documented 40x60ft church dominates. Merged footprint documented, no re-match. Candidate = stage 5, HELD pending re-judge; judge scores above are stage-3, unchanged.

## Palette / heights

Wall [0.93, 0.92, 0.88, 1], roof [0.35, 0.3, 0.26, 1], accent [0.25, 0.3, 0.38, 1], texture clapboard.
Eave 4.6 m, total 8.4 m (nomination dimensions where given, else photo proportion / Overture height).

## Gaps

- Parish-hall/connector detail regularised; stained-glass colour not distinguished; north windows mirror south count from photo/text.
- Independent re-judge of stage 5 owed; regression/detail pass to be done by judge against nomination/photos.

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix), 2026-12-31. Verified `candidate.gltf`
is byte-identical to `rounds/stage-5.gltf`; `render.png` is newer than
stage 5 (not stale), with opposite-view renders checked where the documented
front faces away. Scored against nomination evidence in this README and the
NPS cache (`iowa-2026-12-31/nps-cache`) where present; no Overpass.

| Category | Score |
|---|---|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 4.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.50** |

Verdict: **PASS** (pass = mean >= 3.5, no category < 3, footprint fit
>= 3); status `finished`, footprint_problem `too-big`, publishable:
true.

West cross, double door and entrance stair verified legible in opposite view; lowered beige hall + shadow-gap connector subordinate to white 40x60ft church with four south lancets. Whole merged outline modelled, so fit 3.0 despite too-big footprint.
