---
nrhp_ref: '66000759'
name: Wapiti Ranger Station
state: wyoming
county: Park
city: Wapiti
address: Shoshone National Forest
gers_id: fb00c892-519a-42ba-abb2-ca8b9508a826
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; rectangle envelope vs documented U-plan; named eastern candidate
  rejected as later cluster building
footprint_problem: wrong-shape
lon: -109.6143058
lat: 44.4644752
eave_height_m: 3.0
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000759.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000759.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000759
sculpt: sculpt.py
anchor:
  lon: -109.61430580000001
  lat: 44.46447515
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (wyoming-matches.json top candidate)
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000050000004989b8944e675bc088f19a57753b46403bfa04f552675bc023e47272753b4640d6d5d3fd52675bc0781c5080723b4640e464879d4e675bc0dd297865723b46404989b8944e675bc088f19a57753b4640
  bbox:
  - -109.6144404
  - 44.4644286
  - -109.6141712
  - 44.4645217
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; rectangle envelope vs documented U-plan; named eastern candidate
    rejected as later cluster building
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 66000759 - Wapiti Ranger Station

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself and copies it to `rounds/stage-5.gltf`; stages 1–3 frozen as judged, stage 5 = candidate, hash-verified). Rendered SE with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures. JUDGE.md not edited by the fixer. Status: **HELD (judge 2.70), stage-5 fix pending re-judge**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30 (`66000759-Text.pdf`, `66000759-Photos.pdf`, extracted text + photo pages viewed: 1975 long south log front behind split-rail fence with two stone chimneys visible, gable end with rear wing). Section 7: single-story brown log cabin built 1903 by W. H. Pierce, first federally funded ranger station; originally rectangular, two additions at the rear make a U-shaped structure; three stone chimneys, one in the original section and one in each addition; low-pitch gabled roof; brown split-rail fence 175 x 150 ft separating it from eight more recent Forest Service structures nearby; a few yards south of the North Fork of the Shoshone River, U.S. Route 16 about fifty yards south.

## Match decision / footprintProblem evidence

Top candidate `fb00c892-519a-42ba-abb2-ca8b9508a826` v1 accepted: score 66.8, polygon-overlap 1.00 of footprint, 21.3 x 10.3 m E-W rectangle — the westernmost building of the cluster, axis facing the road (south) and river (north), matching the nomination's "west of these later buildings". The second candidate `fb7292c1-32de-424d-8faf-4d37dd026f03`, named "Wapiti Ranger Station" in OSM, sits about 45 m east inside the later cluster and is diagonally oriented; it was rejected as a later administrative building carrying the station name. The accepted outline is a plain rectangle against the documented U-shaped plan, hence footprintProblem: `wrong-shape` (single value). The model builds the U (front bar + two rear wings, open courtyard notch to the north) inside the rectangle envelope. Anchor is the footprint ring vertex-mean (closing vertex excluded), never the NRHP point.

## Stages

1 Massing: U-plan prisms (south front bar, west/east rear wings) to 3.0 m eave, low-pitch gable roofs (front ridge 5.0 m, wing ridges 5.4 m). 2 Openings/features: south log front windows + center door, gable-end and rear-wing windows, courtyard windows/door, three stone chimneys, split-rail fence south of the cabin. 3 Materials/refinement: log-course shadow bands, stone foundation band, corner log posts. Rendered SE with `pipeline/manual/render_fit.py` and viewed: long log front, rear wings, three chimneys and rail fence read against the 1975 photos.

## Palette / heights

Brown logs, dark shingle/shake roof, stone chimneys/foundation, dark sash. Heights photo-estimated: eave 3.0 m, front and wing ridges 5.0 m, chimney tops 6.2 m (no Overture height).

## Stage 5 fix round (pending re-judge)

