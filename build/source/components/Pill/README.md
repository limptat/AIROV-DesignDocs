# Pill

A status label: one or two words on a 10% tint of the status colour, with a 30% border. `.live-dot` adds a pulsing dot.

## When to use

- **`pill-live`** (`color-aqua`): streaming, connected, healthy. Add a `.live-dot`.
- **`pill-idle`**: nothing happening yet ("Not run yet").
- **`pill-warn`** (`color-warn`): waiting or needs attention ("Waiting").
- **`pill-alert`** (`color-alert`): failed ("Player error").
- **LIVE badge** (`.live-badge`): the only all-caps word in the product, over video: `color-abyss` on `color-alert`, 12px bold, with a dark live dot.

## Markup

```html
<span class="pill pill-live"><span class="live-dot"></span>Live</span>
<span class="pill pill-warn">Waiting</span>

<!-- Over video -->
<span class="inline-flex items-center gap-2 rounded-md bg-alert px-2 py-1 text-xs font-bold tracking-wide text-abyss">
  <span class="live-dot text-abyss"></span>LIVE
</span>
```

## Rules

- A pill always has words; colour is never the only signal.
- The live dot pulses a beacon ring every 2.4s; with reduced motion it stays still.
- In light mode the dot inside `pill-live` is `#00A08E`, brighter than the text (it is a mark, not text).

Contrast: in light mode `pill-live` text on its own tint is 3.97:1, under 4.5:1. That is the source value, kept and flagged; the other pills pass in both modes.
