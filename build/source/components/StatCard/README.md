# Stat card

A page's key figures as filled cards with no shadow, so they sit a level below the panels of work around them: a soft Sea Blue fill by day, flat at night. The label sits above with an icon for what the card measures, and the figure leads.

## When to use

- The two to four figures that sum up a page, under its heading: Sync's device, version, uptime and overall sync.
- Readouts beside the main content: Pilot's uptime, bitrate, resolution and viewers under the live player, a step smaller (`text-2xl`, `max-sm:text-xl`) so the player keeps the lead.
- Not for a list of values in a card (use a `dl` with `.eyebrow-stat` labels), and not for anything you act on.

## Markup

```html
<dl class="stat-strip">
  <div class="stat">
    <dt>
      Uptime
      <svg class="size-[18px]" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"
           stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>
      </svg>
    </dt>
    <dd class="stat-value">1d 3h</dd>
    <dd class="stat-note">Since 14 Dec, 11:09</dd>
  </div>
  <!-- Needs attention: only the figure takes the tone -->
  <div class="stat" data-tone="warn">…</div>
  <!-- Blocks the work: the whole card fills in the tone -->
  <div class="stat" data-tone="alert">…</div>
</dl>
```

## Look

- `.stat-strip`: two columns, four from 1024px, a 12px gap. Change the columns with utilities where the strip is narrower (`lg:grid-cols-2 xl:grid-cols-4`).
- `.stat`: `radius-2xl`, 20px by 16px padding, with no outline and no shadow in either mode. At night a flat `color-ice` 5% fill. By day `color-sea` at 6% (`light:bg-sea/[0.06]`), the same fill as Pilot's *How streaming works* cards.
- The label (`dt`): 13px medium, `color-ice` 60% (70% by day).
- The icon: an 18px Lucide icon inside the `dt`, after the label, for what the card measures. It sits at the top right with no background, quiet: `color-ice` 45% (50% by day) with a thinner 1.75 stroke set by the stylesheet, so it never competes with the figure. In the warn and alert tones it takes the tone. Strokes are never clipped (`overflow: visible`). Sync uses server, tag, clock and refresh-cw; Pilot uses clock, activity, monitor and eye. It is decorative (`aria-hidden="true"`): the label says what the figure is.
- `.stat-value`: 2rem semibold at font-stretch 112%, tabular figures, in the logo colours: `color-electric` at night, `color-signature` by day. It never wraps; a value too long for its card is cut with an ellipsis.
- `.stat-note`: 12px, `color-ice` 55% (72% by day). Colour a good note in its status (`text-aqua`).

## Tones

- `data-tone="warn"`: needs attention. Only the figure turns `color-warn`.
- `data-tone="alert"`: blocks the work. The card fills with `color-alert` 12% (8% by day) and the figure turns `color-alert`.
- Colour is never the only cue: the label and the note say what is wrong.
