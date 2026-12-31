---
nrhp_ref: 08001155
name: Bank of Vernal
state: utah
county: uintah
city: Vernal
address: 3 W. Main St.
gers_id: 178ac209-712f-4919-9a4c-00062d9f33aa
overture_version: 3
status: held
lon: -109.52892945714287
lat: 40.45544642857143
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001155.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001155.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001155
anchor:
  lon: -109.52892945714287
  lat: 40.45544642857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000800000054c14debdb615bc027abd84e4a3a4440957f2dafdc615bc0aa2dd0494a3a444024230ca8dc615bc0a6be87a6473a4440c25bd6b3d6615bc076960ff7473a4440f1df72abd6615bc0b4dd4e6c4f3a4440b0d63f3ed7615bc0182df64d503a4440bf1880fcdb615bc0f50e5c8a503a444054c14debdb615bc027abd84e4a3a4440
  bbox:
  - -109.5290945
  - 40.4553116
  - -109.5287274
  - 40.4555829
publishable: false
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 22149ed7-b996-4296-a226-e206bb9c3d8a
  judge_agent: f7fa4ac1-d8b8-441b-bdca-45f4138d63f7
  fix_agent: b67cdabb-f4f4-48ad-8174-ee9d536158e1
  rejudge_agent: 0cf56786-5d2b-461d-8f39-fd170f3317cc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
---

# 08001155 — Bank of Vernal

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Bank of Vernal (1916, Parcel Post Bank): two-story two-part commercial block, red pressed brick, concrete foundation/accents, flat built-up roof, decorative parapet overhang and metal cornice with entablature bands, dentils, circular elements over pilasters and geometric grille panels; bays ~16 ft, angled corner entrance bay ~12 ft at Main/Vernal Ave, three 1/1 windows per upper bay, storefronts ground floor; 1975 two-story concrete-block annex south with glass ATM/entry enclosures. Photos PDF not digitized; text Section 7 used. Evidence: NPS nomination Text Section 7/description and Photos
viewed (rendered pages) unless stated not digitized above.

## Match decision

Point-in-footprint, score 90, 817 m2, 31.1x30.0 m vs nomination ~120x100 ft (36.6x30.5 m) incl. annex; convergent.
Anchor = footprint ring vertex-mean (-109.52892945714287, 40.45544642857143), never the NRHP
point [-109.52888345599996, 40.45541919500005]. Footprint 817.1 m2, dist 0.0 m,
score 90.0, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche UT-3: chosen GERS used by this model
only (see tranche-ut3.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above
   (`rounds/stage-1.gltf`).
2. Openings/features: doors/windows/bays/porches/towers per Section 7
   and photos (`rounds/stage-2.gltf`).
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/chimneys/buttresses as documented
   (`rounds/stage-3.gltf` = candidate); lettering not modelled.

Heights: eave 8.2 m, total 9.0 m. Eave/parapet 8.2-9.0 m, two tall commercial stories; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (judge HELD, largest discrepancy first)

1916 bank separated from 1975 annex (annex lowered/set back, separation band, contrasting concrete-block accent); parapet/entablature raised with dentils both street faces and circular grille discs over pilasters; angled corner entrance bay massed; upper bays rebuilt as three regular 1/1 windows per bay; storefront mullions. Text-only evidence noted. Regression/detail: flat roof kept, slab no longer merges eras.

`rounds/stage-5.gltf` = candidate built by clean final `sculpt.py` (no stage parameter); rendered and viewed after the fix. Held/identity/footprint notes above remain in force unless stated; re-judge pending (stage 6).

## Judge reviews

# Judge review — 08001155 Bank of Vernal (uintah, Utah)

Independent judge (did not sculpt this model), tranche UT-3. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` (uv) and compared with
nomination Section 7 / README evidence and cached nomination photos in
`cache-ut3/` (where digitized; text-only/inference cases noted below).
Note: the PNG renderer ignores the embedded wall texture and shows tan;
materials judged from the glTF texture type/base colours in `sculpt.py`,
not the tan render. Openings/features judged on legibility in the model.

## Scores (each /5)

- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 2/2/2/3/3 = 2.40
Verdict: HELD
Largest discrepancy: Flat slab merges 1916 bank and 1975 annex; decorative parapet/metal cornice, dentils, pilasters, angled corner entrance and storefront bays absent (text-only evidence).
footprintProblem: merged

## Fix instructions (next round)

- Separate historic two-part block from south concrete-block annex/glass enclosures in massing.
- Angled corner bay, ~16 ft bays, three 1/1 upper windows per bay, ground storefronts.
- Red pressed brick + concrete accents, entablature/dentil/circular grille panels; raise parapet proportion.
- Re-render from nomination photo viewpoint after fixes; do not add
  complexity without evidence (regression/detail pass per SKILL.md).
- Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model),
tranche UT-3. Rendered `candidate.gltf` (verified identical to
`rounds/stage-5.gltf`) and `rounds/stage-3.gltf` with
`pipeline/render_gltf_png.py`; compared with cache-ut3 nomination
evidence/photos, README evidence, and the prior JUDGE.md above.
Materials judged from sculpt.py texture/base colours (renderer ignores
embedded wall texture). Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit.

Re-judge scores: 2/2/2/3/3 = 2.40
Verdict: HELD
Largest discrepancy: Flat slab still merges 1916 bank and 1975 annex; decorative parapet/metal cornice, dentils, pilasters, angled corner entrance and storefront bays are token (text-only evidence, no photo).
footprintProblem: merged
Regression check: Stage 5 cornice/parapet band is evidence-based, no regression; bay system still illegible.
