---
nrhp_ref: '79000429'
name: Hassayampa Hotel
state: arizona
county: yavapai
city: Prescott
address: 122 E. Gurley St
gers_id: 6afd46f9-ad94-4890-8b7a-f5ece56114b9
overture_version: 2
status: finished
held_reason: null
lon: -112.467709
lat: 34.54221184
eave_height_m: 10.2
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000429.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000429.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000429
sculpt: sculpt.py
anchor:
  lon: -112.467709
  lat: 34.54221184
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e7ea22e0eb1d5cc05ae6bee666454140bd6b75deeb1d5cc088fc8e3c6b454140c71e903af01d5cc0057a97416b454140917efb3af01d5cc00b992b836a454140b9c32632f31d5cc05e9786866a4541406ce1c336f31d5cc05e746847604541402d7aa702ee1d5cc04c37894160454140a4dbb7ffed1d5cc0192543e966454140e7ea22e0eb1d5cc05ae6bee666454140
  bbox:
  - -112.4679696
  - 34.542
  - -112.4675213
  - 34.5423357
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000429 — Hassayampa Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no model).
Status held: awaiting re-judge after stage-5 fix; identity confident point-in; footprint none.

## Evidence (Section 7 read; Photos PDF viewed)

1927 Mission/Italian Renaissance Revival 3-story brick hotel, L plan with SE garden court, flat roof with mission-tile parapet slopes + moulded cornice, offset 4-story east tower with pyramidal tile roof on 4 brick columns, 1-story east extension, 2-story curvilinear-parapet balcony, porte-cochere, round-arch entries, Gurley storefront bays with medallions, uniform 3/3 windows, band courses. South/east photo viewed. NPS Text+Photos PDFs cached in tranche cache-az5-2; Mapillary not used.

## Match decision

Chosen GERS `6afd46f9-ad94-4890-8b7a-f5ece56114b9` v2, score 90.0, dist 0.0 m,
area 1211.8 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in-footprint, 1211.8m2 L plan matches text.
Identity: identity confident: point-in-footprint.
Anchor = footprint ring vertex-mean (-112.467709, 34.54221184), never the NRHP point [-112.46755257199999, 34.54224592300005].

## Model / stages / palette / heights

1. Massing: footprint-rooted explicit blocks on footprint axes (u at 0°),
   roof/porch/tower massing per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (not bbox), porches attached.
3. Refinement: bands/cornices, rails, signage bands (lettering not modelled), chimneys/dormers only where documented/photographed.

Palette wall [0.52, 0.3, 0.24, 1] / roof [0.62, 0.32, 0.22, 1] / accent [0.88, 0.8, 0.66, 1], texture brick, from
documented materials (B&W photos; colour inferred from material, flagged).
Heights eave 10.2 m / total 14.6 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
5. Stage-5 fix (judge largest discrepancy): east tower enlarged/proud with open column belvedere, rail and larger pyramidal tile cap (total 16.0m); flat roof pale, mission tile only on parapet bands, moulded cornice, medallions moved between floors.

## Judge reviews

# Independent judge — 79000429 Hassayampa Hotel

Scores: 3/3.5/3/3/4.5 = 3.40
Verdict: HELD
Largest discrepancy: offset east tower/belvedere is underscaled and the flat main roof reads as a full mission-tile roof instead of flat roof with tiled parapet slopes and moulded cornice
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5).
Pass bar: mean>=3.5, none<3, footprint>=3. Judge did not sculpt this building.
Evidence: nomination Section 7 text and Photos PDF from cache-az5-2, README match
decision, and stage-3 candidate render (candidate.gltf hash equals rounds/stage-3.gltf;
flat renderer ignores wall texture, so materials judged from palette/texture in sculpt.py/README).

Critique: L-plan/garden-court footprint (point-in, 1211.8 m2), regular upper windows, Gurley storefront bays, porte-cochere columns, balcony and arch entries are present. Tower pyramidal cap/columns exist but tower height/presence vs photo is weak; medallion discs sit in the upper window band, and brick texture is not legible in the flat render (palette itself is brick/tile-appropriate).

Regression/detail check: Stage1->3 adds many regular openings/bands/discs; window rhythm stays regular, discs are the questionable added detail. Silhouette fix is tower/belvedere, not signage.

## Re-judge after stage-5 fix (separate critical judge, not sculptor/fixer)

Final scores: 3.5/3.5/4/3.5/4.5 = 3.80
Verdict: PASS
Largest discrepancy: offset east tower/belvedere still reads smaller than in the photo and upper-window density is sparse on the visible long wall
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence: nomination Section 7/physical description and Photos PDF image from cache-az5-2/cache-az5-3, README match/palette/stage-5 note, fresh renders of candidate.gltf (= rounds/stage-5.gltf by hash) and rounds/stage-3.gltf for regression comparison. Renderer is tan/texture-blind; materials judged from README palette/texture.

Critique: Flat pale main roof with mission-tile parapet bands and moulded cornice replaces the stage-3 full tile roof; enlarged proud east tower with open column belvedere, rail and larger pyramidal cap (16.0 m total), L-plan/garden court, porte-cochere, balcony, arch entries and medallions between floors match Section 7/photo. Brick/tile palette from README (render tan/texture-blind). Point-in footprint.

Regression/detail check: No regression: medallions moved out of window band, window rhythm regular, tower silhouette evidence-based, no invented signage lettering. Tower presence remains the detail to strengthen.
