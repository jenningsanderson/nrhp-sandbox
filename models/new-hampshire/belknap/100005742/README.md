---
nrhp_ref: 100005742
name: Colonial Theatre Complex
state: new-hampshire
county: belknap
city: Laconia
address: 609-621 Main St. and 21-31 Canal St.
gers_id: 591b304f-899b-48bc-a9a8-bdf3303a3d42
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (belknap-0): complex, nomination not digitized;
  marquee facade/annex fenestration conjectural, needs photo evidence (JUDGE)'
lon: -71.469791122
lat: 43.5286861
eave_height_m: 11.0
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005742.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005742.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005742
sculpt: sculpt.py
anchor:
  lon: -71.469791122
  lat: 43.5286861
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000008a54bda115de51c07b60110d9cc34540ac1bef8e0cde51c057659588a6c345404b3558dd0fde51c0ca439550b0c34540c5ed2b6a0bde51c0906edffeb7c34540009013260cde51c0f44185d9bac345405962afc10cde51c03579ca6abac34540f0085d7814de51c04ac5104aa9c34540bebd6bd017de51c02ad9fb9ea2c345408ff74fdc16de51c02b4190cd9fc345408a54bda115de51c07b60110d9cc34540
  bbox:
  - -71.4702035
  - 43.5281998
  - -71.4694467
  - 43.5291397
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (belknap-0): complex, nomination not
    digitized; marquee facade/annex fenestration conjectural, needs photo evidence
    (JUDGE)'
  sculptor_agent: 60b01c62-c3a4-4a2a-ac1c-e7b61e9916c2
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005742 — Colonial Theatre Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). Status held, awaiting
independent judge; no judge scores claimed.

## Evidence

Not digitized at NPS (Text/Photos return placeholder PNG). Web evidence: 1914 Neocolonial/Neoclassical Colonial Theatre by George L. Griffin for Benjamin Piscopo, 1930s marquee on Main St, Piscopo Block storefronts with recessed entries/glass display/prism transoms, office/residential 2nd-3rd floors, Canal St Annex storefronts, auditorium balcony/boxes/coffered ceiling, 51,000 sq ft complex restored 2016-21. Sources thelaker.com NRHP article + barnraisingmedia.com (URLs in README).

## Match decision

Confident complex: 591b304f score39.2 dist0.8m area2157.9m2 OSM outline = whole theatre/Piscopo/annex complex (merged, flagged); smaller neighbours rejected as separate Main/Canal buildings. identity confident, internal subdivision inferred.
Chosen GERS `591b304f-899b-48bc-a9a8-bdf3303a3d42` v1, score 39.2, dist 0.8 m,
area 2157.9 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-71.469791122, 43.528686100), never the NRHP point
(-71.47014699999994, 43.528301000000056).

## Model / stages / heights

1. Massing rooted in footprint outline on u-axis at 60°.
2. Openings/features per evidence above; unseen elevations follow documented rhythm.
3. Refinement: bands/cornices, chimneys/cupola/porch/steps as documented; lettering not modelled.
5. Stage-5 fix (`rounds/stage-5.gltf` = candidate): merged prism subdivided into Piscopo Block (11 m, Main storefronts/recessed entries/prism-transom band, pediment), theatre auditorium (12.5 m) with blank fly tower to 14.5 m and slit windows, and lower Canal annex (8.8 m, wider storefront bays, one upper row, stepped cornice); projecting marquee with red fascia/blade sign (no lettering) at theatre entry. Internal subdivision still inferred (no digitized NPS evidence).

6. Stage-6 fix (`rounds/stage-6.gltf` = candidate): annex wedge articulated — south wall bay pilasters, regular upper + ground-floor openings, south cornice/transom bands, east-tip windows, stepped annex parapet block; marquee trim border/bulb strip, dark theatre entrance + ticket booth under marquee, pediment base trim + oculus. Internal subdivision still inferred (no digitized NPS evidence).

Heights eave 11.0 m / total 14.5 m from nomination form and
photo proportion. Gaps/inference flagged in match decision. Mapillary not used.

Web sources: https://thelaker.com/2020/colonial-theatre-complex-in-laconia-named-to-national-register-of-historic-places ; https://barnraisingmedia.com/colonial-theatre-laconia-new-hampshire/

## Judge reviews

# Judge review — 100005742 Colonial Theatre Complex
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 2/3/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Subdivide merged prism into theatre fly tower, Piscopo Block and Canal annex with marquee/storefront articulation.
footprintProblem: merged
No digitized NPS text/photos; web evidence describes a multi-part 1914 theatre/commercial complex, not one 11 m prism.
Two regular storefront/upper-window facades are plausible but identical rhythm erases theatre vs office/residential vs annex identity.
Marquee is a plain accent box, signage absent, and no pediment, recessed entries or prism transoms are modelled.
Footprint is the whole merged complex (2157.9 m2); identity confident but internal subdivision inferred, hence held.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Obtain digitized/photo evidence and articulate theatre entrance/marquee on the correct facade; annex wedge still reads as blank merged mass.
footprintProblem: merged
Subdivision into Piscopo Block, taller auditorium/fly tower and lower Canal annex is a real improvement over the single prism, with distinct storefront rhythms and marquee/blade sign. Render still shows a long blank annex wedge and pediment/marquee poorly legible, and internal subdivision is inferred without NPS evidence. Improvement from prior mean 2.60, still below bar.

## Re-judge after stage 6
Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Obtain digitized/photo evidence to verify marquee facade and annex fenestration; conjectural annex pilasters/oculus need support or removal.
footprintProblem: merged
Annex wedge is no longer blank and marquee trim/bulbs, ticket booth and entrance improve legibility in code, with regular annex openings and no window-regularity regression vs stage 3. But render shows annex windows small/sparse on a still-merged wedge, and pilaster rhythm, east-tip windows and pediment oculus are added complexity without NPS evidence. No net score improvement over stage-5 mean 3.00; subdivision remains inferred, below bar.
