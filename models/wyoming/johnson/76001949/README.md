---
nrhp_ref: '76001949'
name: Carnegie Public Library
state: wyoming
county: Johnson
city: Buffalo
address: 90 N. Main
gers_id: fe49043b-fb1c-41fe-be8f-d8d249bd6f84
status: held
lon: -106.69996836666667
lat: 44.34797088095238
eave_height_m: 4.6
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001949.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001949.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001949
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; merged museum-complex footprint; original-block split estimated
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.69996836666667
  lat: 44.34797088095238
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000001600000045ad7a0acaac5ac07491e79f852c46405dd83ff4c9ac5ac0f6ab4a6c882c4640eb138abeccac5ac00d1c2b8c882c4640eb138abeccac5ac05a571696892c46401b118c83cbac5ac07ea3c27d892c464062eeff88cbac5ac036678ef6892c46408ce3761ecbac5ac066eb2aee892c4640daaed007cbac5ac047567e198c2c4640c8e41e5ccbac5ac018d2e1218c2c46406ecacb50cbac5ac0c4b9e1d28c2c46409874ef3cccac5ac0d0f1d1e28c2c4640a3c3e85eccac5ac0db85e63a8d2c46403ecdc98bccac5ac08811c2a38d2c4640d35bf22ecdac5ac04cb159e48d2c46402ce97294cdac5ac09449b2b38d2c464061fc34eecdac5ac0e7bdd64a8d2c4640fc05161bceac5ac023c21ac28c2c464096f551fcceac5ac0c4b9e1d28c2c4640842ba050cfac5ac093ca6f2c832c46402ddb3d2fcbac5ac087365bd4822c46408ce3761ecbac5ac0450d4ba8852c464045ad7a0acaac5ac07491e79f852c4640
  bbox:
  - -106.7001535
  - 44.3477426
  - -106.6998263
  - 44.3480802
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; merged museum-complex footprint; original-block split estimated
---

# 76001949 - Carnegie Public Library

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**. Nomination
Text+Photos PDFs fetched cache-first sequentially from NPS pdfhost (no 429);
Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

Section 7 read; Photos 1-2 (east front) viewed. 1909 Neoclassical native stone, main floor over finished basement, entry steps up to main floor, contrasting quoins, cut-stone lintels, stucco in east gable. Photo: inset portico with two round columns, double door with transom/sidelights, JOHNSON COUNTY LIBRARY frieze, large diamond-transom windows flanking, hip roof, semicircular bay on north side toward west end, basement windows.

## Match decision

Top candidate fe49043b-fb1c-41fe-be8f-d8d249bd6f84 'Jim Gatchell Memorial Museum' v2 accepted on point-in-footprint (score 90.0, dist 0). footprintProblem: 696.1 m2 outline merges the 1909 library with later museum additions extending south/east/west; original block modelled in the NE portion (east front at local u=6.1, north bay following the outline arc at u=-4.4, NRHP point inside this block), additions NOT modelled, split estimated from photo/point/arc - coordinator to record footprintProblem in index. Anchor unverified.

## Stages

1. Massing: stone block, hip roof, front pediment gable, semicircular north bay + conical roof. 2. Openings: portico columns/door/transom/sidelights, large front windows, basement + side + bay windows. 3. Materials/refinement: entablature, sign band with relief letter ticks, plinth, quoins, entry steps. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

Pale native ashlar stone, grey hip roof, dark glazing. Eave 4.6 m (Overture 4.64 m), ridge 7.1 m, pediment 6.1 m.

## Gaps

- Museum additions inside footprint unmodelled; original/addition split estimated, not surveyed; diamond transom glazing approximated.
- Anchor unverified (footprint ring vertex-mean).

## Stage 5 fix round (pending re-judge)

Modelled 1909 block shortened (west end -12.5 -> -8.0 m) so the east front is the hero elevation; later museum additions in the merged 696 m2 outline remain UNMODELLED and flagged, not stretched into the library. Full-width central pediment with stucco tympanum, continuous entablature/frieze with relief-letter band, inset portico with two larger round columns proud of the front, recessed door bay, double door + transom + sidelights, flanking windows with diamond-pattern transoms, basement windows, semicircular north bay with cornice ring and curved roof. Quoins reduced to near-flush cut stone; palette unified to pale native stone. Regression check: bay position, front window/door rhythm retained.

Candidate = stage 5 (`rounds/stage-5.gltf`, identical to `candidate.gltf`); render.png re-rendered from the nomination photo viewpoint. Awaiting independent re-judge; stage-3 HELD scores in JUDGE.md stand until then.

## Judge reviews

# Independent Judge — 76001949 Carnegie Public Library (stage 3)

Judge: independent, not sculptor, very critical. Evidence: nomination Section 7/8 + Photos 1–2 (east front) in NPS cache; stage-3 `render.png`. Triangulation/render artifacts not scored as geometry. Pass bar (SKILL.md): mean ≥3.5, no category <3, footprint ≥3.

