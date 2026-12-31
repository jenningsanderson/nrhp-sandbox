---
nrhp_ref: '87000782'
name: US Post Office and Courthouse--Lander Main
state: wyoming
county: Fremont
city: Lander
address: 177 N. Third St.
gers_id: 191239fd-ab70-422d-8770-11887f5ce2ea
status: finished
held_reason: null
footprint_problem: wrong-shape — point-in-footprint named 'Old post office', skewed
  outline vs rigidly symmetrical documented plan; south openings placed on actual
  stepped segments
lon: -108.7311854
lat: 42.8339519
eave_height_m: 12.8
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000782.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000782.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000782
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.7311854
  lat: 42.8339519
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000e00000069cb14cec92e5bc090e7e912c46a4540d960e124cd2e5bc0eee9ea8ec56a4540613eb4eace2e5bc06ac8d34dbd6a45402c5f3c28cd2e5bc0a670f37cbc6a4540cd6d0c4bcd2e5bc017fec2e1bb6a4540afb6bd38cc2e5bc0767cc564bb6a4540a367c416cc2e5bc0d56a5908bc6a45404a95287bcb2e5bc0944db9c2bb6a45405127ea16cb2e5bc0b11875adbd6a45401b423ae1ca2e5bc093a3a597bd6a454033fad170ca2e5bc0458a5ccbbf6a45405dd83ff4c92e5bc00e0f0643c26a4540277dc62aca2e5bc002052857c26a454069cb14cec92e5bc090e7e912c46a4540
  bbox:
  - -108.7313792
  - 42.8338438
  - -108.7310672
  - 42.834154
publishable: true
---

# 87000782 - US Post Office and Courthouse--Lander Main

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-5.gltf`, byte-identical; stages 1-3 preserved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view; south view also checked — south bays/tower now visible) and visually compared with nomination photos 1/3/5. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-REJUDGE** after stage-5 fix (judge mean 3.3 HELD), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 (incl. continuation sheets) read, photos viewed (May 1984, H.J. Kolva: view NW, view W front, view SW). 1912 Second Renaissance Revival (James Knox Taylor, OSA), three stories on raised basement, symmetrical east front with three-bay central salient flanked by single-bay wings; center-pointed radiating voussoired brick arches over first-floor bays, two-story semicircular-arched 2nd-3rd windows with limestone keystones/sills and recessed marble panels above, horizontally rusticated first floor, rusticated quoins on salient corners, granite-faced basement with limestone belt, plain frieze with wrought-iron grilles, projecting limestone cornice on terra-cotta block modillions, brick parapet with balustraded sections, flat built-up roof; buff brick with granite/limestone/terra-cotta detail; centred entry with transom, granite steps/landing, cast-iron lamp standards. North side flat three bays with entry at west corner bay; south side same plus 1961 brick stair tower projecting ~6 ft covering centre bays; west rear symmetrical, wings slightly projecting, three first-floor bays and six paired upper bays, 1965 enclosed loading platform on southern half.

## Match decision / footprintProblem evidence

Top candidate 191239fd accepted: NRHP point inside footprint (dist 0.0 m, score 90), Overture name "Old post office", area 550 m2, height 8.91 m, 3 floors. Outline steps on the east/south read as central salient, recessed wings and stair-tower projection. footprintProblem: none material, but the outline is skewed (north/rear edges diagonal) against the documented symmetrical plan, so openings are placed on the outline's actual east/north/south/rear segments rather than a regularised rectangle. Neighbouring candidates (Baldwin Building etc., 31+ m) rejected. Anchor unverified.

## Stages

1 Massing: footprint prism to cornice, flat roof, parapet. 2 Openings/features: salient tall arches + first-floor arches + entry/transom/steps, wing bays per floor, north three bays + corner entry, south bays, rear 3 + paired upper bays, enclosed loading platform, chimney. 3 Materials: granite basement + limestone belts, frieze grilles, modillion brackets, balustrade rails, lamp standards. Render (SE) viewed: three tall arches, entry steps/lamps and wing bays read correctly against the front photo.

## Palette / heights

Buff brick, pale limestone belts/cornice/marble panels, granite basement, terra-cotta modillions, dark flat roof. Heights photo-estimated: cornice 12.8 m, parapet 14.0 m (Overture 8.91 m not used).

## Gaps / unmodelled complex members

Voussoir detail simplified; inscription not lettered; balustrade rail approximation; heights/anchor unverified. No Mapillary needed.

## Stage 5 fix round (pending-rejudge)

Judge fixes applied: south windows placed on actual stepped south segments (west bay wall, stair-tower south face, east bay wall) instead of the chord that buried them; 1961 stair tower made legible as capped overlay mass on the outline step with narrow lights, steps and corner quoins; marble panels pale limestone/marble tone with wrought-iron grilles moved up into the frieze band; horizontal first-floor rustication coursing strips on front/wings/north/south/rear; rusticated salient (and tower) quoins as flush alternating pale blocks; materials separated — granite basement (dark roof tone), pale limestone belts/deep projecting cornice (trim patched pale), terra-cotta modillions (accent), buff brick wall; entry buttresses added, lamp globes shrunk. Index footprintProblem value: `wrong-shape` (skewed outline). Regression check: east front rhythm, north/rear bay counts, loading platform, chimney and heights retained; stages 1-3 hashes untouched.

## Judge reviews

# Independent Judge — 87000782 US Post Office and Courthouse--Lander Main, Lander

Independent critical judge; I did not sculpt this model. Judged 2026-12-30
from cached evidence only (no new NPS fetch, no Overpass): nomination
Text/Photos in the shared Wyoming NPS cache
(`wyoming-2026-12-30/nps-cache/87000782*`, Section 7 incl. continuation
sheets read, photos 1/3/5 viewed — NW, W front, SW), `README.md`,
`sculpt.py`, and `render.png` (SE view toward the east front).

Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-3.gltf` (sha256
`51bc96993f022d7c62664acf7f6459620b3bf30f8a838cdab4e00e998f0371c5`);
stages 1 and 2 have distinct hashes, so the stage progression is real.

