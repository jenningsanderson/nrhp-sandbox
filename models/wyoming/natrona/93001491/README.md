---
nrhp_ref: '93001491'
name: Natrona County High School
state: wyoming
county: Natrona
city: Casper
address: 930 S. Elm St.
gers_id: eae01de5-acca-4d94-8418-1d9d29ad4b06
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; merged complex outline, north additions unmodelled (unverified/partly
  demolished), anchor in additions not historic block
footprint_problem: too-big
lon: -106.3300238
lat: 42.8417196
eave_height_m: 12.1
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001491.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001491.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001491
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; merged complex outline, north additions unmodelled (unverified/partly
    demolished), anchor in additions not historic block
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.3300238
  lat: 42.8417196
  method: footprint outer-ring vertex-mean (sculpt origin, never NRHP polygon centroid)
  verified: false
  footprint_source: overture 2026-12-16.0 (local extract overture-wy-00039.json, found
    by extract scan; not a match-file candidate)
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000001400000006cc8d3317955ac0b1a2ab19be6b4540dca8047a17955ac0e6dbcc32d56b4540e05630e01b955ac0e6dbcc32d56b4540da5141ea1b955ac078a85c97d06b454021297d7c1d955ac078a85c97d06b4540272e6c721d955ac0439bd2b0ce6b45405d4d43f927955ac0cc22b9a1ce6b45406f5c10db27955ac033afd980be6b45402d98f8a328955ac0814c2146be6b45408670ccb227955ac0c4190d2abb6b45408670ccb227955ac03c56dfafb86b45405143650d28955ac096873bcdb86b45406f5c10db27955ac041a50007a36b4540107fa88f1b955ac0e873a4e9a26b4540ec04ea831b955ac00ac84dc3a66b4540e2adf36f17955ac06fd575a8a66b4540e2adf36f17955ac0c5ddc5a0b86b4540ca0c65f217955ac0c5ddc5a0b86b4540be02870618955ac023c621d1ba6b454006cc8d3317955ac0b1a2ab19be6b4540
  bbox:
  - -106.3306198
  - 42.8409081
  - -106.3295288
  - 42.8424454
publishable: false
---

# 93001491 - Natrona County High School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-5.gltf`, byte-identical; stages 1-3 preserved unchanged in `rounds/`). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view) and visually compared with nomination photos 1/3/17/19. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **HELD, stage-5 fix awaiting re-judge**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos 1 (east side), 3 (pool/gymnasium), 5 (rear gym/cafeteria), 17 (tower), 19 (south facade) viewed; stadium/field-house/pool-interior photos also seen and not modelled as separate resources. Collegiate Gothic by Garbutt, Weidner and Sweeney, completed 1927 (pool 1929, gymnasium 1931, both Leon Goodrich; band room 1957; gym/cafeteria 1977); essentially rectangular with open centre courtyard, approx 321x260 ft, three-to-four stories on the facade, two-to-two-and-a-half on sides/rear, red brick with cream terra cotta. South facade five parts: west classroom block (quadruple windows), diaper-pattern stage wall with small gable parapet, auditorium (seven bays, five tall Gothic windows, balustrade with finials, truncated buttresses, cartouches/plaques), four-story entry tower (hexagonal corner turrets, quoins, two-story five-window bay, triple ogee-arched entry with terra-cotta name frieze, crenelated parapet with finials), east classroom block (three quadruple groups). East/west sides ten bays with entry pavilions, grouped windows, belt course, castellated parapet. Web evidence labelled: SAH Archipedia notes a 2014-2018 renovation/addition demolishing some later additions (pool/gym/vocational) while preserving historic architecture; published school coordinates 42.84167, -106.32972 (Wikipedia, searched 2026-12-30).

## Match decision / footprintProblem evidence

Match-file candidates were weak/small (largest 191.7 m2, a shed-sized polygon inside the NRHP campus polygon; the NRHP polygon itself sits north of the building). Scanning the local Overture extract `overture-wy-00039.json` (release 2026-12-16.0) around the campus found a defensible large footprint: eae01de5 (v4, OSM+Microsoft ML, height 12.07 m), 89x170 m complex outline with courtyard holes in its WKB. Its southern block is 82x91 m, matching the documented approx 260x321 ft, and the published school coordinates fall inside that southern block; the outline merges northward with pool/gym/cafeteria/vocational-era additions. Accepted as the school complex footprint; historic perimeter block modelled at the south around an open courtyard; lower rear additions filled the north outline at stage 3 and were **removed at stage 5** (see below). footprintProblem: `too-big` (single value). Anchor is the outer-ring vertex-mean, unverified. Not unmatched — a defensible large footprint exists in the extracts.

