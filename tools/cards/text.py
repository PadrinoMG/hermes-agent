from __future__ import annotations

from tools.cards.model import CardView


def card_text(view: CardView) -> str:
    lines = [view.title]
    if view.detail:
        lines.append(f"“{view.detail}”")
    lines += [f"{fact.label}: {fact.value}" for fact in view.facts]
    if view.link:
        lines.append(f"{view.link.label}: {view.link.url}")
    return "\n".join(lines)


def chat_text(view: CardView) -> str | None:
    """:func:`card_text` for a chat the person writes in, where a "yes" would look like an answer. None for a card
    without a page to answer on."""
    return f"{card_text(view)}\nAnswer on that page. A reply here does not allow it." if view.link else None
