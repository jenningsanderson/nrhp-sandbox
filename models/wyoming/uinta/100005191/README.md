---
nrhp_ref: '100005191'
name: Black and Orange Cabins
state: wyoming
county: Uinta
city: Fort Bridger
address: 37000 Business Rte. I 80
gers_id: 02e15a4f-8329-4e07-a649-a5b1e11ada88
status: held
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; provisional identity/detail: nomination not digitized; cabin
  rows unmodelled'
lon: -110.38910039999999
lat: 41.31793987142857
eave_height_m: 3.1
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005191
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; provisional identity/detail: nomination not digitized;
    cabin rows unmodelled'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -110.38910039999999
  lat: 41.31793987142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000a29520c8e6985bc04040ad58b2a84440967439cae6985bc00f88c6c9b3a84440cbc97a20e8985bc0920abec4b3a844404e4c721be8985bc0b862da92b0a8444084961a46e6985bc05e5f9099b0a844400d350a49e6985bc069bf5a5ab2a84440a29520c8e6985bc04040ad58b2a84440
  bbox:
  - -110.3891679
  - 41.3178886
  - -110.3890548
  - 41.3179867
publishable: false
---

# 100005191 - Black and Orange Cabins

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered (`render.png`,
render from south-east (Wikimedia photo viewpoint)) and compared with the nomination/substitute photos.
No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**.

## Evidence

NPS Text+Photos PDFs NOT digitized (placeholder returned, labelled not-digitized). Substitutes: WYDOT Blacks Fork/Lincoln Highway tour booklet -- cabin court c.1926-1939, two long wooden buildings each composed of four cabins with adjoining carports, restored 2009, now Fort Bridger State Historic Site; NRHP summary -- five contributing properties including two four-unit cabin buildings with carports; 2022 Wikimedia Commons photo viewed -- orange-painted horizontal siding, black trim/corner boards, false-front office with painted NEW CABINS sign, recessed entry porch, large multi-light front window, green low shed roofs, stove pipe, cabin rows behind with alternating cabin/carport bays, small windows, dark doors. Mapillary not needed (photo substitute sufficient for matched building; attribution: Wikimedia Commons contributor photo, cached as 100005191-wikimedia.jpg).

## Match decision

Top candidate `02e15a4f` accepted provisionally: 2.2 m from NRHP point, score 37.8 (next 13.6), L-plan 89.4 m2, Overture height 3.59 m, east of the two long cabin rows. **Complex flag: the two four-unit cabin/carport buildings (candidates `55aa969c` 108 m2 and `ac90992c` 110 m2, ~22 m rows) and remaining contributing resources are NOT modelled.** Matched building modelled as the false-front office in the photo; identity is provisional -- footprint is larger/deeper than the photo office suggests and may merge office + annex. Anchor unverified.

## Stages

1. Massing: L-plan west block + east wing, shed roofs, tall false-front parapet on south face.
2. Openings/features: recessed porch door, large front window, side/wing/rear windows, stove pipe.
3. Materials/refinement: orange clapboard, black corner boards/false-front trim, sign panel hint (no lettering), porch deck. Candidate = stage 3, PENDING-JUDGE.

5. Fix round (stage-3 judge HELD, mean 2.50; `rounds/stage-5.gltf` =
   candidate, **pending-rejudge**): east L leg demoted to a low blank
   orange annex (invented front/side windows and door removed, blank
   side wall per photo; leg kept for footprint fit); recessed porch in
   the left third (set-in back wall, black post, ceiling, deck, proud
   door), single large multi-light front window with sill board;
   legible block-letter NEW / CABINS / $1.00 UP sign on the false
   front; stove pipe moved to photo position; siding toned to
   peach-orange, black corner boards/green shed roofs retained.
   Skipped (judge fix 1): identity verification (office vs merged
   annex) and modelling the two cabin/carport rows -- coordinator
   match decisions, other GERS resources.

## Palette / heights

Orange horizontal siding, black trim, green shed roofs. Eave 3.1 m, false front 5.0 m, wing 2.7 m (photo proportions).

## Gaps

- Nomination not digitized; no Section 7 -- form from substitutes above, labelled.
- Matched-building identity provisional (office vs merged annex); cabin rows + other contributing resources unmodelled.
- Sign lettering not modelled as text.

## Judge reviews

# Judge — 100005191 Black and Orange Cabins (Wyoming, Uinta County, stage 3)

Independent judge (not the sculptor), very critical, per SKILL.md judge loop.
Evidence: Section 7 + nomination photos viewed in the NPS cache
(`wyoming-2026-12-30/nps-cache/`; substitutes/not-digitized labelled where
applicable), README/sculpt.py read, `render.png` compared at the photo
viewpoint. Triangulation/render artifacts in the render were not counted
as geometry. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---|
| Massing / roof | 2.5 |
| Openings / bays | 2.5 |
| Features | 2.0 |
| Materials / color | 3.5 |
| Footprint fit | 2.0 |
| **Mean** | **2.50** |

