---
nrhp_ref: 09001152
name: Grand Opera House
state: minnesota
county: watonwan
city: St. James
address: 502 First Ave. S.
gers_id: 0d655ff8-5d47-477c-ada7-b6de451a72f4
gers_ids:
- 0d655ff8-5d47-477c-ada7-b6de451a72f4
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity_held: merged downtown block, modelled sub-rectangle'
lon: -94.62958795
lat: 43.98109115
eave_height_m: 8.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001152.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001152.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001152
sculpt: sculpt.py
anchor:
  lon: -94.62958795
  lat: 43.98109115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c8bc44ab49a857c049b65fe39ffd4540bd00fbe854a857c0c4c25ac697fd45404ecaee1351a857c00b804cc68cfd4540804cc68c4ba857c0984231c390fd454044ec5dcd4ba857c080e6bd7b91fd45400490dac449a857c0f62a8df392fd4540692739164aa857c00277eadb93fd4540d57036c247a857c04260408a95fd4540be761f3647a857c0312999f793fd45400ca4d5da45a857c007ec6af294fd4540c8bc44ab49a857c049b65fe39ffd4540
  bbox:
  - -94.6301825
  - 43.9808586
  - -94.6292636
  - 43.9814419
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; identity_held: merged downtown block, modelled sub-rectangle'
  sculptor_agent: f4d63f2a-eea4-493c-8fe5-2e360e4a614f
  judge_agent: 7690414c-0d8b-467c-9ab7-2d4ad208e22a
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09001152 — Grand Opera House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1891-92 two-story Queen Anne brick opera house, 100x50 ft, reddish-brown brick/Kasota stone trim, Mansard pressed-metal roof, 6 gabled dormers (2 north,4 west), north facade 4 large arched 2nd-story openings (2 central elliptical/Chicago), west facade 7 openings, ground-floor storefronts incl. canted-corner bank entrance at NW corner with round arches, stone-arched auditorium portal on west, pressed-metal cornice. Photos: north facade viewed.

## Match decision

Assumptive nearest <=25m: chosen merged GERS score 19.8, dist 20.2m, area 2458.1m2, margin 2.0 over 98.2m2 neighbour (rejected: far too small for 100x50ft). Footprint is a merged downtown block (too-big/one-of-several); opera house modelled as its documented 15.2x30.5m NW-corner sub-rectangle, sharing east wall with adjoining commercial building per nomination. identity_held: sub-rectangle placement inferred from corner-lot/dimensions/shared-wall convergence.
Anchor = footprint ring vertex-mean (-94.62958795, 43.98109115), never the NRHP point [-94.63025058299996, 43.98088678000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.2x30.5 m frame (u at 26°), roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/canopy/steps, dormers/gablets as documented; lettering/signage text not modelled.

Heights eave 8.6 m / total 11.4 m from story count, nomination dimensions and photo proportion.
Palette wall [0.55, 0.32, 0.26, 1] roof [0.35, 0.38, 0.42, 1] accent [0.85, 0.78, 0.62, 1] texture brick, from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 09001152 Grand Opera House

Independent critical judge (separate from sculptor). Compared candidate/stage renders and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn10. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3.5/3.5/3.0/3.5/2.0 = 3.1
Verdict: HELD
Largest discrepancy: merged downtown-block footprint (2,458 m2) modelled as an inferred 15.2x30.5 m NW sub-rectangle; placement/identity not verified by the footprint itself
footprintProblem: one-of-several

Massing/roof: two-story 100x50 ft block, steep hip approximating the pressed-metal Mansard with flat top, and 2 north + 4 west dormers match Section 7/photos, though the Mansard break and stone dormer trim/finials are simplified. Openings/bays: north 4 and west 7 large arched second-story openings, with wider elliptical/Chicago units, are correctly counted and regularly spaced; ground-floor units are generic storefronts. Features: cornice/bands and awning present, but the canted NW bank entrance is only a corner column — no recessed round arches, piers, or elliptical side arches — and the west stone auditorium portal is not distinguished. Materials/color: reddish-brown brick, grey metal roof and Kasota-toned trim are right. Footprint fit: documented dimensions fit the sub-rectangle, but the chosen GERS is a merged block and the sub-rectangle position is inferred.

Regression/detail check: Stage-3 cornice/dormers/awning add documented detail without disturbing the regular arched rhythm; no statue/spire-type silhouette error, dormer count correct, no invented chimney/signage lettering.
