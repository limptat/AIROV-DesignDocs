# ProfileDropdown

The account button at the right of the app header, and the menu it opens with the operator's name, role and Exit. The button shows an initials avatar, the operator's name and a chevron. The menu sits on `color-hull` with `radius-xl` and `shadow-menu`, and fades and drops 4px into place in 150ms. `role="menu"` is on the part that holds the items: a menu can contain only menu items, and the name and role above them are not.

## Markup

```html
<div class="relative">
  <button type="button" class="user-chip" aria-haspopup="menu" aria-expanded="false" aria-controls="user-menu">
    <span class="grid size-7 place-items-center rounded-full bg-sea text-xs font-semibold text-white" aria-hidden="true">AR</span>
    <span class="hidden max-w-32 truncate text-sm font-medium md:block">Aisha Rahman</span>
    <span class="sr-only md:hidden">Account menu</span>
    <svg class="chevron hidden size-4 text-ice/50 sm:block" …>…</svg>
  </button>
  <div id="user-menu" class="menu absolute top-full right-0 z-50 mt-2 w-64" tabindex="-1" hidden>
    <dl class="grid grid-cols-[auto_minmax(0,1fr)] items-center gap-x-3 gap-y-2 px-4 pt-3.5 pb-3">…</dl>
    <div class="h-px bg-ice/[0.08]" role="separator"></div>
    <div class="p-1.5" role="menu" aria-label="Account">
      <button type="button" role="menuitem" class="menu-item"><svg class="size-4" …>…</svg>Exit</button>
    </div>
  </div>
</div>
```

## The consumer provides

The operator's initials, name and role; `aria-expanded` on the button kept in step with the menu; and keyboard behaviour: arrow keys move between items, Escape and an outside click close the menu and return focus to the button. Any headless menu does this for you: Radix or Headless UI (React), Headless UI (Vue), Angular CDK Menu, or a few lines of plain JavaScript.

## Responsive

The button is the same height as the mode switch (34px). Under 768px only the avatar shows (the name moves into the menu); the chevron hides under 640px. The chevron turns 180° while the menu is open.

## Menu items

`.menu-item`: 14px medium, `color-ice` at 80% (light 85%), a 16px icon first, 6% fill on hover, 8% on keyboard focus. Keep the menu to a handful of items.

## Other dropdowns

The same `.menu` and `.menu-item` classes make AIROV's other dropdowns, such as the Vision workflow type and the Fleet filters. For a choice inside one, use `role="menuitemradio"` (one of several) or `role="menuitemcheckbox"` (any number, as in the Fleet filters) with `aria-checked`, and show the state with a tick that is only visible when checked:

```html
<button type="button" role="menuitemradio" aria-checked="true" class="menu-item">
  <svg class="size-4 shrink-0 text-electric light:text-sea" …>…tick…</svg>
  <span class="truncate">Pipeline inspection</span>
</button>
<button type="button" role="menuitemradio" aria-checked="false" class="menu-item">
  <svg class="invisible size-4 shrink-0 text-electric light:text-sea" …>…tick…</svg>
  <span class="truncate">Seabed survey</span>
</button>
```
