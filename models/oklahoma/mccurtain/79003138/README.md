---
nrhp_ref: '79003138'
name: Spaulding-Olive House
state: oklahoma
county: mccurtain
city: Idabel
address: 601 Adams, SE
gers_id: 36ad1959-86d4-4298-bdfc-90d49ae2f112
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held ambiguous pair, south-of-Adams
  reasoning in README
lon: -94.81943035
lat: 33.89397013
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003138
sculpt: sculpt.py
anchor:
  lon: -94.81943035
  lat: 33.89397013
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007a56d28a6fb457c062b8df466ff24040664f029b73b457c0159161156ff240404ef62a8d73b457c046216ef36bf2404062fdfa7c6fb457c0fe8815246cf240407a56d28a6fb457c062b8df466ff24040
  bbox:
  - -94.819556
  - 33.8939194
  - -94.8193047
  - 33.8940209
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held ambiguous pair, south-of-Adams
    reasoning in README
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003138 — Spaulding-Olive House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1910 Spaulding-Olive 'Magnolia', white frame two-story 50x30 ft colonial shell, classic portico on four massive Doric columns topped by balustrade, three plain dormers, rear balcony, servants quarters/guest house separate. Photo WSW viewed.

## Match decision

Chosen GERS `36ad1959-86d4-4298-bdfc-90d49ae2f112` v4, score 18.5, dist 21.5 m,
area 242.5 m², sources Microsoft ML Buildings. chosen south candidate 21.5m score18.5 area242m2 22.9x10.6 E-W; north candidate 23.3m rejected across Adams St (Barnes house likewise south of Adams point) and N-S orientation; identity_held, margin small.
Anchor = footprint ring vertex-mean (-94.81943035, 33.89397013), never the NRHP point
(-94.81939604499996, 33.89421327300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.0×10.6 m block on footprint axes
   (u at 0°, front at +v, centre offset 0,0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): thickened four Doric portico columns, deepened entablature, added pediment cap, balustrade, portico floor and rear balcony, enlarged side windows; weak identity remains held.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 6.8 m / total 9.4 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 79003138 Spaulding-Olive House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/3/2 = 2.4
Verdict: HELD
Largest discrepancy: weak identity (score 18.5, 21.5m, small margin, identity_held) and classic portico on four massive Doric columns with balustrade barely reads on far face; side wall blank
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): White two-story colonial shell with three dormers is present, but portico/balustrade/rear balcony do not read and openings are sparse in render. Servants quarters separate unmodelled.
Regression/detail check: Dormers regular three, no spurious chimney/spire; portico silhouette under-modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: weak identity (score 18.5, 21.5m, small margin, identity_held) and classic portico on four massive Doric columns with balustrade barely reads on far face; side wall blank
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (thickened four Doric portico columns, deepened entablature, added pediment cap, balustrade, portico floor and rear balcony, enlarged side windows; weak). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
