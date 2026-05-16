# InnerG Intel Creative Outreach Writer

An installable Codex skill for graphic designers and creative freelancers who need to turn local business leads into personalized outreach.

This is Skill 02 in the InnerG Intel creative sales toolkit. It pairs with Creative Client Finder by taking lead rows, opportunity notes, and design needs, then producing concise DMs, emails, SMS messages, follow-ups, and offer angles.

## What It Writes

- Instagram DM openers
- SMS openers
- Email subject lines and short emails
- Follow-up messages
- Service-specific offers
- Soft pitch scripts for designers
- CSV output with outreach fields

## Use In Codex

Paste this into Codex:

```text
Use Creative Outreach Writer.

Turn these leads into outreach messages for a graphic designer.
Write:
- Instagram DM
- SMS
- short email
- first follow-up

Keep it specific, useful, and not spammy. Reference the design need and suggest one clear next step.

Lead list:
[paste leads here]
```

More examples:

```text
Use Creative Outreach Writer on this lead list. Write Instagram DMs and short emails for each Hot lead.
```

```text
Use Creative Outreach Writer to write a soft follow-up for businesses that did not reply after two days.
```

## Install

```bash
bash scripts/install.sh
```

Or manually:

```bash
mkdir -p ~/.codex/skills
cp -R skill/creative-outreach-writer ~/.codex/skills/
```

## Example Prompt

```text
Use Creative Outreach Writer on this lead list. Write Instagram DMs and short emails for each Hot lead.
```

## CSV Generator

```bash
python3 skill/creative-outreach-writer/scripts/write_outreach.py examples/scored-leads.csv /tmp/outreach.csv
```

Expected input columns:

```text
business_name, category, location, website, socials, phone, email, lead_score, design_need, suggested_offer, evidence, next_action
```

## InnerG Intel Ecosystem

1. Creative Client Finder
2. Creative Outreach Writer
3. Website + Brand Audit Snapshot
4. Offer Builder
5. Follow-Up Tracker
