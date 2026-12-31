---
nrhp_ref: '83002997'
name: Isaacson Building
state: arizona
county: apache
city: St. Johns
address: 37 Commercial St.
gers_id: 54bfa077-d3fa-48ca-89a0-36e4cc966e6d
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned: nearest strip rejected, documented block
  at merged footprint NW corner'
lon: -109.36357078
lat: 34.50603277
eave_height_m: 7.4
total_height_m: 8.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002997.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002997.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002997
sculpt: sculpt.py
anchor:
  lon: -109.36357078
  lat: 34.50603277
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004ef2237e45575bc089f667f5c44041407d76c07545575bc0b026aa12c0404140852e974341575bc0a44ade4ac0404140d89f1fa141575bc0fd56a137cb4041405897097547575bc097e71c97cc404140707db32847575bc089f667f5c44041404ef2237e45575bc089f667f5c4404140
  bbox:
  - -109.3637364
  - 34.5058616
  - -109.3633584
  - 34.5062436
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity reassigned: nearest strip rejected, documented
    block at merged footprint NW corner'
  sculptor_agent: 2f7fa391-ab15-431a-bc75-2260fba9de14
  judge_agent: 2fbceb75-052c-4080-ac0a-11f4cd2650c8
  fix_agent: 37bbdf27-c7c8-42b9-a64e-8d93eda2f7b0
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002997 — Isaacson Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: judge HELD at stage-3; stage-5 fix applied, awaiting independent re-judge.

## Evidence

1918 two-story 50x50 ft commercial building of locally quarried textured granite, rusticated evenly-coursed facade, stepped parapet with granite coping, carved 1918 inscription stone below parapet, central double-door entry flanked east by two plate-glass display windows and west by window + narrow second-floor entry, leaded-glass transom, four 1/1 second-floor sash, shallow gable roof obscured by parapet, west elevation six upper sash, rear two-story wood porch, east wall contiguous with adjacent one-story building. Photo viewed.

## Match decision

Chosen GERS `54bfa077-d3fa-48ca-89a0-36e4cc966e6d` v2, score 35.4, dist 4.6 m,
area 1128.5 m², sources OpenStreetMap, Microsoft ML Buildings. Chosen 2nd candidate (merged block) score 35.4, dist 4.6 m, area 1128.5 m2; modelled as documented 15.2x15.2 m block at its NW corner by NRHP point. Nearest candidate (score 35.7, dist 4.3 m, 93.9 m2, 15.3x6.2 m) explicitly rejected: 20 ft frontage cannot carry documented facade and detached east wall contradicts contiguous-east text; merge with east neighbour explains chosen footprint. Identity_held: merged footprint.
Anchor = footprint ring vertex-mean (-109.36357078, 34.50603277), never the NRHP point
(-109.36378231199996, 34.50619238500008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2×15.2 m block on footprint axes (u at 0°,
   centre offset -7.6,15.7 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapets, chimneys, porch/belfry/vigas/steps as documented;
   lettering/signage text not modelled.

5. Stage-5 fix (judge HELD 3.40): shallow gable lowered (ridge 7.85 m) and side/rear parapets added so the parapet obscures the roof from the sides; granite greyer with stone texture (was smooth tan). Merged-footprint placement of the documented 50x50 ft block at the NW corner remains assumptive/unverified. Awaiting re-judge.

Heights eave 7.4 m / total 8.3 m from nomination form, documented
dimensions and photo proportion. Wall [0.66, 0.58, 0.5, 1], roof [0.4, 0.38, 0.36, 1], accent [0.3, 0.27, 0.24, 1],
texture ashlar. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 83002997 Isaacson Building

Independent judge (did not sculpt this model). Compared candidate.gltf render and sculpt.py against nomination Section 7 text and Photos PDF images in cache-az1-0, plus README match decision. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: Merged 1128 m2 footprint: the documented 50x50 ft block's placement at the NW corner is assumptive and unverified
footprintProblem: merged

Two-story granite block with stepped parapet, inscription slab, five-bay storefront (central double door, two display windows east, window plus narrow entry west), four second-floor sash, six west upper sash and rear two-story porch closely follow Section 7/photo. Shallow gable is too visible from the sides where the parapet should obscure it, and granite reads smooth tan. Identity/footprint placement, not form, fails the bar.

Regression/detail check: window regularity, silhouette details (belfry/spire, signage lettering not modelled, chimneys, dormers, cresting/vigas as applicable) checked against NPS text/photos above; complexity without evidence is flagged where present.

## Re-judge — stage-5 (independent)

Independent re-judge (did not sculpt/fix this model). Compared stage-5/candidate render vs stage-3 render, README stage-5 note, and cache-az1-0 nomination text/photos. Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Merged 1128.5 m2 footprint: documented 50x50 ft block placement at NW corner is assumptive/unverified; 1918 inscription stone/signage absent
footprintProblem: merged

Stage-5 lowers shallow gable and adds side/rear parapets so parapet obscures roof as documented; greyer stone-textured granite improves materials. Facade bays, display windows, transom, upper sash and rear porch retained. Regression/detail: no new complexity, window rhythm regular as documented, parapet silhouette improved; merged-footprint placement caps footprint fit.
