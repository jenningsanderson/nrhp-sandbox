---
nrhp_ref: '77000411'
name: J. R. Carmichael House
state: georgia
county: butts
city: Jackson
address: 149 McDonough Rd.
gers_id: 71d37d5d-5119-46ba-90e1-51542663e17d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -83.97050645
lat: 33.29510865
eave_height_m: 7.4
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000411.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000411.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000411
sculpt: sculpt.py
anchor:
  lon: -83.97050645
  lat: 33.29510865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000044a54b91afe54c0f8718f00c9a540403e53f9e81efe54c0e7069ed6c8a540404a5dd7d41efe54c04f12013dc3a54040105432a51afe54c0607df266c3a54040044a54b91afe54c0f8718f00c9a54040
  bbox:
  - -83.9706366
  - 33.2950207
  - -83.9703763
  - 33.2951966
publishable: false
footprint_problem: none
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
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 905bca55-34f1-4d5e-8ec9-f2720682e449
  judge_agent: 9ad90f1a-dc43-4911-9102-bc89d030dbf2
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000411 — J. R. Carmichael House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf`. Rounds stage-1/2/3/5 in `rounds/` (stage-5 = candidate). Judge j-ga8b: Scores 2/2/3/3/3 = 2.6, HELD, footprintProblem none. Mapillary not used.

## Evidence
Section 7 read; Photos 1 (east front) + 2 (north side) viewed. 1897-98 Bruce & Morgan Queen Anne: asymmetrical east front, central pedimented gable over columned second-story porch and Palladian dormer, NE round turret/conical cap/finial, wraparound one-story porch east+south, dormers, three tall dark-brick chimneys on north elevation, stained-glass transoms, weatherboard siding, light walls/dark roof in photos (B&W; palette inferred).

## Match decision
Chosen GERS score 51.3, dist 8.7 m, area 449.4 m2, name-sim 0.80, margin 51.3 over next (0.0); 24.2x19.4 m footprint incl. porch/turret. Identity confidence high. Anchor = footprint ring vertex-mean (-83.97050645, 33.29510865), never NRHP point [-83.97072897399994, 33.29513286500003].

## Model / stages / palette / heights
1 massing hip main block+central front gable bay+NE turret+east/south porches; 2 regular 2-story openings, arched Palladian/stained glass, turret windows; 3 porch columns/rails/steps, dormers, chimneys, finial, bands. Heights eave 7.4/total 11.9 m photo proportion. Gaps: curved porch corners squared, rear/west rhythm inferred, colors from B&W+text.

## Stage 5 fix (judge largest discrepancy)
Rebuilt the solid central front bay as the documented entrance mass: first-story pediment on grouped small columns, OPEN columned second-story porch (grouped columns, side/front rails, back-wall door flanked by stained-glass arches) under a tall pedimented gable (dentil brackets, strapwork strips) with tripartite Palladian motif (centre arch + side lights). Main hip steepened (ridge 11.0) and broken by the front cross-gable plus two projecting gabled bays on the north elevation (Photo 2) with gable lights; porch roofs hipped instead of flat slabs and pulled inside the footprint edge; turret windows seated on the cylinder; east dormer added per Photo 1; chimneys raised above ridge. Regression check vs stage-3: openings remain regular, no unevidenced complexity; all additions trace to Section 7/Photos 1-2. Awaiting separate re-judge.

## Judge reviews

# Judge review — 77000411 J. R. Carmichael House

Judge: j-ga8b (agent 9ad90f1a-dc43-4911-9102-bc89d030dbf2), separate from sculptor
905bca55-34f1-4d5e-8ec9-f2720682e449. LOCAL ONLY.
Evidence: nomination Section 7 read; Photos 1 (east front) and 2 (north side)
viewed from cache-ga8b; candidate.gltf rendered with pipeline/render_gltf_png.py
and compared. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Scores: 2/2/3/3/3 = 2.6
Verdict: HELD
Largest discrepancy: the model is a monolithic rectangular block under one low, broad hip roof with a solid central front bay, where the photos show a complex, steep-roofed Queen Anne composition whose dominant east-front element is the tall pedimented gable over an open, columned second-story porch (Palladian motif in the gable) — that open porch/gable assembly must be rebuilt and the main roof broken into the documented cross-gable/hip forms.
footprintProblem: none

## Critique

- Massing/roof (2): NE round turret with conical cap and finial, central front
  gable bay, and east+south wraparound porch are present and correctly placed,
  but the 20x16 m main block reads as one plain box; the hip roof is too low
  and broad, the front gable is small and solid rather than the tall
  pedimented feature in Photo 1, and the porch roof is a flat slab instead of
  the hipped, curved-corner porch roof in the photos. North elevation (Photo 2)
  shows projecting gabled bays that the model does not have.
- Openings/bays (2): openings are regular (no irregular/overlapping-window
  regression), but too sparse and generic: the Palladian motif is a single arch
  rather than a tripartite window, the second-story porch columns/opening are
  absent, stained-glass transoms are not distinguishable, and the turret
  windows render as panels floating off the cylinder. East front bay rhythm in
  the photo (turret / paired windows / central porch / single window / dormer)
  is not reproduced.
- Features (3): turret, finial, three tall dark chimneys (correct count and
  prominence for the north elevation), dormers, porch columns/rails/steps are
  all present. Missing/simplified: wood strapwork, shingled gable ends and
  dentil mouldings named in Section 7; curved porch corners squared; the
  first-story pediment and small-column grouping under the second-story porch
  are absent.
- Materials/color (3): light weatherboard walls, dark roof and dark-brick
  chimneys are consistent with the B&W photos and text; palette is inferred
  and honestly labelled. No strapwork/shingle texture contrast in the gables.
- Footprint fit (3): chosen GERS score 51.3, name-sim 0.80, 8.7 m, area
  449.4 m2; model extents sit essentially within the 24.2x19.4 m footprint
  (steps/rail overshoot the east edge by ~1 m). The Overture outline is a
  plain rectangle encompassing porch and turret, so it roots size/place but
  carries no plan detail — fit is adequate, not exact.

## Regression / detail check

Stage-3 candidate judged unchanged. Window shapes are regular; no complexity
added without evidence. Silhouette details checked against text+photos:
turret cap is correctly a cone with finial (not a spire/statue), chimneys are
tall and dark as photographed, dormers present but smaller/simpler than the
photo dormers, no signage documented or modelled. Main silhouette error is
the low single hip roof and solid front bay noted above.

## Independent re-judge rj-ga8b-ga1 (stage-5)

Re-judge separate from sculptor/fixer. Section 7 + tranche-cache photos read
(text-only where Photos not digitized, as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and rendered with
pipeline/render_gltf_png.py, compared against evidence and stage-3 render.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit (pass mean>=3.5, none<3, footprint>=3).

Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: main block still reads as one broad low hip-roofed box with sparse blank side walls and flat-slab porch roofs, versus the steep complex Queen Anne cross-gable composition and curved hipped porch in Photos 1-2
footprintProblem: none

Stage-5 fix verified in render: open columned second-story porch under tall pedimented gable with tripartite Palladian motif, first-story pediment on grouped columns, north gabled bays, hipped porch roofs, turret windows seated on cylinder, chimneys above ridge. Massing/openings improved from 2/2 but not to pass: roof mass still dominates as a single hip, east dormer sits awkwardly on the slope, south/west walls are sparsely fenestrated, strapwork/shingled gables/dentils only token strips, curved porch corners squared. Materials light weatherboard/dark roof/dark chimneys consistent with B&W photos (inferred). Footprint rectangle roots size/place (score 51.3, 8.7 m) but carries no plan detail. Regression vs stage-3: openings regular, no irregular/overlapping windows, no unevidenced complexity; turret cone+finial correct (not spire/statue), chimney count/prominence correct, no signage documented or modelled.
