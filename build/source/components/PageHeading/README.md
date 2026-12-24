# Page heading

Every page opens the same way: a title, then one sentence on what the page is for, with the page's status and actions on the right.

## When to use

At the top of each page that isn't a full-screen tool: Sync, Faces, and Pilot's *No active session*. The page's one primary action, if it has one, sits here on the right (*Start session*); Sync shows how the site is connected (*Cloud-relayed*). An action that belongs to one panel goes in that panel's header instead: Sync's *Pause all* sits beside *Add folder*.

## Markup

```html
<div class="flex flex-col gap-5 md:flex-row md:items-end md:justify-between">
  <div class="max-w-2xl">
    <h1 class="page-title">Data sync</h1>
    <p class="page-lede">Recordings, survey files and AI results stay in step between every vessel and shore.</p>
  </div>
  <span class="pill pill-warn shrink-0">
    <svg class="size-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/></svg>
    Cloud-relayed
  </span>
</div>
```

## Look

- `.page-title`: 1.75rem semibold at font-stretch 112%, `-0.01em` tracking (`type-page-title`). An empty state's headline (Pilot) is 2rem.
- `.page-lede`: 15px, line height 1.625, `color-ice` 60% (72% by day), at most 42rem wide (`type-body-lg`). It is a step smaller and quieter than a panel title, so the panels lead once the page is read.