## Stages

1 Massing: perimeter wings around open courtyard, lower auditorium, taller tower, lower rear additions (pool/gym east, gym/cafeteria centre-west, far-north strip). 2 Openings/features: south classroom groups, stage entrance, five Gothic auditorium windows, tower triple entry/two-story bay/fourth-floor windows, hexagonal turrets, east/west grouped windows and entry pavilions, pool tall windows over glass-block band, sparse rear windows, chimneys, terrace steps. 3 Materials: cream terra-cotta belt course/parapet coping, castellations, auditorium balustrade/finials/buttresses, diaper panels, stage gable, tower crenellations/finial/quoins/name frieze (unlettered), foundation, brick texture.

## Palette / heights

Red brick (wall), cream terra cotta (trim), dark tar/gravel roofs. Overture complex height 12.07 m used as eave; tower total 16.8 m estimated from photos; auditorium/additions lower as documented/photographed.

## Gaps / unmodelled complex members

Stadium, sports field, field house, vocational building and garage are separate campus resources, not modelled. Courtyard walls/windows simplified (open court, plain inner walls); cartouche/plaque inscriptions and name lettering not modelled; rear additions (pool/gym/cafeteria/far-north) not modelled at stage 5 — extents/heights unverified and partly demolished in the 2014-2018 renovation, recorded here as unmodelled rather than shipped as approximate slabs; render wall colour reads pale in `render_fit.py` (texture-average artifact), glTF wall base colour is red brick.

## Stage 5 fix (judge 2.50 HELD)

All north addition slabs removed (pool/gym east rear, gym/cafeteria centre-west, far-north strip, plus their windows/chimney): their extents/heights were approximate and the 2014–2018 renovation demolished some later additions (SAH note above), so no unverified/demolished mass is shipped. The model is now the documented historic perimeter block and entry tower only, dominant in every view; footprint_problem stays `too-big` for the merged source outline. Also fixed: tower crenellation on all four sides with rear turret finials, narrower turret caps, east/west sides to ten bays of quintuple window units with advanced entry pavilions (proud mass, gothic door, tall window, trim cap), south quadruple classroom groups split into individual units, diaper stage wall rebuilt as a two-brick-tone checker (not near-black panels), buff-brick (trim) courtyard lining with sparse courtyard openings, auditorium cartouche blocks, incised name-frieze ticks (unlettered). Anchor unchanged: merged outer-ring vertex-mean, unverified, north of the historic block — placement of the historic block itself follows the southern block of the outline; the anchor is the sculpt origin by convention, not a verified building centre. Render re-done (SE) and viewed; bbox confirms no mass north of the historic block.

Coordinator note 2026-12-30: stored footprint WKB was truncated (3-ring header, partial holes); replaced with valid single outer-ring WKB (courtyard holes omitted, as sculpted/anchored).

## Judge reviews

# Independent judge — 93001491 Natrona County High School (stage 3)

Independent judge; I did not sculpt this model. Ship-everything applies: HELD below means below the pass bar and needing a fix round, not withheld.

## Evidence viewed