| Category | Score /5 |
|---|---:|
| Massing/Roof | 2.5 |
| Openings/Bays | 3.0 |
| Features | 2.5 |
| Materials/Color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **2.7** |

Verdict: HELD

## Largest discrepancy
The east front — the building's identity — is demoted to the short end of an over-long merged block. Photo 1 is a near-symmetric Neoclassical front: prominent central triangular pediment with stucco gable, inset portico on two round columns, JOHNSON COUNTY LIBRARY frieze, and large diamond-transom windows flanking the double door. In the render the pediment is a small hip-like bump, the portico/columns and frieze are barely legible, and a vast shallow hip roof over a long rectangular mass (museum additions merged into the 696 m² footprint) dominates. The semicircular north bay visible in the photo is not readable.

Identity flag: AT RISK — reads as a generic stone hall with a hip roof, not the 1909 Carnegie library front. Contrasting quoins render as exaggerated stacked blocks at corners rather than cut-stone quoins.

## Fixes (numbered, in priority order)
1. Rebuild the east front as the hero elevation: full-width central pediment (stucco tympanum), entablature/frieze band, inset portico with two properly proportioned round columns, steps up to main floor.
2. Shorten/separate the modelled 1909 block from later museum additions inside the merged footprint; do not stretch the library into a long rectangle. Flag the unmodelled additions explicitly.
3. Restore flanking large windows with diamond-pattern transoms, double door with transom/sidelights, and basement windows below (main floor over finished basement).
4. Model the semicircular north bay with its own roof/cornice following the footprint arc, visible from the northeast.
5. Tone quoins to contrasting cut stone flush with ashlar walls; unify pale native-stone palette (current two-tone patchwork reads as render noise, not stone).
6. Re-render from Photo 1 viewpoint (due east, slightly north) for re-judge.

## Re-judge (stage 5)

Independent judge, not the sculptor/fixer. Judged against nomination Section 7, cached Photo 1 (east front), README/JUDGE evidence, `render.png`, and `sculpt.py` (X-diagonals across windows/door and large hip-roof triangles are render triangulation, discounted; pediment gable, columns, diamond-transom polys, quoin blocks, frieze ticks and bay are real geometry). Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256 4e774496...).

Identity flag: **merged** — point-in identity correct for the 1909 library, but the 696 m2 outline merges later museum additions; original block modelled in the NE portion with an estimated split, additions unmodelled, anchor unverified. Flagged separately from front-elevation quality.

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 2.5 |
| Mean | 3.1 |

Verdict: HELD

Pass-bar assessment: mean 3.1 < 3.5 and footprint 2.5 < 3, so fails (no other category <3). Ship with quality noted; iterate.

## Largest remaining discrepancy

The east front is now the hero elevation, but the mass behind it is still wrong: a vast steep grey hip roof dominates a long stone block, and the central pediment is a pale triangular gable roof intersecting that hip rather than the low, wide pediment/entablature composition in Photo 1, where the roof sits quietly behind the frieze. The semicircular north bay reads as a separate turret-like drum with a conical cap detached at the side, quoins still protrude as stacked blocks, and the diamond transoms are single solid diamond shapes floating over the flanking windows instead of diamond-lattice glazing within rectangular transom frames.

Stage-3 comparison / prior fixes: **improved, not regressed** (stage-3 mean 2.7 -> 3.1). Fix 1 (full pediment, stucco tympanum, entablature/frieze, inset portico, two round columns, steps) addressed in kind, proportions still roof-heavy. Fix 2 (shorten/separate 1909 block from additions, flag unmodelled) partly addressed: shortened -12.5 to -8.0 m and flagged, split still estimated inside merged outline. Fix 3 (flanking diamond-transom windows, double door/transom/sidelights, basement windows) addressed, diamond form wrong. Fix 4 (semicircular north bay with roof/cornice on outline arc) addressed, bay reads detached/oversized. Fix 5 (flush quoins, unified pale stone) partly addressed: palette unified, quoins still blocky/proud. Fix 6 (Photo 1 viewpoint) partly addressed: front visible, but high oblique emphasises roof over front.

Regression/detail check: front bay rhythm is symmetric and regular (window-portico-window, basement windows aligned), no overlapping/irregular openings; columns, steps and frieze band retained. Silhouette errors: hip-roof bulk, pediment-hip intersection, bay cone, protruding quoins; no invented chimneys/dormers/signage beyond the evidenced frieze lettering ticks. Added detail is evidence-based but diamond/quoins are complexity in the wrong form.

Concrete next fixes if HELD: (1) lower/flatten the hip roof and pediment so entablature/frieze, not roof, caps the front, matching Photo 1 proportions; (2) replace solid diamond polys with rectangular transom frames containing diamond lattice, and make quoins near-flush contrasting cut stone; (3) integrate the north bay (smaller radius/cornice, roof tied into main eave) and verify its position against the outline arc/photo; (4) corroborate the original/addition split in the merged footprint (imagery/latest Overture) and record additions explicitly in the index, then re-render due-east at street level.
