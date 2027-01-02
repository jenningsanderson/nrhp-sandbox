---
nrhp_ref: '79001725'
name: Hoke County Courthouse
state: north-carolina
county: hoke
city: Raeford
address: Main and Edenborough Sts.
gers_id: f309d95c-736a-44a0-990f-b42498cd1526
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held partial/split footprint risk: 201.6m2 chosen,
  adjacent east footprint unmodelled'
lon: -79.22174966
lat: 34.9807324
eave_height_m: 11.0
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001725.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001725.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001725
sculpt: sculpt.py
anchor:
  lon: -79.22174966
  lat: 34.9807324
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f8d802e731ce53c03c9a8f108a7d4140517d8c5e32ce53c07e5b0b0e8a7d41404b61945632ce53c0b6245179857d4140bd67c98830ce53c086a0b481857d4140b246e28a30ce53c0d93cb3c9867d4140a068c30630ce53c0977b37cc867d41401de6cb0b30ce53c048a46dfc897d41407c197be530ce53c060e63bf8897d4140db38bde630ce53c095b146e28a7d414058f844e831ce53c0adf314de8a7d4140f8d802e731ce53c03c9a8f108a7d4140
  bbox:
  - -79.2218243
  - 34.9806358
  - -79.2216813
  - 34.9808009
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held partial/split footprint risk: 201.6m2
    chosen, adjacent east footprint unmodelled'
  sculptor_agent: 69132d1d-7844-4baf-9406-ce5164b00781 ncB3 (clay partial from 8492d9ef
    ncB)
  judge_agent: dd416701-3708-4e80-8337-67aa9f04ec3c J1 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001725 — Hoke County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS cache-shared Text/Photos are identical 22151-byte not-digitized placeholders; NC HPO thematic nomination HK0001 text read via search extract, no photos viewed. 1911-12 modest Neoclassical Revival three-story tan brick courthouse by Milburn & Heister on high ashlar base, main facade fronted by tetrastyle pedimented Ionic portico framing main entrance, sash windows with stone lintels/sills, tall triple-hung second-story windows on north and south elevations lighting courtroom, small portico at secondary south entrance, modillion+dentil cornice at base of hipped roof, east-west hall with perpendicular hall from south entrance. No cupola documented for this building (thematic text: cupolas generally absent except Cherokee) - none modelled. Main facade WEST (-u): nomination boundary bounded west by Main St, east by parking lot/county office; portico modelled projecting west of footprint (portico excluded from footprint), east footprint projection modelled as rear pavilion/addition - orientation corrected from earlier east assumption. PARTIAL FOOTPRINT CHECK: chosen footprint only 201.6m2 (13.0x18.3m bbox) with adjacent 169.5m2 footprint 12.9m east of same depth; chosen may be main block only / part of courthouse complex, east building not modelled - footprint too-small/one-of-several risk flagged, identity held for judge/coordinator.

## Match decision

score 90.0 point-in-footprint, dist 0.0m, margin 62.9, BUT area only 201.6m2 for three-story courthouse and adjacent east footprint suggests partial/split complex; sculpted on chosen footprint only, identity/completeness flagged, do not treat as complete complex.
Chosen GERS `f309d95c-736a-44a0-990f-b42498cd1526` v2, score 90.0, dist 0.0 m,
area 201.6 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-79.22174966, 34.9807324), never the NRHP point
(-79.22170689799998, 34.980719315000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s)/roof form per evidence above (u at 0°).
2. Openings/features: documented bay rhythm, doors/windows, porch/tower/portico as applicable.
3. Refinement: bands/cornice/steps/columns/chimneys as documented; ornament simplified.

Eave 11.0m inferred from three stories on high ashlar base; hip ridge 13.4m inferred; Overture height 6.59m inconsistent with three stories, not used. Gaps/inference flagged in held_reason and above; unseen elevations
follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — hoke/79001725

Scores: 3/3/3.5/3.5/2 = 3.0
Verdict: HELD
Largest discrepancy: 201.6m2 footprint appears partial/one of several complex footprints, with adjacent east building unmodelled and north/east projections invented
footprintProblem: one-of-several

Massing/roof: three-storey hipped main block and west tetrastyle pedimented portico read, no cupola correctly omitted; north projection and east rear pavilion are footprint-driven guesses. Openings/bays: invented five-bay west and three-bay north/south rhythms with tall courtroom-level windows; east windows invented and south secondary entrance door missing under its portico. Features: ashlar base, cornice band, giant portico columns/steps and small south portico present; Ionic capitals/modillions simplified. Materials/color: tan brick palette matches text, roof color unverified. Footprint fit: point-in-footprint but only 201.6m2 for three-storey courthouse beside 169.5m2 east footprint; completeness not established, fit <3.

Evidence quality: text-only for this judge (README/sculpt.py evidence summary from substitute nomination text; NPS photos not digitized/not viewed, no real photos, no Mapillary). Confidence is therefore capped; unseen elevations, exact colors, heights and some bay counts are inference. Render viewed: render.png via pipeline/render_gltf_png.py (isometric painter render; wall texture not shown, some openings occluded by sorting, so code was checked alongside render).
Judge independence: NC independent judge J1, did not sculpt this model; local only, no GitHub. Sculpt.py/README/index not edited.
Regression/detail check: windows regular; silhouette hip roof and pedimented portico, correctly no cupola/spire/statue, no chimneys/dormers/signage added.