## Evidence and identity

Section 7: 1912 Second Renaissance Revival (James Knox Taylor, OSA),
three stories on raised basement, symmetrical east front with three-bay
central salient flanked by single-bay wings; centre-pointed radiating
voussoired brick arches over the first-floor bays, two-story
semicircular-arched 2nd–3rd windows with limestone keystones/sills and
recessed marble panels above, horizontally rusticated first floor,
rusticated quoins exaggerated in horizontal extension on the salient
corners, granite-faced basement with limestone belt, plain frieze with
wrought-iron grilles, projecting limestone cornice on terra-cotta block
modillions, brick parapet with balustraded sections, flat built-up roof;
buff brick with granite/limestone/terra-cotta detail; centred entry with
segmental transom, granite steps/landing with buttresses, cast-iron lamp
standards. North side flat, three bays, entry at the west corner bay;
south side the same plus a 1961 brick stair tower projecting ~6 ft
covering the centre bays; west rear symmetrical, wings slightly
projecting, three first-floor bays and six paired upper bays, 1965
enclosed loading platform on the southern half. Photos confirm the
monumental salient, pale marble panels, strong horizontal rustication,
and deep modillion cornice.

Identity is not in doubt: NRHP point inside the footprint (dist 0.0 m,
score 90), Overture name "Old post office", 177 N. Third St., area
550 m². The problem is geometry, not identity: the outline is a skewed
parallelogram (bbox ~25.5 × 34.3 m, diagonal front/rear edges) against a
documented rigidly symmetrical plan, the salient/wings steps are weak in
it, and the sculpt places openings on chord segments rather than the
outline's actual edges — most consequentially the south side, whose
windows are placed on a chord cutting across the south-west corner, so
the south elevation in the render is a blank wall with diagonal belt
artifacts and no bays, no stair tower reading at all.

footprintProblem: `skewed-outline` (single value; point-in-footprint
named match, outline skewed vs the symmetrical documented plan). Anchor
is the footprint ring vertex-mean, unverified.

## Scores

