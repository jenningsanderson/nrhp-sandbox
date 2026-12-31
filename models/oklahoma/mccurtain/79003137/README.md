---
nrhp_ref: '79003137'
name: Frisco Station
state: oklahoma
county: mccurtain
city: Idabel
address: Texas Ave.
gers_id: 1b7b2753-22fa-49e4-8af8-e074e102d8eb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.8291539
lat: 33.89441697
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003137.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003137.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003137
sculpt: sculpt.py
anchor:
  lon: -94.8291539
  lat: 33.89441697
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ce6cfc2e11b557c082efece181f24040afee586c13b557c0fae307f87ff240401b800d8810b557c0050d47a176f240403afeb04a0eb557c0f858558a78f24040ce6cfc2e11b557c082efece181f24040
  bbox:
  - -94.8293105
  - 33.8942453
  - -94.8289973
  - 33.8945887
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003137 — Frisco Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1912 Frisco Station, brick, 24x102 ft, wide 8-ft overhanging eaves on modillions, clay-tile hip roof with plastered eyelid dormers north/south, IDABEL sign on north end. Photos north end/east face viewed: long low depot, large freight doors/windows, raised platform.

## Match decision

Chosen GERS `1b7b2753-22fa-49e4-8af8-e074e102d8eb` v2, score 24.5, dist 15.5 m,
area 503.2 m², sources OpenStreetMap, Microsoft ML Buildings. nearest 15.5m score24.5 area503m2 35.6x14.2 incl overhangs/platform vs 31x7.3m walls; assumptive <=25m Texas Ave, identity_held, footprint oversize.
Anchor = footprint ring vertex-mean (-94.8291539, 33.89441697), never the NRHP point
(-94.82937936899998, 33.89433586200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.1×7.3 m block on footprint axes
   (u at 27°, front at +v, centre offset 0,0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): replaced gabled dormers with low wide eyelid dormers, enlarged end IDABEL sign panels (lettering not modelled), larger freight doors and eave band; oversize/assumptive footprint remains held.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 3.9 m / total 6.4 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 79003137 Frisco Station
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: footprint 35.6x14.2m/503m2 incl overhangs/platform vs 24x102ft walls, identity_held (score 24.5, 15.5m); IDABEL sign absent and eyelid dormers render as small gables
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long low brick depot with wide overhanging clay-tile hip roof, modillions, freight doors/windows and raised platform matches photos. Oversize footprint and assumptive match keep footprint fit low despite good form.
Regression/detail check: Openings regular, dormers present but wrong eyelid form, no spurious chimney/spire; signage blank.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3/3.5/4/2 = 3.30
Verdict: HELD
Largest discrepancy: footprint 35.6x14.2m/503m2 incl overhangs/platform vs 24x102ft walls, identity_held (score 24.5, 15.5m); IDABEL sign absent and eyelid dormers render as small gables
footprintProblem: too-big
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (replaced gabled dormers with low wide eyelid dormers, enlarged end IDABEL sign panels (lettering not modelled), larger freight doors and eave band; oversize/assumptive footprint remains held). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
