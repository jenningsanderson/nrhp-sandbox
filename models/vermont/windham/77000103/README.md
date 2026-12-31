---
nrhp_ref: '77000103'
name: Canal Street Schoolhouse
state: vermont
county: Windham
city: Brattleboro
address: Canal St.
gers_id: 5732433a-3c1c-4aee-a441-9ab14b7eebbf
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; School cut to documented
  100x40ft with rear mass separated; projecting bell tower with Palladian window/clock/open columned domed
  cupola, semicircular columned portico, grouped 6/6 windows with voussoir bands and bracketed cornice.
  Still held: tower/cupola read small and set back vs photo 1, side fenestration is sparse, and footprint
  is reassigned by size/form.'
lon: -72.55761871666667
lat: 42.85025251666667
eave_height_m: 7.6
total_height_m: 16.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000103.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000103.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000103
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; School cut to
    documented 100x40ft with rear mass separated; projecting bell tower with Palladian window/clock/open
    columned domed cupola, semicircular columned portico, grouped 6/6 windows with voussoir bands and
    bracketed cornice. Still held: tower/cupola read small and set back vs photo 1, side fenestration
    is sparse, and footprint is reassigned by size/form.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-a)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
footprint_problem: 'reassigned by size/form: top candidate is Brattleboro Food Co-Op (2109m2); chosen
  538m2 stone-school footprint 14m south, merged rear mass in outline'
sculpt: sculpt.py
anchor:
  lon: -72.55761871666667
  lat: 42.85025251666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000010a26b15b32352c064a18ca7d46c4540d42d967db22352c006499f56d16c4540a2d68fa8ab2352c07097fdbad36c4540b410d374ac2352c00eab2e96d86c4540107a9164b12352c07a956bc0d66c454082638511b12352c00a849d62d56c454010a26b15b32352c064a18ca7d46c4540
  bbox:
  - -72.5578054
  - 42.8501385
  - -72.5573522
  - 42.8503597
publishable: false
---

# 77000103 — Canal Street Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Canal Street Schoolhouse c.1893: 100x40ft 2-story local mountain stone, slate hipped roof bracketed cornice, two wings bisected by projecting stone bell tower with open domed cupola/clock/Palladian window, semicircular columned portico, grouped 6/6 windows stone voussoirs, water table/string course.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 5732433a score 26.2, dist 13.8m, area 538m2; evidence ['dist 13.8m']. Rejected neighbours: 29e54b28 (30, 10m), b42ac932 (16, 24m). Anchor = footprint ring vertex-mean (-72.55761871666667, 42.85025251666667), never
the NRHP point ([-72.55766893599997, 42.85043802000007]). Identity: reassigned (see footprint problem).
Footprint problem: reassigned by size/form: top candidate is Brattleboro Food Co-Op (2109m2); chosen 538m2 stone-school footprint 14m south, merged rear mass in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 14°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   7 front bays, 3 side bays, window bands [(1.3, 3.8), (5.0, 7.2)].
3. Materials/refinement: stone texture, wall [0.7, 0.66, 0.6], roof [0.32, 0.34, 0.38];
   eave 7.6 m, roof ridge 11.2 m, overall 15.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.4, HELD): 35.2m rectangle stretches the documented 100x40ft school and merges rear mass; projecting bell tower with open domed cupola/clock/Palladian window in photo 1 becomes a squat tower with solid cone, semicircular columned portico is a slab porch, grouped 6/6 windows with stone voussoirs become sparse arches; reassigned footprint.

Fix applied: School cut to documented 100x40ft with merged rear mass as separate lower block; projecting bell tower with Palladian window, clock disc and open columned domed cupola replaces squat cone tower; semicircular columned portico; grouped 6/6 windows with stone voussoir bands and bracketed cornice.
