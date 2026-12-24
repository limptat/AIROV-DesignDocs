# Dialog

A modal on `color-trench` (`radius-2xl`, `shadow-dialog`, up to 32rem wide) over a dimmed, blurred page.

## When to use

Confirm something that can't be undone ("End this session?"), or a short focused task (Register a face). Not for messages that need no decision (use **Toast**).

## Markup

```html
<dialog class="dialog" aria-labelledby="end-title">
  <form method="dialog" class="p-6">
    <h2 id="end-title" class="text-lg font-semibold">End this session?</h2>
    <p class="mt-2 text-sm leading-relaxed text-ice/65">Your stream stops for everyone watching and this stream key stops working. You can start a new session at any time.</p>
    <div class="mt-6 flex flex-col-reverse gap-3 sm:flex-row sm:justify-end">
      <button value="cancel" class="btn btn-secondary" autofocus>Keep streaming</button>
      <button value="end" class="btn btn-danger">End session</button>
    </div>
  </form>
</dialog>
```

## The consumer provides

Opening it with `showModal()` (set `returnValue = ''` first, so closing it with Escape never repeats the last answer), a question as the title, the consequence in the body, and two buttons: the safe choice first in the code (it gets `autofocus`, and sits on the left on wide screens, at the bottom on phones), the action last. The native `<dialog>` works in every framework; a framework dialog (Radix, Headless UI, Angular CDK) is fine too.

## With fields

In a dialog with fields, make Cancel a plain button that closes the dialog. Enter in a field presses the form's first submit button, so with a submit button for Cancel, Enter would throw away what was typed:

```html
<button type="button" class="btn btn-secondary" onclick="this.closest('dialog').close()">Cancel</button>
<button value="add" class="btn btn-primary">Add folder</button>
```

A field's message goes away as soon as the operator starts to correct it.

## Backdrop

`color-abyss` at 72% with a 4px blur; light mode navy at 32%.
