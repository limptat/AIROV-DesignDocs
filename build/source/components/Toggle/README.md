# Toggle

An on/off switch with its label inside: a 24px pill whose knob slides across and turns `color-aqua` when on.

## When to use

A setting that takes effect at once: Face detection On/Off, Vision Auto-run. For choices that need a Save, use a checkbox in a form instead.

## Markup

```html
<!-- On / Off label -->
<button type="button" role="switch" aria-checked="false" aria-label="Face detection" class="toggle">
  <span aria-hidden="true" class="toggle-knob"></span>
  <span class="toggle-off" aria-hidden="true">Off</span><span class="toggle-on" aria-hidden="true">On</span>
</button>

<!-- Named setting, explained by a tooltip -->
<button type="button" role="switch" aria-checked="true" aria-label="Auto-run" class="toggle"
        data-tip="Auto-run: run the workflow after each change">
  <span aria-hidden="true" class="toggle-knob"></span>Auto
</button>
```

## The consumer provides

`role="switch"`, `aria-checked`, an accessible name (`aria-label` when the visible label is just On/Off), and the click handler that flips `aria-checked`.

Contrast: in light mode the "On" label (`color-abyss` on `color-aqua`) is 3.99:1, under 4.5:1 for 11px text. That is the source value, kept and flagged; dark mode is 7.4:1.