Verdict: HELD

Identity flag: PROVISIONAL / COMPLEX — nomination Text+Photos not digitized (no Section 7); judged against the 2022 Wikimedia substitute photo. Model is only the false-front office; the two four-unit cabin/carport rows that define the property are unmodelled, and the matched L footprint (89.4 m2) is larger/deeper than the photo office, suggesting office+annex merged. Anchor unverified.

## Largest discrepancy

The model does not read as the photographed office: in the photo it is a narrow false-front block, recessed porch in the left third, one large multi-light window to the right, blank orange side wall, and the painted NEW CABINS / $1.00 UP sign dominating the parapet. The render instead spreads the false front across a deep L-plan with a large lower east wing and extra front/side windows that have no photographic basis, and the sign is reduced to two black bands. That invented wing, plus omission of the cabin rows, is the largest discrepancy; orange/black/green palette is the strongest element.

## Fixes (next round, in order)

1. Resolve identity first: verify whether GERS 02e15a4f is office alone or office+annex, and model/flag the two cabin-carport rows as the principal resources.
2. Shrink massing to the narrow office volume in the photo; remove or evidence the east wing and its windows; keep the side wall blank.
3. Restore recessed porch (left third), single large front window, stove pipe position, and a legible sign panel on the false front.
4. Tone orange toward the photo's peach-orange horizontal siding; retain black corner boards and green shed roof.

## Re-judge (stage 5)

Independent judge (not the sculptor/fixer), very critical, per repo-root
SKILL.md judge loop. Evidence: README, prior JUDGE.md, sculpt.py,
render.png, and the cached 2022 Wikimedia substitute photo (NPS
Text+Photos not digitized, labelled; no Section 7). `candidate.gltf`
verified byte-identical to `rounds/stage-5.gltf` (sha256 679c29e0...).
Render triangulation/shard lines (notably across the front window)
were not counted as geometry; sculpt.py shows a single front window.
Ship-everything/honest-quality rules apply.

Identity flag: **provisional / complex-partial** — the matched L
footprint may merge office + annex and is larger/deeper than the
photographed narrow false-front office, and the two four-unit
cabin/carport rows that define the property (plus other contributing
resources) remain unmodelled. Flagged separately from component
scores and bars a pass.

| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 3.5 |
| Footprint | 2.0 |
| Mean | 2.60 |

Verdict: HELD

Pass-bar assessment: fails the bar (mean 2.60 < 3.5; Massing,
Openings, Features and Footprint all < 3), and independently HELD on
the provisional/complex-partial identity gate.

## Largest remaining discrepancy

The model still does not read as the photographed property: a deep
office block plus a large blank foreground annex leg under a broad
green shed roof, with the defining cabin/carport rows absent. The
false-front sign, which dominates the photo, is undersized,
left-shifted on the parapet and illegible as NEW / CABINS / $1.00 UP
in the render (black pixel fragments, right half of parapet blank),
and the recessed porch/door barely reads.

Comparison vs stage 3 (mean 2.50, HELD): **slightly improved**, not
regressed in intent. Prior fixes: (1) resolve identity / model cabin
rows — not addressed (explicitly skipped as a coordinator decision);
(2) shrink to narrow office, remove/evidence east wing, blank side
wall — only partly addressed: invented annex windows/door removed
and leg lowered, but the leg and the deep office volume still
dominate; (3) recessed porch left third, single large front window,
stove pipe, legible sign — porch/window/pipe addressed in sculpt.py,
sign attempted but not legible at render scale/placement, so not
addressed in effect; (4) peach-orange siding, black corner boards,
green shed roof — addressed and remains the strongest element.

Regression/detail check: opening regularity improved (one front
window, blank annex/side, no invented side windows); the shattered
front-window appearance is render triangulation over one modelled
window, not irregular geometry. Bay rhythm of the actual cabin/
carport rows cannot be checked because they are absent. Silhouette/
signage: false-front silhouette is right in kind but too wide/deep;
signage lettering is complexity that fails its purpose — pixel
letters too small and off-centre vs the photo, where NEW CABINS
fills the parapet width. Stove pipe present; no dormers/chimneys
invented, correctly.

Concrete next fixes if HELD: (a) verify office-vs-merged-annex
identity and model the two cabin/carport rows as principal
resources, or keep provisional/complex-partial HELD explicit;
(b) shrink office depth and demote or remove the annex leg from the
photo viewpoint if identity allows; (c) enlarge and centre the sign
to fill the parapet (NEW over CABINS, smaller $1.00 UP lower right)
and verify legibility in a front render; (d) make the recessed
porch opening and door read (darker recess, visible door) without
adding invented windows.
