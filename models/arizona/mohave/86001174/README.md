---
nrhp_ref: '86001174'
name: Van Marter Building
state: arizona
county: mohave
city: Kingman
address: 423--427 Beale St.
gers_id: a78ff940-61e8-4d38-9f1e-332a4efdec08
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05177353
lat: 35.18983908
eave_height_m: 4.6
total_height_m: 8.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001174
sculpt: sculpt.py
anchor:
  lon: -114.05177353
  lat: 35.18983908
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a00000006a5c39e51835cc02d7c7dad4b984140714111e651835cc0a690758247984140c51a2e724f835cc0be480d1247984140613eb4ea4e835cc0665aacf24e9841406110a2c64e835cc0d14ce60e519841408abac5b24f835cc0e2b7d73851984140139ed0eb4f835cc09da1b8e34d98414060f3604150835cc0a8d9a8f34d984140061e296c50835cc062d7f6764b98414006a5c39e51835cc02d7c7dad4b984140
  bbox:
  - -114.0518737
  - 35.1896689
  - -114.0516831
  - 35.1899787
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001174 — Van Marter Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1921 Van Marter Building, Mission Revival commercial, 1 story, concrete/hollow tile, flat sloping rolled roof, shaped Mission Revival parapet, plate-glass original wood storefronts, 3 bays flush original configuration, original doors (3 single entries) with brass hardware, metal awning may be original, raised embossing on shaped parapet, original clock/inscription replaced but parapet form unaltered (inventory pp.1-2, photo N). Text not digitized.

## Match decision

Chosen GERS `a78ff940-61e8-4d38-9f1e-332a4efdec08` v1, score 90.0, dist 0.0 m,
area 311.4 m², sources ['OpenStreetMap']. score90 point-in-footprint area311.4 named Time Was Antiques; depth includes rear addition, model main block, identity_held too-big depth.
Anchor = footprint ring vertex-mean (-114.05177353, 35.18983908), never the NRHP point
(-114.05178300199998, 35.18972789600008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.7×24.0 m block on footprint axes (u at 173.7°,
   front at +v), flat roof, 1 floor(s), eave 4.6 m / total 6.0 m.
2. Openings/features: front bays [0.18, 0.5, 0.82], door at t=0.5, 4
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (awning), documented features in sculpt.py Stage 3,
   foundation band; wall texture stucco, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): depth cut (rear addition excluded), stepped shaped parapet full width, three wide plate-glass storefronts/entries, metal awning. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001174 Van Marter Building

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001174-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Depth includes rear addition (footprint 311.4m2); shaped Mission parapet and 3-bay plate-glass storefront rhythm weak in render
footprintProblem: too-big

## Critique
Mission Revival commercial, 1-story, shaped parapet with raised embossing, plate-glass storefronts, 3 original entries, metal awning. Render awning+large openings present but front reads narrow, parapet shaping minimal.

## Regression / detail check
Storefront bays regular; parapet silhouette under-modelled; clock/inscription correctly not invented.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001174-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Footprint 311.4m2 includes rear addition; depth cut makes plan near-square
footprintProblem: too-big

### Critique
Stepped shaped parapet full width, three plate-glass storefronts/entries and metal awning now legible at front; Mission Revival commercial massing improved. Storefront detail bowtie, side openings sparse.

### Regression / detail check
Parapet silhouette improved, no clock/inscription invented; storefront bays regular.
