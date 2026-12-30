---
class: hero
---
# 3D models of historic places

## National Register buildings, sculpted by an LLM

<style>
/* Small changes to the slides-builder theme, for the whole deck. */
.reveal .slides > section.present { display: flex !important; }  /* lets the title and quote slides centre */
.reveal pre { font-size: 0.8em; }
.reveal .slide-number { right: auto; left: 16px; }               /* clear of the arrows */
.reveal .map-link { position: absolute; bottom: 10px; left: 50%; transform: translateX(-50%); z-index: 30;
  font: 16px/1.5 sans-serif; color: #2563eb; }
/* Reveal lays slides out at 1280x720 and stretches them to fit the screen, which blurs a map.
   Undo that for the maps, so they are drawn at the screen's own resolution. Small screens still shrink them. */
.reveal .map { --up: max(1, var(--slide-scale)); position: relative; width: 100%; height: 430px; flex: none; }
.reveal .map iframe { position: absolute; top: 0; left: 0; margin: 0; border: 0; max-width: none; max-height: none;
  width: calc(100% * var(--up)); height: calc(100% * var(--up));
  transform: scale(calc(1 / var(--up))); transform-origin: 0 0; }
</style>
<script>
/* A link to the map on every slide. */
document.querySelector('.reveal').insertAdjacentHTML('beforeend',
  '<a class="map-link" href="https://nrhp.yetigeolabs.com/" target="_blank" rel="noopener">nrhp.yetigeolabs.com ↗</a>');
</script>

Note:
The National Register of Historic Places is the official US list of places worth preserving. The goal is a decent 3D model of every building on it.