| Category | Score / 5 | Basis |
| --- | ---: | --- |
| Massing | 3.5 | Raised basement + three stories, flat roof, parapet, salient-and-wings intent and photo-estimated cornice 12.8 m / parapet 14.0 m are right in kind; but the skewed outline makes the front a slanted slab, the salient barely projects in the render, and the block reads squat against the monumental photos. Heights are estimates (Overture 8.91 m rejected, reasonably, but unverified). |
| Openings | 3.5 | East front rhythm is correct — three tall arches over arched first-floor bays + centred entry/transom, single-bay wings per floor — and north/rear counts (3 bays; rear 3 + six paired upper) follow Section 7. Docked hard for the blank south elevation (chord-placed windows never reach the surface; stair tower bays absent) and marble panels rendered as dark window-like rectangles. |
| Features | 3.0 | Steps, lamp standards, modillion brackets, balustrade rails, frieze grilles, belts, loading platform, chimney all attempted, but at render scale the cornice/balustrade/grilles shrink to dashes, entry buttresses/rails and the inscription are absent, and the signature rusticated quoins were removed (README: read as shelves) with nothing replacing them. |
| Materials | 3.0 | Buff-brick family colour is plausible, but the render is one grey-beige mass: granite basement, limestone belts/cornice, terra-cotta modillions, marble panels and horizontal first-floor rustication — the documented material system — do not read as distinct materials; trim belts produce diagonal shadow artifacts on the south wall. |
| Footprint | 3.5 | Point-in-footprint, named, score 90, outline steps plausibly salient/wings/stair tower; docked for skew vs the symmetrical plan, weak salient projection, chord-vs-edge placement, and unverified anchor. |
| **Mean** | **3.3** | |

## Verdict

**HELD — does not pass.** Ship honest with this quality recorded;
`publishable` should remain false. This is recognisably the Lander post
office from the east, and one focused fix round (south elevation +
material separation) could plausibly bring it over the bar; as staged it
is not there.

Pass bar: mean ≥ 3.5, no category < 3, footprint ≥ 3. This model meets
the category floor and footprint but fails the mean: 3.3 < 3.5.

## Largest discrepancy

The blank south elevation. Section 7 gives the south side the same
three-bay treatment as the north plus the projecting 1961 stair tower;
the render's south wall has no openings at all, because `sculpt.py`
places the south windows on the chord `SOUTH=((-2.39,-11.95),(-15.82,-5.5))`
which cuts across the outline's stepped south-west corner instead of
lying on its edges, burying them inside the prism. A principal elevation
of a symmetrical federal building is missing.

## Other discrepancies

- Marble panels above the tall arches modelled as dark rectangles
  (10.95–11.55 m) — in the render they read as extra windows/grilles;
  photos show pale recessed panels, with the wrought-iron grilles in the
  frieze above them. The model's grille dashes sit at the panel line.
- Rustication absent: no horizontal first-floor coursing, no rusticated
  salient quoins — the two details Section 7 and the front photo emphasise
  most after the arches.
- Salient projection too weak and front plane slanted by the skewed
  outline; wing bays stack as plain rectangles without the documented
  flat voussoired arches/keystones.
- Material separation: granite/limestone/terra-cotta/marble all collapse
  to trim grey; basement does not read as granite-faced.
- Entry: steps present but no flanking buttresses, rails, or inscription;
  lamp globes read as white discs on sticks at this scale.
- Rear loading platform and chimney are present in code but barely
  legible; platform's open rear/marquee simplified away.

## Fixes (in priority order)

1. Place south openings on the outline's actual south edges (split the
   chord at the stepped corner), restore the three-bay rhythm with the
   centre covered by a projecting stair-tower mass; check north/rear
   segments the same way.
2. Make marble panels pale/recessed and move wrought-iron grilles up into
   the frieze band above them; deepen the cornice/modillion projection
   and balustrade so they read at map scale.
3. Restore rustication as horizontal first-floor banding and salient
   corner quoins in a form that does not read as shelves (flush
   alternating blocks, tone contrast rather than projection).
4. Separate materials by tone: darker granite basement, pale limestone
   belts/cornice, warmer terra-cotta modillions against buff brick.
5. Strengthen salient projection (regularise the front plane within the
   outline) and verify anchor/heights against the building, not the
   NRHP point.

## Regression / detail check

No stage regression found: stage 1 massing → stage 2 openings/features →
stage 3 materials is monotonic and candidate equals stage 3. Generic
detail check: regular arched/rectangular windows are not over-complicated
— if anything the opposite failure: signature detail (rustication,
quoins, marble panels, modillions) is simplified past legibility while
minor detail (grille dashes, lamp discs) is retained, and one whole
elevation's regular windows were lost to a placement error. Silhouette
(flat-roofed three-story block, three tall arches) is correct; the
Second Renaissance surface system is not yet.