- Nomination Section 7 (cached `93001491.txt`, Section 7 pp. 1–4): Collegiate Gothic, completed 1927 (pool 1929, gymnasium 1931, band room 1957, gym/cafeteria 1977); essentially rectangular with open centre courtyard, approx. 321×260 ft; three-to-four stories on facade, two-to-two-and-a-half on sides/rear; red brick with cream terra cotta, buff brick courtyard walls. South facade five parts: west classroom block (quadruple windows), diaper-pattern stage wall with small gable parapet, auditorium (seven bays, five tall Gothic windows, balustrade with finials, truncated buttresses, cartouches/plaques), four-story entry tower (hexagonal turrets at corners and flanking entry, quoins, two-story five-window bay, triple ogee-arched entry with terra-cotta name frieze, crenelated parapet on all four sides with finial), east classroom block (three quadruple groups). East/west sides ten bays, two entry pavilions each, windows grouped in fives, belt course, castellated parapet. Pool addition NE rear at half height with glass-block first floor; later rear additions obscure original north wall. Stadium/field house/vocational building are separate resources.
- Nomination photos viewed in cache: `93001491-ph-01.png` (east side + pool addition), `93001491-ph-03.png` (pool/gymnasium), `93001491-ph-05.png` (rear gym/cafeteria blank block), `93001491-ph-17.png` (tower: turrets, bay, triple entry, crenellations), `93001491-ph-19.png` (south facade five parts), `93001491-ph-21.png` (side elevation, grouped windows, entry pavilion).
- Model: `render.png`, `README.md`, `sculpt.py` geometry (historic block x −43.6..38.2, y −89.2..2.0; rear additions to y=80; tower 16.8 m, wings 11.6 m), glTF materials (red-brown wall, cream trim).
- Hash check: `candidate.gltf` sha256 `c447f7c8d08a76cd65ea05ea5e740fe26ee500a12845566affc7b34007b535b0` == `rounds/stage-3.gltf` (identical). Verified.

## Identity / footprint check

Identity of the southern block as the historic school is defensible (large footprint found by extract scan, southern block ≈82×91 m vs documented approx. 260×321 ft, published school coordinates inside it), but the shipped footprint is the whole merged complex: an ≈89×170 m outline extending ~78 m north of the historic block through pool/gym/cafeteria/vocational-era additions, modelled as vast lower slabs that dominate the render and dwarf the 1927 block. Their extents/heights are approximate and, per the README's own web note, partly demolished in the 2014–2018 renovation — so a large share of the shipped mass may no longer exist. Anchor is the outer-ring vertex-mean of the merged outline, unverified, and sits in the additions, not the historic block. This merged/provisional placement cannot be passed on the south facade's appearance alone.

footprintProblem: too-big

## Scores

| Category | Score | Basis |
|---|---:|---|
| Massing | 2.5 | Perimeter wings + open courtyard + lower auditorium + taller tower are present, but north addition slabs (~half the plan, up to 9.6 m) overwhelm the historic block; tower reads low/narrow against 11.6 m wings vs photo 17/19 dominance; courtyard is a plain oversized void. |
| Openings | 2.5 | South counts broadly right (5 Gothic auditorium windows, triple tower entry, 5-window bay floors, classroom groups), but side elevations have 8 bays not 10, grouped windows are single dark slabs (not quadruples/quintuples with terra-cotta surrounds), entry pavilions are flat doors not advanced pavilions, courtyard walls blank. |
| Features | 2.5 | Balustrade/finials, buttresses, stage gable, turrets, quoins, name frieze (unlettered) attempted; turrets read as white-capped cylinders, tower crenellation only a south band (Section 7: all four sides), diaper stage wall is near-black accent panels instead of patterned brick, cartouches/plaques absent. |
| Materials | 3.0 | Red brick wall / cream trim / dark roof correct in glTF (render pale is texture artifact); no buff courtyard brick, no diaper brick patterning, additions same palette as historic fabric so eras do not read apart. |
| Footprint | 2.0 | Too-big merged complex; historic block at south is plausible but additions' extent/currency unverified and possibly partly demolished; anchor unverified in the merged outline. |
| **Mean** | **2.50** | |

Verdict: HELD

Pass-bar assessment: pass requires mean ≥3.5, no category <3, footprint ≥3. Mean 2.50, three categories below 3, and footprint 2.0 — fails on every leg. The historic south facade is recognizable in outline, but the shipped object is mostly unverified rear-addition mass.

## Largest remaining discrepancy

Scale/identity of the shipped mass: the model is dominated by ~78 m of blank north addition slabs (pool/gym/cafeteria/far-north strips) whose current existence is contradicted in part by the 2014–2018 demolition note, while the documented 1927 perimeter block and its tower — the actual NRHP resource — are compressed to the southern edge and read secondary in every view.

## Specific fixes

