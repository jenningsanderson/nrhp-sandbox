---
nrhp_ref: '79002004'
name: Wolleson--Nicewander Building
state: oklahoma
county: noble
city: Perry
address: 615 Delaware St.
gers_id: 9f004852-d6a4-432f-a033-20546a12a8c1
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.28614609
lat: 36.28757978
eave_height_m: 7.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002004.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002004.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002004
sculpt: sculpt.py
anchor:
  lon: -97.28614609
  lat: 36.28757978
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000279aacf6555258c005f23680c824424049754bbc4d5258c08da72f95c8244240081390404d5258c00a0b934ec9244240d88ef3484d5258c036711706d12442403763e2a04e5258c0e272bc02d124424061e28fa24e5258c03b9ee0acd2244240a2e58a9c4f5258c07c5f5caad22442407866dd9a4f5258c04ee1f725d12442407d0970d5505258c0fae29c22d1244240a7881dd7505258c0d690b8c7d22442402195bd00565258c088974cbad2244240279aacf6555258c005f23680c8244240
  bbox:
  - -97.2864992
  - 36.2873688
  - -97.2859651
  - 36.2876825
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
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

# 79002004 — Wolleson--Nicewander Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1900 Wolleson-Nicewander/Triton Building two-story red brick/sandstone Richardsonian Romanesque, four arched second-story windows with colonnettes/lion heads, wrought-iron railings, TRITON parapet sign, eyebrow dormers, first floor later concrete veneer over original facade, large double door with horseshoe rosette. Photo front detail viewed.

## Match decision

Chosen GERS `9f004852-d6a4-432f-a033-20546a12a8c1` v1, score 35.5, dist 4.5 m,
area 1559.0 m², sources OpenStreetMap. score35.5 dist4.5 but footprint 1559m2 merged block 47.7x34.5; model 16x15m front block offset toward point, identity_held merged.
Anchor = footprint ring vertex-mean (-97.28614609, 36.28757978), never the NRHP point
(-97.28639988999998, 36.28732814000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16×15 m block on footprint axes
   (u at 180°, front at +v, centre offset 23,16 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): enlarged TRITON parapet sign panel (lettering not modelled), low wide eyebrow dormers, lion-head blocks, colonnettes flanking arched windows, horseshoe rosette and stronger railings; merged footprint remains held.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 7.6 m / total 9.2 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 79002004 Wolleson--Nicewander Building
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: merged block footprint 1559m2/47.7x34.5m with 16x15m front block offset toward point; TRITON parapet sign, lion heads/colonnettes and eyebrow dormers barely read
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Four arched second-story windows and double door are visible and red brick/sandstone suggested, but Richardsonian detail, wrought-iron railings and horseshoe rosette are lost. Identity_held merged.
Regression/detail check: Arched windows regular four, eyebrow dormers tiny, no spurious chimney; signage blank.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/2.5/3/2 = 2.80
Verdict: HELD
Largest discrepancy: merged block footprint 1559m2/47.7x34.5m with 16x15m front block offset toward point; TRITON parapet sign, lion heads/colonnettes and eyebrow dormers barely read
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (enlarged TRITON parapet sign panel (lettering not modelled), low wide eyebrow dormers, lion-head blocks, colonnettes flanking arched windows, horseshoe rosette and stronger railings; merged footprint…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
