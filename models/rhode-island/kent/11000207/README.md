---
nrhp_ref: '11000207'
name: Spencer-Shippee-Lillbridge House
state: rhode-island
county: Kent
city: East Greenwich
address: 12 Middle Rd
gers_id: 27a54bf0-40fb-49c3-acb3-4184b6c50837
overture_version: 1
status: held
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
lon: -71.46361761
lat: 41.6569817
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000207.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000207.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000207
sculpt: sculpt.py
anchor:
  lon: -71.46361761
  lat: 41.6569817
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000cb69aa82acdd51c07ea99f3715d44440d8eced3babdd51c047d2246717d4444008e753c7aadd51c0a11d26d016d44440bb945faba9dd51c0d62ab0b618d444407f2ebf78abdd51c01cff4f0f1bd44440cb80b394acdd51c0e7f1c52819d44440d8d248f0abdd51c0a61cdd5218d4444078263449acdd51c0d6e830ba17d44440a25d2adbacdd51c03b0ac67718d444402a2790c8addd51c04215ede016d44440cb69aa82acdd51c07ea99f3715d44440
  bbox:
  - -71.4637319
  - 41.6568975
  - -71.4634808
  - 41.6570758
publishable: false
footprint_problem: too-big
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: 2e79d2f7-0fc9-487c-bddd-cfe69f8f279c
  judge_agent: 3078d5e1-adf6-47d1-aa02-ce2683a5ebfd
  fix_agent: 5b05ce57-3aaf-4bf2-b15d-424969fa80d1
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000207 — Spencer-Shippee-Lillbridge House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Large 2.5-storey gable-roofed timber-frame house, five bays wide, three bays deep, large central brick chimney, vernacular Georgian, faces northwest (Section 7).
- Clapboard, plain cornerboards, low stone foundation; symmetrical front/gable ends; pedimented front doorway fluted pilasters, leaded sidelights, 8-panel door (1930s Colonial Revival); molded window caps/sills, 6/6 sash, paired 6/6 attic windows in gable ends.
- Small off-centre 2-storey rear ell (mid-19th c.); moderately deep eaves, slender cornice returns. Complex: wagon shed, horse barn, milk/pump/screen houses are contributing outbuildings - main house only modelled, flagged.

## Match decision

REASSIGNED: rejected top candidate c8b56993 score 38.1 dist 1.9m area 52m2 (10x10m diamond, far too small for documented large 5x3-bay house; an outbuilding). Chosen 27a54bf0 score 30.5 dist 9.5m area 175.2m2, nearest defensible <=25m flagged assumptive; joined-block outline fits main house + rear ell. Identity: assumptive, size-convergent.
Chosen GERS 27a54bf0-40fb-49c3-acb3-4184b6c50837 (Overture version 1, score 30.5, dist 9.5m, area 175.2m2).
Anchor = footprint ring vertex-mean (-71.46361761, 41.6569817), never the
NRHP point (-71.46352967499996, 41.657148144000075).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.6m from 2.5 storeys, 5x3 bays in nomination; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering on signs/friezes is a plain band, not modelled text.

5. Stage-5 judge fix (HELD mean 3.00): footprint re-framed so the long
   11.9 m elevation is the 5-bay front and the 8.5 m depth the 3-bay gable
   ends (ridge parallel to front); joined block behind becomes the rear ell,
   shrunk/stepped inside its footprint block (lower eave/ridge) so it reads
   subordinate and off-centre; door gains leaded sidelights, fluted
   pilasters with capitals and a pediment; cornerboards added. Regression
   check vs stage-3: window rhythm stays regular, paired attic windows kept;
   reassigned/assumptive GERS identity NOT cleared. `rounds/stage-5.gltf` =
   candidate (candidate.gltf was absent, now rebuilt), rendered.

## Judge reviews

# Judge review — 11000207 Spencer-Shippee-Lillbridge House

Independent critical judge (did not sculpt this model). Candidate rendered to
judge-render.png from rounds/stage-3.gltf and compared with cache-kent-2
nomination photos/text, README evidence and sculpt.py; regression/detail/
identity pass included (window regularity, bay rhythm, silhouette details,
stage-1 vs stage-3, match identity). Pass bar: mean >=3.5, no category <3,
footprint fit >=3. Ship everything with quality noted either way.

Final scores: massing/roof 2.5, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 2.5 (mean 3.00)
Verdict: HELD-QUALITY (shipped, noted)
Largest discrepancy: Proportions inverted: 5-bay front crammed on 8.5 m short side while depth is 11.9 m, and rear ell is nearly main-block sized rather than a small off-centre ell
footprintProblem: true - reassigned assumptive match (score 30.5, 9.5 m) after rejecting top candidate as outbuilding; joined-block outline forces main+ell into two near-square blocks

Justification: Openings are regular 5-bay front with paired attic gable windows and central chimney, matching text. But documented large 5-wide x 3-deep house should read wider than deep; model reads deep/narrow and ell (9.8 m) rivals main block. Door pediment is a slab without fluted pilasters/leaded sidelights. Clapboard palette plausible, low foundation band present. Regression/detail: windows stay regular stage-1 to 3, no over-complication; identity size-convergent only, footprint fit demotes. Note candidate.gltf absent in folder; judged rounds/stage-3.gltf rendered to judge-render.png.

Fixes: Re-frame footprint so 5-bay front is the long elevation or document why outline dictates otherwise; shrink/step rear ell; add pilasters/sidelights; re-verify reassigned GERS identity.

## Re-judge — stage-5 (independent, did not sculpt)

Rendered rounds/stage-5.gltf (=candidate.gltf) to rejudge-render.png; compared
with stage-3 judge-render.png, README stage-5, sculpt.py and cache-kent-2
nomination text/photos. Pass bar: mean >=3.5, no category <3, footprint >=3.

Re-judge scores: massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5 (mean 3.30)
Verdict: HELD
Largest discrepancy: Rear ell is still near-main-block in plan (8.3 x 7.5 m, eave 5.4 m vs main 11.9 x 8.5 m / 6.2 m) rather than the documented small off-centre ell, on a reassigned assumptive footprint
footprintProblem: true - reassigned assumptive match (score 30.5, 9.5 m, top candidate rejected as outbuilding); identity size-convergent only and not cleared by re-framing

Justification: Re-framing works: long 11.9 m elevation is now the regular 5-bay front (even 2.35-2.4 m rhythm, centre door), 8.5 m depth carries 3-bay gable ends with paired attic windows, ridge parallel to front, large central chimney retained - the inverted proportions of stage-3 are gone in render. Door gains leaded sidelights, fluted pilasters with capitals, pediment and cornerboards; clapboard/low foundation plausible. Ell was shrunk/stepped and reads subordinate in height, but its plan area (~62 m2 vs main ~101 m2) still contradicts 'small ell'. Regression/detail: windows remain regular stage-3 to stage-5, paired attic windows kept, no over-complication; complexity added is documented. Held on footprint/identity and mean, not on openings. Next fix: verify reassigned GERS identity and ell extent against address/aerial; shrink ell further only if evidence supports it.
