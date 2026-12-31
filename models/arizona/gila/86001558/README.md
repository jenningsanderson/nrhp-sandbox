---
nrhp_ref: '86001558'
name: Natural Bridge Lodge
state: arizona
county: gila
city: Payson
address: Off AZ 87
gers_id: 2b6357af-eb0a-49d1-9726-20248332da01
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.45364018
lat: 34.32224285
eave_height_m: 6.6
total_height_m: 10.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001558.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001558.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001558
sculpt: sculpt.py
anchor:
  lon: -111.45364018
  lat: 34.32224285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000092efada305dd5bc07afcdea63f2941409c74b6db09dd5bc0133f6b2343294140e206d7370bdd5bc0d4ebbbc73e294140c75bf80b07dd5bc0f915c6713b29414092efada305dd5bc07afcdea63f294140
  bbox:
  - -111.4538097
  - 34.3221266
  - -111.4534692
  - 34.3223614
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001558 — Natural Bridge Lodge

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

Two-story rectangular frame lodge 45x69 ft, truncated hip roof bellcast eaves, two-story veranda across west and south facades, lounge/open deck atop flat roof portion, diamond-pattern asphalt sheathing, SE bay window, three stuccoed chimneys, red hexagonal asphalt shingles originally. Photos viewed.

## Match decision

Chosen GERS `2b6357af-eb0a-49d1-9726-20248332da01` v2, score 90.0, dist 0.0 m,
area 429.4 m², name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Score 90 point-in-footprint area 429.4m2 vs 288m2 + verandas; margin large.
Anchor = footprint ring vertex-mean (-111.45364018, 34.32224285), never the NRHP point [-111.45373898799994, 34.322328233000064].
Identity flag: none.

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.7×16.6 m block on footprint axes (u at 153.6°, front at +v), hip roof.
2. Openings/features: 2 floor(s), 6 front bays, 5 side bays, rect openings per Section 7/photos.
3. Refinement: porch2, chimney3, balcony as documented; lettering not modelled.

Heights eave 6.6 m / total 9.4 m from nomination form and photo proportion.
Palette wall [0.45, 0.38, 0.3, 1], roof [0.5, 0.42, 0.35, 1], texture wood. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Two-storey verandas across front (south) and side (west) facades with decks/columns/rails both levels replace balcony strip; truncated hip with flat lounge deck and rail, bellcast eave overhang, SE bay window, red hexagonal-shingle roof colour and warmer sheathing. Regression: three chimneys retained smaller, token balcony removed.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 86001558 Natural Bridge Lodge

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Two-storey verandas across west and south facades are reduced to a narrow balcony strip; full hip roof loses truncated hip/flat lounge deck and bellcast eaves, SE bay window absent.
footprintProblem: too-big

## Critique
- Massing/roof 3/5, openings/bays 3/5, features 2/5, materials/color 3/5, footprint fit 3/5.
- Two-storey verandas across west and south facades are reduced to a narrow balcony strip; full hip roof loses truncated hip/flat lounge deck and bellcast eaves, SE bay window absent.

## Regression / detail check
Three chimneys present; windows regular but veranda rhythm missing. Wall/roof colors darker/redder than documented diamond sheathing/red hexagonal shingles in places. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Two-storey verandas, truncated hip/flat lounge deck, bellcast eaves and SE bay are added, but red roof/deck geometry is messy and the long side wall remains largely blank inside a too-big footprint.
footprintProblem: too-big
Regression: token balcony strip removed; three chimneys retained smaller, no dormers/signage invented.
