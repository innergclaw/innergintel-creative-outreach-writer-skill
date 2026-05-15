---
name: creative-outreach-writer
description: Use when writing personalized outreach for graphic designers, brand designers, Canva designers, flyer designers, website designers, and creative freelancers. Turns local lead lists, lead scores, design needs, business research, or CSV rows into concise Instagram DMs, SMS messages, emails, follow-ups, offer angles, and outreach-ready tables without sounding spammy.
metadata:
  short-description: Write personalized outreach for creative client leads
---

# Creative Outreach Writer

Use this skill after finding or scoring creative leads. The goal is to help designers start conversations that feel specific, useful, and human.

## Best For

- Instagram DM outreach
- SMS outreach
- Email outreach
- Follow-up scripts
- Turning lead scores into pitch angles
- Selling flyers, logos, menus, social graphics, landing pages, booking pages, or brand refreshes

## Workflow

1. Identify the lead context:
   - business name
   - category
   - location
   - lead score
   - design need
   - suggested offer
   - evidence or reason
2. Choose the message channel:
   - Instagram DM
   - SMS
   - email
   - follow-up
   - mixed output
3. Write short, personalized outreach:
   - lead with a real observation
   - mention one specific improvement
   - offer one clear service
   - end with a low-pressure question
4. Keep tone warm, helpful, and simple.
5. If the user provides many leads, produce table or CSV-style output.

## Message Rules

- Do not insult the business or say their design is bad.
- Do not overpromise results.
- Do not write long paragraphs for DMs or SMS.
- Do not sound like a mass marketing blast.
- Use plain language.
- Make the offer easy to say yes to.

## Outreach Formula

```text
Observation + helpful opportunity + simple offer + low-pressure question
```

Example:

```text
Hey, I saw your food posts and the menu items already look strong. I design clean menu/flyer graphics for local restaurants, and I think a sharper weekly promo could make ordering easier. Would you be open to me sending over one quick idea?
```

## Default Output Fields

```text
business_name, lead_score, channel, message, follow_up, offer_angle
```

## CSV Helper

For scored lead CSVs, use:

```bash
python3 skill/creative-outreach-writer/scripts/write_outreach.py input.csv output.csv
```

## Templates

Read `references/templates.md` when the user wants specific message variants, more examples, or tone options.

