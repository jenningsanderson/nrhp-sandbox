---
nrhp_ref: '85002007'
name: Thomas Sipple House
state: delaware
county: sussex
city: Georgetown
address: N. Bedford & New Sts.
gers_id: 9a1fd48d-1798-4b4f-851f-273db5e605c5
overture_version: 4
status: held
lon: -75.388940375
lat: 38.6930772125
eave_height_m: 5.8
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002007.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002007.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002007
anchor:
  lon: -75.388940375
  lat: 38.6930772125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004fcb0f5ce5d852c0d42d967db258434091d7de02e4d852c056d86729b45843409db00e91e4d852c085cc9541b55843405d3d8276e2d852c0babf7adcb758434009ddcab7e3d852c083442454ba5843405c936e4be4d852c0c51f459db95843401a5fc5f3e3d852c001f676f0b8584340c50fdfd3e6d852c09d3c7661b55843404fcb0f5ce5d852c0d42d967db2584340
  bbox:
  - -75.3890886
  - 38.6929471
  - -75.3888222
  - 38.6931863
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c8933a37-5816-42f2-8fb5-244dc90ef888
  judge_agent: e4836605-7cbb-4236-a319-bc27f228e2e3
  fix_agent: 9bf97223-de78-4d27-98a3-3b3978bd5db3
  rejudge_agent: c329b9f8-1707-4559-b1fc-d6fe0a06b5ca
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002007 — Thomas Sipple House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos 1-3 viewed (facade, north side, rear with milkhouse). 1861 Greek Revival/Italianate, wood weatherboard, corner pilasters, brick foundation, balanced five-bay facade, six-over-six sash with pedimented lintels, central four-panel door with transom/sidelights/pilaster surround, single-tier full-facade porch (standing-seam flat roof, box cornice, round Doric columns, brick floor), panelled shutters first/louvered second, moulded box cornices with partial returns + Italianate frieze brackets, brick chimneys at NW/SE ends and rear-ell ridge; two-story rear ell two rooms long, enclosed SE porch/sleeping porch, rear porch connecting outbuildings.

## Match decision

Top candidate chosen (score 36.1, dist 3.9 m, 234.1 m2): L-shaped outline reads as five-bay front core (SW) + rear ell/porches extending NE, in the Bedford St row. Area is large because ell, enclosed porches and rear connecting porch/outbuilding are merged into one ML outline; modelled as core+ell+porches within the outline. Identity probable-confident.
Chosen GERS 9a1fd48d-1798-4b4f-851f-273db5e605c5 v4, score 36.1, dist 3.9 m, area 234.1 m2,
Overture height 4.47393798828125, sources ['Microsoft ML Buildings'], name None,
evidence ['dist 3.9m']. NRHP point [-75.38909684599997, 38.692986862000055] (never the anchor).
Anchor = footprint ring vertex-mean (-75.388940375, 38.6930772125), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Main core u-5.8..6.2 v-12.8..-4.0 low gable axis u, full-width front porch, rear ell u-5.8..2.8 v-4..6.5, enclosed SE porch strip, rear porch + small outbuilding, end/ell chimneys.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   cornices/brackets/chimneys/dormers as documented; lettering not modelled.

Heights: eave 5.8 m, total 8.0 m. Eave 5.8/ridge 7.6 m main core, chimneys to 8.0 m from Photos 1-3 proportions (two-story, low-pitched gable); Overture height 4.47 m is below eave, not used.
Uncertainties: Merged outline: ell/porch/outbuilding splits inferred from Sec.7; total depth 25 m includes connecting porch. Anchor unverified.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage 5 fix (judge HELD 3.1)
Largest discrepancy addressed: chimneys rebuilt as exterior brick (accent)
end stacks at both gable ends, ground to 8.3 m (TOTAL updated 8.0->8.3), plus
accent rear-ell ridge stack, replacing stubby white insets (Sec.7 NW/SE ends).
Outbuilding/milkhouse now attached: enclosed connecting rear porch with windows
both sides and shed roof, shared foundation plinth, milkhouse windows and
pyramidal roof per Photo 3 — no longer detached/floating. Porch roof given
documented box-cornice/frieze trim on front and ends instead of a plain slab.
Regression check: five-bay facade/shutter regularity unchanged. Render checked:
prominent end stack, attached connector+milkhouse with pyramidal roof read
correctly. Saved rounds/stage-5.gltf = candidate.gltf.

## Judge reviews

# Judge — 85002007 (separate critical judge, did not sculpt)

Final scores: 3.0/3.5/3.0/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Merged ML outline forces core/ell/porch/outbuilding splits; outbuilding reads detached and end chimneys are stubby insets, not brick end stacks.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Rendered candidate.gltf with pipeline/render_gltf_png.py and compared with cached nomination Text/Photos.

Identity: probable-confident — L-shaped outline in Bedford St row reads as 5-bay core plus rear ell, but outline merges ell, enclosed porches, connecting porch and outbuilding/milkhouse, so splits/depth are inferred. Five-bay facade, regular 6/6 rhythm, shutters, pedimented lintels, full-facade porch with Doric columns, brackets and corner pilasters are documented and present; main low gable and two-storey ell massing are plausible vs Photos 1-3. Weaknesses: rear outbuilding appears detached/floating in render, porch roof is a plain slab, and chimneys are short inset stubs rather than prominent NW/SE brick end stacks. White weatherboard palette correct.

## Re-judge (stage-5, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Merged ML outline forces core/ell/porch/outbuilding splits with inferred depth; end stacks read near-black rather than brick.
footprintProblem: merged

Justification: Stage-5 fix verified in fresh render + sculpt.py (candidate = stage-5.gltf): chimneys are now prominent exterior end stacks at both gable ends (ground to 8.3 m) plus rear-ell ridge stack, replacing stubby white insets; milkhouse is attached via enclosed windowed connecting porch on a shared plinth with pyramidal roof per Photo 3, no longer detached/floating; porch roof has box-cornice/frieze trim. Five-bay facade, regular 6/6 rhythm, shutters, Doric-column full-facade porch, brackets/pilasters and white weatherboard palette unchanged — no regression. Deductions: chimney accent colour is near-black, not brick red; and footprint fit stays 2.5 because the 234.1 m2 outline merges ell, enclosed porches, connector and milkhouse so splits/depth remain inferred (<3 bar), holding the model despite all other scores at 3.5. Identity: probable-confident — L-shaped Bedford St outline reads as five-bay core plus rear ell, 3.9 m distance.
