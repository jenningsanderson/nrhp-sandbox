---
nrhp_ref: '11000704'
name: Smith, E.L., Roundhouse Granite Shed
state: vermont
county: Washington
city: Barre
address: 23 Burnham Meadows
gers_id: d8865e73-54ae-4284-821e-cc144445593e
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Strongest model:
  sixteen-sided roundhouse, faceted conical aluminium roof, ring courses and one window per floor per
  facet; restored cupola correctly removed for extant state. Adjacent sheds are plain, some facet windows
  still overlap, and diameter/partition inside merged footprint are inferred.'
lon: -72.50510508571429
lat: 44.19892265714286
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000704.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000704.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000704
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Strongest model:
    sixteen-sided roundhouse, faceted conical aluminium roof, ring courses and one window per floor per
    facet; restored cupola correctly removed for extant state. Adjacent sheds are plain, some facet windows
    still overlap, and diameter/partition inside merged footprint are inferred.'
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3
  - 3.5
  - 3.5
  - 3
footprint_problem: 'merged footprint: roundhouse diameter inferred from footprint width; adjacent sheds
  simplified'
sculpt: sculpt.py
anchor:
  lon: -72.50510508571429
  lat: 44.19892265714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000ebf18cc7562052c0ae388bcd7d1946409219b9b8572052c0f05b63867c1946409a5e622c532052c0700bf1a375194640f9f0d187532052c0c47f153b7519464070f32103542052c0b35cdb8074194640cb30ee06512052c0619e3afb6f19464019d46d3f4f2052c072e94e6672194640ebf18cc7562052c0ae388bcd7d194640
  bbox:
  - -72.5053541
  - 44.1987299
  - -72.5048369
  - 44.1991517
publishable: false
---

# 11000704 — Smith, E.L., Roundhouse Granite Shed

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1889 sixteen-sided (roundhouse) granite cutting shed, two stories, each of 16 sides historically four window openings (two per floor), timber post-and-beam, vertical clapboard siding after 1968 fire (Section 7).
- Sixteen-sided conical hipped roof, facets 11.5-14.3ft, aluminium clad; original 16-sided cupola lost in fire (modelled as documented original feature, flagged).
- Footprint merges roundhouse with adjacent rectangular granite sheds; roundhouse modelled as 16-gon cylinder/cone inside footprint, sheds as side blocks. Photos PDF placeholder; text only.

## Match decision

confident (point-in-footprint, score 90). Chosen d8865e73-54ae-4284-821e-cc144445593e score 90.0, dist 0.0m,
area 456.4m2, Overture height 8.2, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.50510508571429, 44.19892265714286), never the NRHP point [-72.50522790699995, 44.19907069000004].
Footprint problem: merged footprint: roundhouse diameter inferred from footprint width; adjacent sheds simplified.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.2m/cone top 10.4m, cupola to 12.8m; Overture height 8.2m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 3.1 (massing/roof 3.5, openings/bays 3, features 3, materials/color 3, footprint fit 3). Largest discrepancy: Sixteen-sided roundhouse with conical faceted roof is the strongest model here, but windows overlap as X shapes rather than two openings per floor per side, adjacent rectangular sheds are plain beige blocks, and the modelled cupola restores a feature lost in the 1968 fire rather than the documented extant state. Aluminium-clad roof colour is right; vertical clapboard is uniform beige. Photos placeholder, judged on Section 7.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Removed the restored cupola so the model shows the documented extant state (flat cap at the cone apex), narrowed the roundhouse openings to one non-overlapping window per floor per facet with ring courses at floor and eave, and gave the adjacent sheds sliding doors and foundation bands; vertical clapboard lightened with dark glass. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