Judge HELD 2.70 fixes applied: both rear-wing gable ridges rebuilt to 5.0 m, the front-ridge height (stage 3 wrongly used the 6.2 m chimney-top height, towering over the front bar); 6.2 m is now chimney tops only, three stone chimneys kept one per section. Wide multi-pane windows are centred under each wing gable (and widened on the east/west gable ends) with horizontal siding lines in the gable triangles, per photo ph-3. The stone foundation band now runs only under the three U bars — the open courtyard notch is no longer filled at ground level. The split-rail fence is modelled as the south segment only, within the building width, not the full 175 x 150 ft enclosure. U proportions (notch/wing widths, front-bar depth) remain inferred — the nomination gives no dimensions. footprintProblem remains the single value `wrong-shape`.

## Gaps / unmodelled

Exact U notch dimensions, wing widths and window counts are inferred (nomination gives no dimensions); interior modernized residence out of scope; later cluster buildings not modelled. Judge should weigh the rectangle-vs-U envelope and the rejected named candidate.

## Judge reviews

# Judge review — 66000759 Wapiti Ranger Station

Independent judge: a separate agent who did not sculpt this model.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld.

## Scores (0–5)

- Massing/roof: 2.5
- Openings/bays: 2.5
- Features: 3.0
- Materials/color: 3.0
- Footprint fit: 2.5
- **Mean: 2.70**
- **Verdict: HELD**

## Evidence checked

Nomination Section 7 read in the shared Wyoming NPS cache
(`66000759.txt` / `66000759-Text.pdf`) and nomination photos viewed
(`66000759-ph-1.png`: long south log front behind the rail fence, two
stone chimneys visible; `66000759-ph-3.png`: gable end with rear wing,
wide multi-pane gable window, stone chimneys). Section 7: single-story
brown log cabin built 1903, originally rectangular, two additions at
the rear make a U-shaped structure, three stone chimneys (one in the
original section, one in each addition), brown split-rail fence
175 x 150 ft separating it from eight more recent Forest Service
structures, west of those later buildings. README.md, sculpt.py and
render.png also checked. Candidate verified equal to stage 3:
`candidate.gltf` and `rounds/stage-3.gltf` are identical
(sha256 25fcb0b79ebab18cb225fa29cee6e5e240a9be7d92189530330ca9f4970cada6).

## Identity check

Identity is reasonably firm but the plan is not: top candidate
`fb00c892-519a-42ba-abb2-ca8b9508a826` v1, a 21.3 x 10.3 m E–W
rectangle, polygon-overlap 1.00, westernmost building of the cluster
as the nomination requires; the named "Wapiti Ranger Station"
candidate about 45 m east was rejected as a later cluster building.
Anchor unverified. The accepted outline is a plain rectangle against
the documented U-shaped plan, and the U (notch width, wing widths,
front-bar depth) is modelled inside that envelope with no dimensions
in the nomination — so footprint fit is scored on the invented U, not
on the envelope alone.

footprintProblem (single allowed value): `wrong-shape`

## Largest remaining discrepancy

The rear wings tower over the front bar. sculpt.py builds both wing
gables to TOTAL = 6.2 m — the stated chimney-top height — against a
5.0 m front ridge and 3.0 m eave, giving near-50° wing roofs that
render as two tall blocks poking above the long front roof. Neither
nomination photo shows that silhouette: the rear wing in
`66000759-ph-3.png` has a moderate-pitch gable at roughly the front
roof's height, with horizontal siding in the gable triangle and a wide
multi-pane window centred under it, where the model puts a narrow
single window. The U-in-rectangle idea is right; its proportions and
roof heights are not evidenced and read wrong from the documented
viewpoints. A stage-3 foundation band drawn across the full rectangle
also fills the open courtyard notch at ground level.

## Specific fixes for next round

1. Rebuild wing roofs to a ridge at or near the front ridge height
   (verify against `66000759-ph-3.png`); reserve 6.2 m for chimney
   tops only. This is the silhouette fix that matters most.
2. Evidence the U proportions — notch width, wing widths, front-bar
   depth — from the nomination boundary map, aerial imagery or a
   measured plan; until then label them inferred and do not let the
   rectangle envelope imply they are surveyed.
