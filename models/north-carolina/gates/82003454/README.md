---
nrhp_ref: '82003454'
name: Freeman House
state: north-carolina
county: gates
city: Gates
address: N of Gates on US 13
gers_id: cd610a2f-ef8d-4de7-aec4-0e9fa2f3eb0f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; assumptive nearest <=25m on US13; identity held
lon: -76.75472294
lat: 36.55074651
eave_height_m: 6.3
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003454.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003454.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003454
  substitute_evidence: https://files.nc.gov/historic-preservation/nr/GA0003.pdf
sculpt: sculpt.py
anchor:
  lon: -76.75472294
  lat: 36.55074651
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000968224a24e3053c0f013ac167d464240d843a09f4e3053c0afe29ef87b4642405ccf6b474c3053c0265bb8077c464240a3acdf4c4c3053c0adf0d35d7e464240c2b11d424b3053c054ed89647e46424074cfba464b3053c041069733804642406e0c4b4d4c3053c09b09e12c804642402c4bcf4f4c3053c0411a040c81464240971293814d3053c0719ea00381464240a3337a7f4d3053c0a10ed022804642406d0377a04e3053c06552431b8046424079245e9e4e3053c02a82493b7f464240606cc60e4f3053c06c43c5387f464240198f52094f3053c031d527147d464240968224a24e3053c0f013ac167d464240
  bbox:
  - -76.7548253
  - 36.5506583
  - -76.7545934
  - 36.5508132
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; assumptive nearest <=25m on US13; identity held
  sculptor_agent: 754d4749-bfc5-4e27-8375-e7613ad4264e S4
  judge_agent: b7399504-9a43-4ee2-8f57-a3d01c4e51fc J4 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003454 — Freeman House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Freeman/Stateline House: dominant two-story five-bay frame structure, beaded weatherboards, brick foundation, one-story shed porch over three bays on tapered square posts with railing, standing-seam tin gable roof, molded box cornice, exterior end chimneys (south stepped double-shoulder), asymmetrical front fenestration. NPS PDFs not digitized; NC HPO nomination text extract read, no photo viewed. East front inferred from east side of US13.
Substitute evidence cited: https://files.nc.gov/historic-preservation/nr/GA0003.pdf (NPS PDFs fetched cache-first; placeholder
status labelled above honestly — no invented photos, Mapillary not used).

## Match decision

Chosen GERS `cd610a2f-ef8d-4de7-aec4-0e9fa2f3eb0f` v2, score 21.2, dist 18.8 m,
area 249.9 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest 18.8m, score 21.2, 249.9m2 on NC/VA line at US13; 373m2 neighbour west rejected (across highway scale/position).
Anchor = footprint ring vertex-mean (-76.75472294, 36.55074651), never the NRHP point [-76.75503435799999, 36.55073134100007].
Identity: assumptive nearest <=25m on US13; identity held.

## Model / stages / palette / heights

1. Massing: footprint-rooted hand-specified rect(s) [(-6.8, 5.9, -9.7, 7.4, 6.3, 'gable_v', 9.1), (5.9, 11.6, -1.7, 4.5, 3.4, 'gable_u', 5.2)] on u-axis at 0°,
   roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porch/balcony/cornice/chimneys/signage as documented in sculpt.py
   stage-3 block; lettering not modelled.

Palette wall [0.94, 0.92, 0.86, 1], roof [0.62, 0.64, 0.66, 1], accent [0.58, 0.36, 0.29, 1], texture wood.
Heights eave 6.3 m / total 9.5 m from documented stories and
footprint proportion. Gaps/inference flagged in Evidence and held_reason;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — 82003454 (NC tranche-3, judge J4, independent — not the sculptor)

Scores: 2.5/2.5/3/3.5/3 = 2.90
Verdict: HELD
Largest discrepancy: A one-story ell is placed east of the front wall, i.e. projecting through the documented shed porch over the three centre bays — porch slab and columns intersect the ell mass — and the documented asymmetrical front fenestration is modelled as a perfectly regular 5-bay x 2 facade.
footprintProblem: wrong-shape

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.
Evidence basis: sculptor README + sculpt.py inspection; NPS cache PDFs are placeholders except 14000991/16000647 Text (Section 7 extracts in cache-t3-s4). No NPS photo was available/viewed for any of these 12, so photo-verifiable detail is scored as unverified, not assumed correct. No render taken; geometry read directly from sculpt.py build().

## Critique
Main block area fits footprint (rects ~252 m2 vs 249.9 m2), standing-seam tin roof colour, box cornice, railing and exterior end chimneys (south double-shoulder noted) are good attempts, but centre door overlaps centre ground window, tapered posts are plain columns, side/rear elevations are token, east-front orientation is inferred and no photo was viewed. Identity assumptive nearest (18.8 m, score 21.2).

## Regression / detail check
Windows regular — too regular: regularity here contradicts the nomination. Remove/relocate the front ell (verify rear plan), restore asymmetrical bays, and check porch/ell relationship against GA0003 photos.
