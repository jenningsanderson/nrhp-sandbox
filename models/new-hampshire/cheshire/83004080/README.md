---
nrhp_ref: 83004080
name: Strong, Capt. Richard, House
state: new-hampshire
county: cheshire
city: Dublin
address: Peterborough Rd.
gers_id: b891775e-97d4-4140-86c6-d02141a39574
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (cheshire-8): ASSUMPTIVE identity_held: nearest
  b891775e 160.5m2 dist47.0m score0, next 162m rejected; stepped outline (west main
  block + east ell block) converges with brick-end main + east ells. 25-50m band justified
  by isolation + stepped form. Chosen GERS... footprint fit 3 (JUDGE, mean 3.4 HELD)'
lon: -72.0287789
lat: 42.9036374
eave_height_m: 6.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004080
sculpt: sculpt.py
anchor:
  lon: -72.0287789
  lat: 42.9036374
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003ebf396dd70152c026451acbaa7345402c1d6272d90152c0de7eafd7aa73454008baac78d90152c0bc52e0aea87345406239f878d70152c003194ba2a8734540a4fa7376d70152c03ee94482a97345404bb846bad50152c0af2e5d77a9734540e67c0cb1d50152c096e01e95ac734540f7e1c567d70152c0259b06a0ac7345403ebf396dd70152c026451acbaa734540
  bbox:
  - -72.0288984
  - 42.9035838
  - -72.0286677
  - 42.9037056
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (cheshire-8): ASSUMPTIVE identity_held:
    nearest b891775e 160.5m2 dist47.0m score0, next 162m rejected; stepped outline
    (west main block + east ell block) converges with brick-end main + east ells.
    25-50m band justified by isolation + stepped form. Chosen GERS... footprint fit
    3 (JUDGE, mean 3.4 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004080 — Strong, Capt. Richard, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (nomination Text read; Photos PDF viewed)

Capt. Richard Strong House 1821: 2-story hipped-roof Federal house, frame 4-bay facade, brick-end walls, 2 end chimneys, main transomed doorway in brick-end (south) wall into stairhall, frame 2-story and 1-story ells to east (c.1882, c.1910), projecting wings/barn north not modelled, 2/2 sash (9/6 rear), single-story porch with railing along south side of 2-story frame ell, set at angle to Peterborough Rd. Photos: brick-end front south + frame side, back view house+barn.

## Match decision

ASSUMPTIVE identity_held: nearest b891775e 160.5m2 dist47.0m score0, next 162m rejected; stepped outline (west main block + east ell block) converges with brick-end main + east ells. 25-50m band justified by isolation + stepped form.
Chosen GERS `b891775e-97d4-4140-86c6-d02141a39574` v4, score 0.0, dist 47.0 m,
area 160.5 m², sources Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-72.0287789, 42.9036374), never the NRHP point
(-72.02892714199999, 42.90411519100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0°,
   front at -v), roof forms per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per description/photos.
3. Refinement: chimneys, porch/pergola/balcony, bands, dormers, steps as
   documented; unseen elevations follow the documented rhythm.

Heights eave 6.0 m / total 8.2 m from nomination storeys and
photo proportion. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Judge HELD largest discrepancy addressed: Brick-end elevation narrowed to 7.4 m against 8.4 m four-bay frame facade; merged ell separated into stepped 2-story ell (porch) and lower/narrower 1-story east ell with own windows; transom light added over brick-end door. Regression/detail check: window regularity and silhouette re-checked against nomination description; no invented dormers/ornament added. Saved as `rounds/stage-5.gltf`; awaiting independent re-judge (JUDGE.md untouched).

## Judge reviews

# Judge review — 83004080 Strong, Capt. Richard, House
Judge agent: 142285f1-c20b-4da0-971b-9b9e618877e2 (separate judge)
Final scores: 3/4/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Main-block proportions make the brick end too wide; narrow the brick-end elevation relative to the four-bay frame facade and separate the two east ells.
footprintProblem: merged
Brick-end walls, transomed south door, two end chimneys, hipped roof and ell porch capture the Federal house's identity.
Model merges the 2-story and 1-story east ells into one main ell plus small rear shed, flattening the stepped chronology in the photo.
Identity assumptive at 47.0 m, score 0; stepped outline convergence with main plus ells is the main evidence.
Window rhythm is regular and brick/white palette is right; chimney placement on brick ends is a good detail.

## Re-judge after stage 5
Re-judge scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Brick-end skin boxes sit proud of and fragment the south door/transom/windows; move brick-end openings proud of the brick skin (or cut the skin around them) so the transomed door reads cleanly.
footprintProblem: merged
Narrowed 7.4 m brick end vs 8.4 m four-bay frame facade and stepped separate 2-story/1-story east ells fix the prior massing discrepancy and match the photo chronology. Regression: brick overlay obscures openings, offsetting the gain; window rhythm otherwise regular. No net improvement vs prior mean 3.4; identity assumptive at 47.0 m.