3. Gable ends: wide multi-pane window centred under each wing gable
   with horizontal gable siding, per the photo, instead of narrow
   single windows; verify the south-front window/door rhythm against
   the photos rather than an even invented four-window rhythm.
4. Remove the foundation band across the courtyard notch; run it only
   under the three U bars. Keep the three stone chimneys (count and
   one-per-section placement are correct) but check their positions
   against the two chimneys visible in the south-front photo.
5. Fence: model it as the documented split-rail administrative fence
   enclosing the cabin (175 x 150 ft) or clearly as a south segment
   only — the current straight two-rail line extending beyond the
   footprint reads as a generic paddock fence, not the nomination's
   split-rail enclosure.

Judge touched only this JUDGE.md; sculpt.py and README.md were not edited.

## Re-judge (stage 5)

Independent re-judge: a separate agent who did not sculpt or fix this
model. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld. (Not a provisional/substitute-photo model —
nomination evidence exists — but the same bar applies.)

Evidence checked: prior JUDGE.md (2.70 HELD), README.md stage-5 notes,
sculpt.py stage-5 code, and render.png, against the nomination evidence
as recorded in the prior review (Section 7 read; photos
`66000759-ph-1.png` long south log front behind the rail fence with two
stone chimneys, `66000759-ph-3.png` gable end with rear wing, wide
multi-pane gable window, stone chimneys; single-story 1903 log cabin,
originally rectangular, two rear additions making a U, three stone
chimneys one per section, split-rail fence 175 x 150 ft, west of the
later Forest Service structures). Candidate verified equal to stage 5:
`candidate.gltf` and `rounds/stage-5.gltf` are identical (sha256
b1f431f8f57576d17f2360cd44c6ab55325dbf0afb5c530c54233c1b9e5a1129),
and differ from the frozen stage 3.

Identity check: identity remains reasonably firm, plan does not — top
candidate `fb00c892-519a-42ba-abb2-ca8b9508a826` v1, 21.3 x 10.3 m
E–W rectangle, polygon-overlap 1.00, westernmost building of the
cluster as the nomination requires; the named "Wapiti Ranger Station"
candidate ~45 m east was correctly rejected as a later cluster
building; anchor unverified. The accepted outline is still a plain
rectangle against the documented U-shaped plan, with the U proportions
(notch/wing widths, front-bar depth) modelled inside that envelope
with no dimensions in the nomination.

footprintProblem (single allowed value): `wrong-shape`

Regression check: the stage-5 fixes are real and no regression found —
both rear-wing gable ridges are rebuilt to 5.0 m, the front-ridge
height, so the wings no longer tower over the front bar; 6.2 m is now
chimney tops only, three stone chimneys kept one per section; wide
multi-pane windows are centred under each wing gable (and widened on
the east/west gable ends) with horizontal siding lines in the gable
triangles, per photo ph-3; the stone foundation band runs only under
the three U bars, leaving the courtyard notch open at ground level;
the fence is the south segment only, within the building width,
instead of extending beyond the footprint.

### Scores (0–5)

- Massing/roof: 3.5
- Openings/bays: 3.0
- Features: 3.0
- Materials/color: 3.0
- Footprint fit: 2.5
- **Mean: 3.00**
- **Verdict: HELD**

### Largest remaining discrepancy

The invented U inside the rectangle envelope: notch width, wing
widths and front-bar depth still have no measured source, so footprint
fit stays 2.5 and blocks a PASS on its own. Secondary gaps: the south
front keeps an even, unverified four-window rhythm, the chimneys
render pale cream rather than stone, and the south fence segment reads
as a straight two-rail line rather than the documented split-rail
enclosure. Evidencing the U proportions from the nomination boundary
map, aerial imagery or a measured plan is the fix that matters most.

Re-judge touched only this JUDGE.md; sculpt.py and README.md were not
edited.
