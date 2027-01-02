---
nrhp_ref: 07000883
name: Graham County Courthouse
state: north-carolina
county: graham
city: Robbinsville
address: 12 N. Main St.
gers_id: 200df160-e0b5-4246-bcb0-405c4af4fd7a
overture_version: 2
status: finished
held_reason: null
lon: -83.80676454166667
lat: 35.32306388333333
eave_height_m: 7.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000883.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000883.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000883
sculpt: sculpt.py
anchor:
  lon: -83.80676454166667
  lat: 35.32306388333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000c5162763a1f354c0770426265ea94140a6817a8ea3f354c0ac318dcb5da94140d6d70462a3f354c0dda7f45d5ba941408e9bd0daa3f354c048ba0b395ba94140f491efada3f354c085aae2d759a941409a779ca2a3f354c0a958eb7a58a941406b52c02ca3f354c0c1c8cb9a58a941406508b600a3f354c03fdc7af255a941407eace0b7a1f354c0b682a62556a94140a9f57ea39df354c0982144e856a941400ebbef189ef354c0f4e38ae65ca941403c4a253ca1f354c018d412865ca94140c5162763a1f354c0770426265ea94140
  bbox:
  - -83.8068759
  - 35.3229354
  - -83.8064965
  - 35.3231857
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 69132d1d-7844-4baf-9406-ce5164b00781 ncB3 (clay partial from 8492d9ef
    ncB)
  judge_agent: dd416701-3708-4e80-8337-67aa9f04ec3c J1 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000883 — Graham County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS cache-shared Text/Photos are identical 22151-byte not-digitized placeholders; NC HPO nomination GH0039 Section 7 read in full via files.nc.gov, nomination photos listed but not viewed as images. 1941-42 one-story-over-lower-story Neoclassical Revival T-plan native-stone WPA courthouse facing west; irregularly coursed cut stone in red/orange/grey/light-brown shades; symmetrical five-bay facade (top of T) with partial-width pedimented portico on four square stuccoed masonry posts, clock in pediment (ca.2000, synthetic siding), double-leaf entrance with transom under flat arch/keystone, large 12/12 double-hung facade windows with concrete lintels/sills, lower windows partially below grade with light wells; front-block side elevations three bays deep, 12/12 both stories, slender louvered gable vents, cornice returns; two-story rear ell east housing courtroom over jail/jailer's quarters, ell sides seven bays, rear six bays 9/9 upper + 6/6 lower NE, interior stone chimney at rear, 1980s shed canopy/addition on south/rear (simplified/omitted as noncontributing). Asphalt roof.

## Match decision

Named candidate 'Graham County Courthouse' score 41.2 chosen over nearer unnamed/'Lynns Place' candidate at 14.2m (score 25.8, 429.9m2): explicit rejection of wrong nearest by exact name + T-plan footprint (front block west, ell east) convergence. Margin 15.4.
Chosen GERS `200df160-e0b5-4246-bcb0-405c4af4fd7a` v2, score 41.2, dist 23.8 m,
area 716.1 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-83.80676454166667, 35.32306388333333), never the NRHP point
(-83.80685505699995, 35.322722456000065).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s)/roof form per evidence above (u at 0°).
2. Openings/features: documented bay rhythm, doors/windows, porch/tower/portico as applicable.
3. Refinement: bands/cornice/steps/columns/chimneys as documented; ornament simplified.

Eave 7.4m inferred from main story over lower story; ridge 10.0m inferred from gabled front block/ell; Overture height 4.64m inconsistent with two levels, not used. Gaps/inference flagged in held_reason and above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — graham/07000883

Scores: 4/4/3.5/3.5/4 = 3.8
Verdict: PASS
Largest discrepancy: single-tone stone and simplified portico/clock do not capture irregular multicolour native stone or synthetic-siding pediment
footprintProblem: none

Massing/roof: T-plan west front block, east two-storey ell, gabled roofs and partial-width pedimented portico match text and render. Openings/bays: five-bay facade, three-bay front sides, seven-bay ell sides and six-bay rear with lower windows follow documented counts; entrance/transom and clock disc present. Features: four square portico posts, steps, cornice bands, rear stone chimney and south canopy; light wells, cornice returns and keystone simplified. Materials/color: stone texture and tan-brown palette approximate native stone but not red/orange/grey variation; asphalt roof dark. Footprint fit: exact-name T-plan candidate chosen over nearer wrong candidate, 716.1m2; distance 23.8m is offset by name/shape convergence.

Evidence quality: text-only for this judge (README/sculpt.py evidence summary from substitute nomination text; NPS photos not digitized/not viewed, no real photos, no Mapillary). Confidence is therefore capped; unseen elevations, exact colors, heights and some bay counts are inference. Render viewed: render.png via pipeline/render_gltf_png.py (isometric painter render; wall texture not shown, some openings occluded by sorting, so code was checked alongside render).
Judge independence: NC independent judge J1, did not sculpt this model; local only, no GitHub. Sculpt.py/README/index not edited.
Regression/detail check: large windows regular by bay; silhouette portico pediment with clock disc, slender gable vents and one rear chimney, no dormers/signage invented.
