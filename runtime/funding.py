"""Check a proposed raise against ordered cash events in one currency.

Amounts are integer minor units. Source IDs are locators for later human review.
No external calls or assumptions about unavailable cash.
"""
from datetime import date
import re


def reconcile(plan):
    def require(ok, message):
        if not ok:
            raise ValueError(message)

    def money(value):
        require(type(value) is int and value >= 0, "Expected nonnegative integer minor units")
        return value

    def label(value):
        return type(value) is str and value.strip().lower() not in {"", "-", "?", "unknown", "n/a", "tbd"}

    required = {"currency", "opening_available", "reserve", "gross_ask", "events", "basis_source"}
    require(type(plan) is dict and plan.keys() == required, "Supply the complete funding plan")
    require(label(plan["basis_source"]), "Opening cash, reserve and ask need a basis")
    require(type(plan["currency"]) is str and re.fullmatch("[A-Z]{3}", plan["currency"]), "Specify one currency")
    cash, reserve, ask = map(money, (plan["opening_available"], plan["reserve"], plan["gross_ask"]))
    events = plan["events"]
    require(type(events) is list and len(events) > 0, "Supply dated events")
    seen, ledger, previous = set(), [], None
    first_gap = "opening" if cash < reserve else None
    lowest = cash
    totals = dict.fromkeys(("raise", "receipt", "use", "fee"), 0)
    closes = 0
    for e in events:
        require(type(e) is dict and e.keys() == {"id", "date", "order", "kind", "amount", "source", "purpose"},
                "Each row must describe one clearing event")
        require(all(label(e[k]) for k in ("id", "source", "purpose")), "Missing ID, source or purpose")
        identifier = e["id"].strip().casefold()
        require(identifier not in seen, "Duplicate event")
        seen.add(identifier)
        require(type(e["date"]) is str and date.fromisoformat(e["date"]).isoformat() == e["date"], "Use ISO dates")
        require(type(e["order"]) is int and e["order"] > 0, "Specify within-day order")
        key = (e["date"], e["order"])
        require(previous is None or previous < key, "Ambiguous or unordered event")
        previous = key
        kind, amount = e["kind"], money(e["amount"])
        require(type(kind) is str and kind in totals, "Use a separate positive amount and known event type")
        if kind == "raise":
            closes += 1
            require(amount == ask, "Gross proceeds differ from the ask")
        totals[kind] += amount
        cash += amount if kind in {"raise", "receipt"} else -amount
        if cash < reserve and first_gap is None:
            first_gap = e["id"]
        lowest = min(lowest, cash)
        ledger.append(dict(e, closing_available=cash, reserve_headroom=cash-reserve))
    require(closes == 1, "Model one proposed close per scenario")
    return {"currency": plan["currency"], "unit": "minor units", "totals": totals,
            "net_raise": ask-totals["fee"], "closing_available": cash, "surplus_after_reserve": cash-reserve,
            "first_gap": first_gap, "minimum_support": max(0, reserve-lowest), "events": ledger}
