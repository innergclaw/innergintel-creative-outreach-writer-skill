#!/usr/bin/env python3
import csv
import sys
from pathlib import Path


OUTPUT_FIELDS = [
    "business_name",
    "lead_score",
    "channel",
    "message",
    "follow_up",
    "offer_angle",
]


def value(row, *names):
    lowered = {k.lower().strip(): v for k, v in row.items() if k is not None}
    for name in names:
        result = lowered.get(name)
        if result:
            return result.strip()
    return ""


def observation_for(category, design_need, evidence):
    text = " ".join([category, design_need, evidence]).lower()
    if "menu" in text or "restaurant" in text or "food" in text or "cafe" in text:
        return "your food/menu content already gives people something to pay attention to"
    if "salon" in text or "beauty" in text or "nails" in text or "spa" in text:
        return "your services have a visual side that could be easier for people to book from"
    if "gym" in text or "fitness" in text:
        return "your fitness content could turn into stronger promo graphics for memberships or challenges"
    if "event" in text or "venue" in text:
        return "your events could use clean promo graphics that make the next step obvious"
    if "nonprofit" in text or "church" in text:
        return "your programs could be presented in a cleaner way for supporters and visitors"
    if "social-only" in text:
        return "you are active online, but a simple page could make it easier for people to take action"
    return "there may be a simple way to make your online presence feel cleaner and easier to act on"


def offer_for(category, design_need, suggested_offer):
    text = " ".join([category, design_need, suggested_offer]).lower()
    if "menu" in text or "restaurant" in text or "food" in text or "cafe" in text:
        return "menu and weekly promo graphics"
    if "salon" in text or "beauty" in text or "nails" in text or "spa" in text:
        return "service menu graphics, booking page design, and social templates"
    if "gym" in text or "fitness" in text:
        return "challenge flyers, membership promos, and social templates"
    if "event" in text or "venue" in text:
        return "event flyers, sponsor graphics, and ticket-page visuals"
    if "website" in text or "landing" in text:
        return "a simple landing page and matching promo graphics"
    return suggested_offer or "clean promo graphics and brand visuals"


def follow_up_need(design_need, offer):
    if not design_need:
        return offer
    first_need = design_need.split(";")[0].strip()
    if first_need == "social-only presence":
        return "turning your social traffic into clearer bookings or inquiries"
    if first_need == "website/brand audit":
        return "cleaning up the way your brand shows online"
    if first_need == "website not found during search":
        return "creating a simple page people can visit after finding you"
    return first_need


def write_messages(row):
    business = value(row, "business_name", "business", "name") or "there"
    category = value(row, "category", "type", "business_type")
    lead_score = value(row, "lead_score", "score") or "Warm"
    design_need = value(row, "design_need", "need", "notes")
    suggested_offer = value(row, "suggested_offer", "offer")
    evidence = value(row, "evidence", "reason", "notes")

    observation = observation_for(category, design_need, evidence)
    offer = offer_for(category, design_need, suggested_offer)

    dm = (
        f"Hey {business}, I came across your page and noticed {observation}. "
        f"I design {offer} for local businesses, and I think one cleaner visual update could help people take action faster. "
        "Would you be open to me sending one quick idea?"
    )
    email = (
        f"Subject: Quick design idea for {business}\\n\\n"
        f"Hi {business},\\n\\n"
        f"I came across your business and noticed {observation}. I help local businesses with {offer}, especially when they need visuals that feel cleaner and easier for customers to act on.\\n\\n"
        "I had one quick idea for your brand. Would it be okay if I sent it over?\\n\\n"
        "Best,"
    )
    follow_need = follow_up_need(design_need, offer)
    follow_up = f"Hey {business}, just following up. I had a simple design idea for {follow_need}. No pressure at all. Want me to send it?"

    return [
        {
            "business_name": business,
            "lead_score": lead_score,
            "channel": "Instagram DM",
            "message": dm,
            "follow_up": follow_up,
            "offer_angle": offer,
        },
        {
            "business_name": business,
            "lead_score": lead_score,
            "channel": "Email",
            "message": email,
            "follow_up": follow_up,
            "offer_angle": offer,
        },
    ]


def main():
    if len(sys.argv) != 3:
        print("Usage: write_outreach.py input.csv output.csv", file=sys.stderr)
        return 2

    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])

    with input_path.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle))

    messages = []
    for row in rows:
        score = value(row, "lead_score", "score").lower()
        if score == "skip":
            continue
        messages.extend(write_messages(row))

    with output_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_FIELDS)
        writer.writeheader()
        writer.writerows(messages)

    print(f"Wrote {len(messages)} outreach messages -> {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
