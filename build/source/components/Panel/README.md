# Panel

The basic container: a `color-trench` card with a 7% `color-ice` hairline and `radius-2xl` corners.

## When to use

Group one topic on a page: a settings block, a session's details, a list of folders or devices. Panels are the page's work, so they sit on `color-abyss` with a hairline. Key figures sit a level below them, on flat, filled cards (**Stat card**).

## Inside a panel

- Don't nest panels. Separate the header from the content with a 1px `color-ice` 7% rule (10% in light mode).
- A count beside the title is a **Count** badge: `<span class="count ml-1.5">3</span>`.
- **List rows are divided by a 1px hairline**: `divide-y divide-ice/[0.07] light:divide-ice/10` on the list (Sync's folders and devices).
- **Cards inside a panel are filled, not outlined**: `rounded-xl bg-ice/[0.04] p-3`, `light:bg-sea/[0.05]` (registered people, Vision's models and events). A border inside a bordered panel only adds noise.

## Markup

```html
<section class="panel">
  <div class="flex items-center justify-between gap-3 border-b border-ice/[0.07] px-5 py-4 light:border-ice/10">
    <h2 class="panel-title">Devices <span class="count ml-1.5">3</span></h2>
    <button type="button" class="btn btn-secondary btn-sm">Add device</button>
  </div>
  <ul class="divide-y divide-ice/[0.07] light:divide-ice/10">
    <li class="flex items-center gap-3 px-5 py-3">…</li>
    <li class="flex items-center gap-3 px-5 py-3">…</li>
  </ul>
</section>

<!-- A filled card inside a panel -->
<li class="flex items-center gap-3 rounded-xl bg-ice/[0.04] p-3 light:bg-sea/[0.05]">…</li>
```

## The consumer provides

Padding (`p-5`, 20px, is standard; `p-4` in tight side panels), a `.panel-title` heading (16px, 600) and the content. Secondary text inside is `color-ice` at 60–65%.

## Modes

Dark: border only, no shadow. Light: a 10% border and the faint `shadow-panel`.
