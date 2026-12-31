---
nrhp_ref: '84002974'
name: Bryan County Courthouse
state: oklahoma
county: bryan
city: Durant
address: 4th Ave. and Evergreen St.
gers_id: 23f337de-e818-40c1-8e81-5e3af2f845a4
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held exact-name merged complex at
  114 m
lon: -96.37999677
lat: 33.99332265
eave_height_m: 12.6
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002974.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002974.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002974
sculpt: sculpt.py
anchor:
  lon: -96.37999677
  lat: 33.99332265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000e2b19fc5521858c0a2d0b2ee1fff404036b6323c511858c097b2672a1fff4040b517d1764c1858c0f103a1061dff40409ec431dc4a1858c0bd19355f25ff40400738ceb74f1858c033445f8b27ff4040190280634f1858c04adc195c29ff4040fe4e498c541858c01994c4ed2bff40404cd2eb05551858c0d363004d29ff4040808351a4561858c0d97c5c1b2aff4040aa2d7590571858c0f3469c0425ff40403b2bb352521858c095d4096822ff4040e2b19fc5521858c0a2d0b2ee1fff4040
  bbox:
  - -96.3803445
  - 33.9930733
  - -96.3795691
  - 33.9935281
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.3
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held exact-name merged complex at
    114 m
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002974 — Bryan County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1917 Bryan County Courthouse three-story approximately square cut-stone Second Renaissance/Neo-Classical Revival, rusticated ground floor prominent watertable, two pairs engaged Corinthian columns front rising 2nd-3rd floors, pilasters, projecting cornice wide entablature modillions all sides, flat roof balustrade south, wreath/shield over front door; photo shows monumental stone front, tall central windows, raised entry.

## Match decision

Chosen GERS `23f337de-e818-40c1-8e81-5e3af2f845a4` v1, score 25.0, dist 114.4 m,
area 1903.3 m², sources OpenStreetMap, name Bryan County Courthouse.
REJECTED nearest cb7666fa (712 m2 dist 4.6 m unnamed) in favour of exact-name 'Bryan County Courthouse' 23f337de name-sim 1.00, 114.4 m from NRHP point, 1903 m2 merged courthouse complex; identity_held name-reassigned, footprint complex; model historic block within merged footprint.
Anchor = footprint ring vertex-mean (-96.37999677, 33.99332265), never the NRHP point
(-96.38145038499994, 33.99284939900008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 68.2×36.0 m block (centre offset 3.53,-0.49 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 12.6 m / total 13.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): engaged Corinthian columns, entablature/modillions, balustrade, wreath/shield. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 84002974 Bryan County Courthouse
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: exact-name footprint 114.4m from NRHP point, 1903m2 merged, renders as T-shaped annex masses; engaged Corinthian columns, entablature/modillions, balustrade and wreath/shield absent
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Cut-stone three-story courthouse block with tall central windows suggested, but monumental front hierarchy and rusticated ground floor do not read. Nearest unnamed candidate was rejected for name match, leaving merged footprint problem.
Regression/detail check: Windows regular, no spurious dormers/chimney; column/cornice silhouette missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2/2/2.5/3/2 = 2.30
Verdict: HELD
Largest discrepancy: exact-name footprint 114.4m from NRHP point, 1903m2 merged, renders as T-shaped annex masses; engaged Corinthian columns, entablature/modillions, balustrade and wreath/shield absent
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (engaged Corinthian columns, entablature/modillions, balustrade, wreath/shield). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