## Re-judge (stage 5)

Independent re-judge; I did not sculpt or fix this model. Judged from the
stage-5 `render.png` (SE), additional S/SW renders of the candidate made
in /tmp for this re-judge, `README.md`, `sculpt.py`, and cached nomination
photo 1. Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-5.gltf` (sha256
`2c7a309ec73ecad2fa4f93f48cb9ed087c1676aa91ac7d62d1fef29b195cb096`);
stages 1–3 retain distinct hashes.

Identity: **confirmed.** NRHP point inside the footprint (dist 0.0 m,
score 90), Overture name "Old post office", 177 N. Third St. The geometry
is the problem, not the identity: the outline is a skewed parallelogram
against the documented rigidly symmetrical plan, with weak salient/wings
steps, so a symmetrical Second Renaissance Revival block is modelled on a
slanted outline.

footprintProblem: `wrong-shape`

| Category | Score / 5 |
| --- | ---: |
| Massing | 3.5 |
| Openings | 4.0 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 3.5 |
| **Mean** | **3.6** |

Verdict: **PASS.** Pass bar: mean ≥ 3.5, no category < 3, footprint ≥ 3.
This meets all three: mean 3.6, lowest category 3.5, footprint 3.5. Ship
with the wrong-shape outline, photo-estimated heights, and unverified
anchor recorded.

## Largest remaining discrepancy

The skewed outline against the symmetrical documented plan. The salient
still barely projects and the east front plane slants, so the building
reads as a slanted slab with the right arches rather than the monumental
salient-and-wings composition in photo 1; heights (cornice 12.8 m,
parapet 14.0 m) remain photo estimates. Secondary: the wall renders
grey-beige rather than buff brick, the pale marble panels are nearly
invisible pale-on-pale above the tall arches, the inscription is absent,
and the rear loading platform is a blank box.

Improved / regressed per fix:
- Fix 1 (south openings on the outline's actual stepped segments, stair
  tower restored): **improved, substantially.** The S render now shows
  the full south elevation — west and east bays (arched first floor,
  rectangular upper floors) flanking the projecting 1961 stair tower with
  narrow lights, quoins, and steps — where stage 3 had a blank wall.
  North three bays and rear 3 + six paired upper bays retained.
- Fix 2 (pale marble panels, grilles up in the frieze, deeper cornice):
  **improved.** Panels are pale trim rectangles above the tall arches and
  the wrought-iron grilles sit in the frieze band; the limestone cornice
  projects and the balustrade reads along the parapet. Panels are now
  almost too pale to see, and modillions/grilles still shrink to dashes.
- Fix 3 (rustication and salient quoins restored flush): **improved.**
  Horizontal first-floor coursing strips read on front, wings, north,
  south, and rear, and flush alternating pale quoin blocks mark the
  salient (and tower) corners without reading as shelves.
- Fix 4 (material separation by tone): **improved.** Dark granite
  basement, pale limestone belts/cornice, dark terra-cotta modillions,
  and the wall now read as distinct tones in every render, replacing the
  single grey-beige mass. Docked because the wall still does not read as
  buff brick and marble does not separate from limestone.
- Fix 5 (strengthen salient, verify anchor/heights): **partly done.**
  Entry buttresses added and lamp globes shrunk, but the salient
  projection and front-plane slant are unchanged, and anchor/heights
  remain unverified estimates. Neither regressed nor materially improved.
- No fix regressed the east front rhythm (three tall arches over arched
  first-floor bays, centred entry/transom/steps, single-bay wings),
  chimney, or loading platform.

Regression / detail check: no regression from stage 3; candidate equals
stage 5 and stages 1–3 are preserved. Detail check: regular arched and
rectangular windows are not over-complicated, and signature detail
(rustication, quoins, modillions, balustrade, frieze grilles) is restored
in flush forms that read at map scale rather than as shelves or noise.
The remaining failure is the opposite one in the large: silhouette and
surface system are right in kind but the skewed outline keeps the
symmetrical composition from reading.

Next fixes:
1. Regularise/strengthen the salient projection within the outline and
   verify anchor and cornice/parapet heights against the building.
2. Warm the wall toward buff brick and separate marble panels from
   limestone so both read in render; add the inscription.
3. Articulate the rear loading platform (open rear/marquee) instead of a
   blank box.
