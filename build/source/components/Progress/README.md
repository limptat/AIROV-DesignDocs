# Progress

A 6px bar that fills to show how far something has got: a folder syncing, the overall sync, an upload.

## Markup

```html
<div class="progress" role="progressbar" aria-label="ROV recordings"
     aria-valuemin="0" aria-valuemax="100" aria-valuenow="64">
  <span style="width: 64%"></span>
</div>

<!-- Finished, paused or failed -->
<div class="progress" data-tone="done">…</div>
<div class="progress" data-tone="warn">…</div>
<div class="progress" data-tone="alert">…</div>
```

## Tones

| Tone | Fill | Means |
| --- | --- | --- |
| (none) | `color-electric` (dark), `color-sea` (light) | In progress |
| `done` | `color-aqua` | Complete, up to date |
| `warn` | `color-warn` | Paused or waiting |
| `alert` | `color-alert` | Failed |

## The consumer provides

The width of the inner `span` (0–100%), `aria-valuenow` kept in step, and an accessible name. Put the number or state in text beside the bar too, such as *Syncing · 64%*: the bar alone isn't enough. The fill eases to its new width over 700ms (none with reduced motion).