1. Decide the additions question with evidence: verify current (post-2018) rear extents/heights from a dated source; delete demolished mass, and either model surviving additions at verified extent/height in a visually subordinate palette or cut the model to the historic perimeter block and record the remainder as unmodelled. Do not ship approximate slabs as fact.
2. Re-anchor to the historic block's sculpt origin and verify; record anchor method accordingly (not merged-outline vertex-mean).
3. Restore tower dominance: check tower width/height and turret diameter against photos 17/19, crenellate all four tower sides, keep finial; narrow turret caps so they read as hexagonal turrets, not white cylinders.
4. Side elevations to ten bays with advanced entry pavilions; split grouped windows into quadruple (south) / quintuple (sides) units with cream surrounds and mullions; buff brick + sparse openings on courtyard walls.
5. Replace dark diaper panels with patterned-brick treatment (two brick tones), add cartouche/plaque blocks on auditorium end bays, letter or incise the tower name frieze.

## Re-judge (stage 5)

Independent re-judge; I did not sculpt or fix this model. Ship-everything applies: HELD means below the pass bar, not withheld. Evidence: stage-3 judge above (nomination Section 7 + photos 1/3/5/17/19/21), stage-5 README fix note, `render.png` (SE view, viewed, incl. enlarged crop), glTF materials/bbox. Hash check: `candidate.gltf` sha256 `7452a2c19eccaac7eee2c19c41d6f5f5458ce0c8c8ba32e60e05638f665654d5` == `rounds/stage-5.gltf` (byte-identical). Verified.

Identity: the shipped model is now the documented historic perimeter block only — all north pool/gym/cafeteria/far-north addition slabs removed (plan depth 170.8→92.6 m), so no unverified or partly-demolished (2014–2018) mass is shipped. Southern-block placement is supported by the outline's southern block ≈82×91 m vs documented approx. 260×321 ft and published school coordinates inside it; the source outline remains the merged ≈89×170 m complex and the anchor remains its outer-ring vertex-mean, unverified, with the model's local offset preserving the southern position.

footprintProblem: too-big

| Category | Score | Basis |
|---|---:|---|
| Massing | 3.5 | Perimeter wings around open courtyard, lower auditorium, taller entry tower, five-part south facade now dominant in every view. Docked: tower reads broad and squat against the wings rather than the dominant four-story element of photos 17/19; courtyard is a large plain void. |
| Openings | 3.5 | Sides now ten bays of quintuple units with advanced entry pavilions, south quadruple groups split, five Gothic auditorium windows, triple tower entry, sparse courtyard openings. Grouped windows still read as dense black grids with little terra-cotta surround. |
| Features | 3.0 | Tower crenellated on all four sides, cartouche blocks, incised name-frieze ticks; but turrets read as plain cream slabs/cylinders, the diaper stage wall is a stark black-and-white checker rather than patterned brick, and the name frieze is unlettered. |
| Materials | 3.5 | Red brick wall / cream terra cotta in glTF (pale render is the noted texture artifact), buff courtyard lining, two-tone diaper; checker contrast is far stronger than brick diaperwork and courtyard buff reads near-white. |
| Footprint | 3.0 | Historic block only, at the evidenced southern position; source outline still too-big (merged complex) and anchor unverified, so not higher. |
| **Mean** | **3.30** | |

Verdict: HELD

Pass-bar assessment: footprint 3.0 meets its leg and no category is below 3, but mean 3.30 < 3.5 — does not pass. The stage-5 removal of the addition slabs fixed the identity/scale blocker; what remains is model quality (tower/turret read, window-grid density, diaper treatment), not placement evidence.

## Largest remaining discrepancy

The entry tower: in photos 17/19 it is the slender, dominant four-story centrepiece with hexagonal turrets, quoins and a two-story five-window bay; in the model it is a broad, squat block flanked by plain cream turret slabs, so the south facade's focal element reads weakest where the building reads strongest.

Regression check (stage 3 → 5): no regression found. Removing the north slabs (depth 170.8→92.6 m) left the historic block, courtyard, auditorium and tower intact and dominant; ten-bay sides, split window groups, pavilions, four-side crenellation and buff courtyard are additive. Stage-3 fixes 1, 3 (crenellation/caps only), 4 and 5 are partly addressed; tower proportions (fix 3) and anchor verification (fix 2) remain open.
