# 00000873 Wick--Seiler House — sculpting candidate (rebuild from scratch)

729 11th Ave., Helena. Candidate only; models-by-gers/index untouched.

## Evidence (index.yaml + old docstring)
- "two-story, stucco-clad brick residence with a low, hipped, shake-shingled roof";
  one-story kitchen south, enclosed shed-roofed rear porch.
- "plain cornice band below the wide boxed eaves. Dentils accent the cornice";
  "primary windows are tall, arched one-over-one and double hung, both paired and singly".
- "square one-story bay with four windows on the north facade and a two-story projection
  of the south half of the east facade"; two hip-roof porches, "solid brick balustrades
  and heavy square wooden support posts", "small pediment with king's post Stick-style
  detailing"; "gray-green with sand and dark green trim"; ten-foot ceilings.
- "two-story section of the south elevation is flat and planar with no windows" (kept blank).
- 1932 garage: clapboard, gable, trifold doors east, contributing (modeled SE).

## Materials
Gray-green stucco (plain texture), sand trim, dark-green accent, dark shake roof;
brick balustrades approximated with roof material (writer limit).

## Anchor / footprint — MISMATCH, unverified
Index GERS 9ea0efbd-3ad6-4412-86c1-479ae23f4e7f is a 9.18x8.62 m garage rectangle at
516 N. Raleigh, 22 m south of the house; anchor (-112.028143, 46.5892668) is marked
verified=False in model-anchors.json. House footprint GERS 1adbf887-387f-498d-a7df-
2631feae4226 (OSM w833401334) is not in the anchor registry / local cache, so this
candidate is rooted on the index anchor with inferred square-plan dimensions
(main 10x10 m). Coordinator must rematch and re-anchor before publishing. Heights:
eave 7.0 / hip top 8.6 from ten-foot ceilings + photo ratio (ML 4.58/4.90 rejected).

## Stages / improvements
1. Massing: main hip block, north bay, east projection, kitchen leg, garage.
2. Openings: arched windows, hip porches, doors, trifold garage doors.
3. Refinement: dentil cornice, brick balustrades, king-post pediments, west chimney.

## Gaps
Dimensions inferred (no house footprint available); kitchen/porch/garage zone split
inferred; stenciled window insets and wrought-iron fence not modeled.
