---
nrhp_ref: 79000214
name: Gunnison, Capt. John, House
state: new-hampshire
county: sullivan
city: Goshen
address: E of Goshen on Goshen Center Rd.
gers_id: 444e5972-f0b6-4f49-8075-59ff24cd05ab
overture_version: 2
status: finished
held_reason: null
lon: -72.12693085
lat: 43.2931213
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000214.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000214.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000214
sculpt: sculpt.py
anchor:
  lon: -72.12693085
  lat: 43.2931213
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000afaf1af01e0852c085c88e3287a5454036172422210852c0741b1e0c86a54540901d0a55200852c04c7acecc82a5454008b600231e0852c05d273ff383a54540afaf1af01e0852c085c88e3287a54540
  bbox:
  - -72.1270223
  - 43.2930542
  - -72.1268394
  - 43.2931884
publishable: true
footprint_problem: too-small
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 37c72178-5351-4a30-9a11-1f22ed9dd2bc
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000214 — Gunnison, Capt. John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed. Identity: assumptive identity_held (polygon-overlap census; coords/size convergence).

## Evidence (Section 7 read; Photos PDF viewed)

1812 two-story frame house 40x20ft facing highway set back ~50ft, hipped roof, two chimneys on rear slope, two windows each side of wide central door flanked by narrow sidelights, false fanlight, five upstairs windows, 32ft front porch with roof on four columns added after 1890, each end one window down/one up (extra east first-floor), 12/8 upstairs sash, two-story rear ell 32x24ft gable roof one chimney, shed at back of ell. Photo viewed: red clapboard, white trim, full-width columned porch. Footprint compresses porch+main+ell depth.

## Match decision

All candidates polygon-overlap 1.00 in 80-acre parcel, point 228-325m away. REJECTED 984eb5a7/c0c184c5 shed-sized and 0e805021/92d2e56d as neighbouring houses. Chosen 444e5972 (133.4m2,11.5x11.6m,class house) at published coordinates 43.29333,-72.12694, north side of Goshen Center Rd; area matches main 40x20 + ell 32x24ft. identity_held assumptive (polygon census).
Chosen GERS `444e5972-f0b6-4f49-8075-59ff24cd05ab` v2, score 30.0, dist 316.6 m, area 133.4 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.12693085, 43.2931213), never the NRHP point (-72.12750635677014, 43.29601673942592).

## Model / stages / palette / heights

1. Massing: footprint-rooted main block/roof/tower forms per nomination, frame u at 20°.
2. Openings/features: doors, windows, dormers/bays/tower openings per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/belfry details, steps as documented; lettering not modelled.

Heights eave 6.2 m / total 8.6 m. Eave 6.2m/hip top 8.6m from two-story 40x20ft main block and photo proportions.
Mapillary not used — NPS text/photos were sufficient. Unseen elevations follow the documented rhythm; gaps are flagged in the match decision.
5. Fix (stage-5, judge HELD 3.40): depth uncompressed to nomination plan — porch 2.5m + main 20ft (6.1m) + ell 24x32ft (7.3x9.8m) + rear shed — extending beyond the 11.6m footprint depth, which cannot contain the documented plan; sidelights and false fanlight added at central door; five-up/four-down front rhythm kept regular.
6. Fix (stage-6, re-judge HELD 3.60, footprint 2): depth pulled back from stage-5 nomination plan (~19.9 m, well beyond 11.6 m footprint) to 12.5 m walls — porch 1.6 m + main 5.6 m (20 ft = 6.1 m) + ell 4.6 m + shed 0.7 m — keeping porch/main/ell proportions and front rhythm/sidelights/fanlight, ell depth compressed honestly since documented 32 ft ell cannot fit this footprint; ell rear windows added. Polygon-overlap identity remains assumptive.

## Judge reviews

# Judge review — 79000214 Gunnison, Capt. John, House
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Uncompress the depth: porch + 20 ft main + 32x24 ft ell are squeezed into an 11.6 m footprint depth.
footprintProblem: complex

Hipped main roof, full-width four-column porch, five upstairs windows, paired windows flanking wide central door and red clapboard/white trim match photo.
Rear ell gable and three chimneys (two rear-slope, one ell) are present.
Footprint compression distorts main/ell proportions; sidelights/false fanlight not legible.
Published-coordinate siting in the parcel is reasonable; polygon-overlap census identity remains assumptive.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: Documented porch+main+ell+shed depth now extends well beyond the 11.6 m footprint; polygon-overlap identity remains assumptive.
footprintProblem: too-small
Depth uncompressed to nomination plan (porch 2.5 m, main 20 ft, ell 24x32 ft, rear shed), sidelights and false fanlight added at wide central door.
Five-up/four-down front rhythm, four-column porch, hipped roof and three chimneys match photo; no regularity regression.
Improvement from prior mean 3.40 in geometry, but HELD because footprint fit < 3.

## Re-judge after stage 6
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Ell depth is compressed to 4.6 m vs documented 32 ft because the 11.6 m footprint cannot contain porch+main+ell+shed at full depth; identity remains assumptive.
footprintProblem: too-small
Depth pulled back from stage-5 ~19.9 m to 12.5 m walls, close to footprint depth, keeping five-up/four-down rhythm, sidelights, false fanlight, four-column porch and three chimneys; candidate verified identical to rounds/stage-6.gltf.
Regression check vs stage 3: back near stage-3 footprint extent without stage-3's cramped proportions, and front regularity/silhouette are preserved.
Same mean as stage 5 (3.60) but footprint fit 2->3 and massing 4->3, now PASS.
