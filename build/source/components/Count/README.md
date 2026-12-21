# Count

How many things a label stands for, in one filled badge beside it: tabs, panel titles, filter chips and the Layers button.

## When to use

Every count beside a label takes this badge, so counts look the same everywhere: Vision's *Results* and *Log* tabs and node library groups, *Shared folders*, *Devices* and *Registered people*, *Layers*, and a Fleet filter chip with two or more options ticked (*Region* with a badge of 2; with one ticked the chip shows that option's name). Live counts that are a status (*27 live*) are a **Pill**.

## Markup

```html
<button type="button" role="tab" class="tab" aria-selected="true">Log <span class="count">10</span></button>
<h2 class="panel-title">Shared folders <span class="count ml-1.5">5</span></h2>
```

## Look

20px high and at least 20px wide, `radius-full`, 11px semibold tabular figures in Archivo: `color-ice` 75% on a 10% fill (80% on 8% by day). On the selected tab (`aria-selected="true"`) or an active filter chip (`data-active`) it turns `color-electric` 20% with full-strength text at night, and `color-sea` with white text by day.
