# Switch

A compact on/off control for a list of settings: a 32 × 18 track whose knob slides right and turns the track `color-sea` when on. The row's own text names it.

## When to use

Many settings in one list, each taking effect at once, such as the Fleet viewer's **Map layers**. For a single live process with its state written inside (Face detection On/Off, Vision Auto), use **Toggle**, which turns aqua. For a choice that waits for Save, use a checkbox in a form.

## Markup

```html
<div class="flex cursor-pointer items-center gap-3 rounded-lg px-2 py-2 hover:bg-ice/[0.04]">
  <button type="button" role="switch" aria-checked="true" class="switch"
          aria-labelledby="layer-ais" aria-describedby="layer-ais-hint"></button>
  <span class="min-w-0 flex-1 leading-tight">
    <span id="layer-ais" class="block truncate text-sm font-medium">AIS vessels</span>
    <span id="layer-ais-hint" class="mt-0.5 block truncate text-xs text-ice/50">Ship positions, moving along their routes</span>
  </span>
  <span class="shrink-0 font-mono text-xs text-ice/55">640</span>
</div>
```

Group rows under a `.group-label` (11px, uppercase, 0.12em tracking, `color-ice` at 45%). The Map layers panel has six: *Survey*, *Sea & weather*, *Maritime*, *Air & space*, *Hazards* and *Display*.

The hint says what the layer shows, then where its data comes from and how often it updates, after a middle dot: *Surface wind, GFS model · every 3 h*. The count on the right is how many items the layer draws; leave it out for layers that are a field or a display aid (Wind, Grid).

## A key under the row

A layer whose colours carry meaning shows a key under its row while it is on, indented to the row's text with a left rule (`ml-[1.375rem] border-l border-ice/10 pl-3`), and hidden while it is off:

- **A ramp** for a continuous scale: a 6px rounded bar with the scale's colours, and its stops below in 11px mono (*Calm · 15 kn · 30 kn +*).
- **Swatches** for bands: a 10px square per band, each with its words (*1.5–2.5 m*, *2.5–4 m: over ROV launch limit*, *4 m and more*).

```html
<div class="ml-[1.375rem] border-l border-ice/10 py-1 pr-2 pl-3" aria-label="Wind speed key">
  <span class="block h-1.5 rounded-full" style="background:linear-gradient(90deg, rgba(234,242,245,.55), #00CCFF, #F5B544)"></span>
  <span class="mt-1 flex justify-between font-mono text-[11px] text-ice/55"><span>Calm</span><span>15 kn</span><span>30 kn +</span></span>
</div>
```

The key's colours are the ones the layer draws with in the current colour mode, so redraw it when the mode changes.

## The consumer provides

`role="switch"`, `aria-checked` kept in step, the name through `aria-labelledby` (and a hint through `aria-describedby`), and the click handler. Let the whole row toggle the switch, not only the track. Remember the choices if they should outlast the visit, and offer a way back to the defaults (the Map layers panel has **Reset** in its footer, beside a line naming the data sources).

## Look

Off: a 10% `color-ice` track with a 15% border and an 80% `color-ice` knob. On: `color-sea` track and border with a white knob; hover lightens the blue. The knob slides in 150ms (none with reduced motion). Focus shows the 2px Electric Cyan outline.
