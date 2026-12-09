import os

# The First $1,000 Playbook — entry text, at most 900 characters.
TEXT = """Day 1: Pick one niche you can reach: independent restaurants with 50+ Google reviews and no owner replies. Offer a $100 starter pack: the AI agent drafts replies to their last 30 reviews in their tone, flags complaints needing action, and delivers a one-page weekly summary. You review every draft; nothing posts without owner approval.

Days 2-3: Contact 100 businesses (walk-ins, Instagram DM, email). Expect ~10 replies and 3-5 calls. Demo with 5 free sample replies made from their public reviews. Close 10 clients x $100 = $1,000. Startup cost: $0-$20 for an AI API / spreadsheet; use free tiers first.

Days 4-7: Deliver each pack in 48 hours, invoice via Stripe/payment link or bank transfer, 50% upfront, 50% on delivery. Realistic target, not a guarantee: if only 5 close, you make $500 and repeat outreach week two."""


def main():
    assert len(TEXT) <= 900, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
