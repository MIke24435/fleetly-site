#!/usr/bin/env python3
"""Apply Task #219 F33-F46 to fleetly-site with exact-anchor assertions.
Each edit: (file, old, new). Old must occur exactly once.
Run from /tmp/fleetly-site-219.
"""
import sys

PRICE_P = '<p>$49 today includes 6 months of Updates &amp; Support. After 6 months, you\'ll be charged $8/month automatically until you cancel. Cancel anytime.</p>'

EDITS = [
    # F33 terms T5
    ("terms/index.html",
     '<p>Your purchase includes 6 months of Fleetly Updates &amp; Support, sent by email from <a href="mailto:updates@fleetlybots.com">updates@fleetlybots.com</a>. After 6 months, you\'ll be charged $8/month automatically until you cancel. Cancel anytime. Fleetly keeps working after 6 months, but it isn\'t updated or supported unless you keep the $8/mo Updates &amp; Support subscription. You keep the template and bot either way.</p>',
     '<p>$49 today includes 6 months of Updates &amp; Support. After 6 months, you\'ll be charged $8/month automatically until you cancel. Cancel anytime. Updates &amp; Support is sent by email from updates@fleetlybots.com. Fleetly keeps working after 6 months, but it isn\'t updated or supported unless you keep the $8/mo Updates &amp; Support subscription. You keep the template and bot either way.</p>'),
    # F34 terms Other services
    ("terms/index.html",
     '<p>Notion, Stripe, and the AI accounts you connect (Grok, Claude, ChatGPT, Muse, Gemini, Home assistant, and Coordinator) are third-party services. Their own terms and prices apply to those accounts. A paid Grok plan, if you use one, is billed by its provider, not by Fleetly. Fleetly does not guarantee that a third-party AI or connector will keep working the same way.</p>',
     '<p>Notion, Stripe, and the AI accounts you connect (Grok, Claude, ChatGPT, and Muse) are third-party services. Their own terms and prices apply to those accounts. Fleetly runs inside Grok Bot, so you need a Grok Bot plan, which you buy from Grok Bot directly; Fleetly doesn\'t sell or bill it. Fleetly does not guarantee that a third-party AI or connector will keep working the same way.</p>'),
    # F43 terms opening line (keep the Last updated stamp in the same line)
    ("terms/index.html",
     'These terms cover the Fleetly Notion Template sold at fleetlybots.com.',
     'These terms cover Fleetly, the Fleetly Grok Bot and the Fleetly Notion Template, sold at fleetlybots.com.'),
    # F44 terms Right to use (replace the two duplicate/resell sentences only)
    ("terms/index.html",
     'You may duplicate the Fleetly Notion Template into your own Notion workspace and use it for yourself. You may not resell the Fleetly Notion Template, share the Fleetly key, or redistribute the Fleetly Notion Template files.',
     'You may set up the Fleetly Grok Bot and duplicate the Fleetly Notion Template into your own accounts for your own use. You may not resell, share or redistribute the bot, the template or your Fleetly key.'),
    # F45 terms Disclaimer opening sentence
    ("terms/index.html",
     'The template and updates are provided as-is.',
     'The bot, the template and updates are provided as-is.'),
    # F35 privacy waitlist/beta collection
    ("privacy/index.html",
     '<p>If you join the waitlist or apply for the beta, we collect your name, email, and the answers you give (through Tally). We use them only to contact you about the Fleetly beta and launch. Ask us anytime to delete them: <a href="mailto:support@fleetlybots.com">support@fleetlybots.com</a>.</p>',
     '<p>If you joined the waitlist or the beta, we have your name, email, and the answers you gave (through Tally). We use them only to contact you about Fleetly. Ask us anytime to delete them: <a href="mailto:support@fleetlybots.com">support@fleetlybots.com</a>.</p>'),
    # F46 privacy meta description (only template-only product reference on the page)
    ("privacy/index.html",
     '<meta name="description" content="Privacy notice for Fleetly, a Notion template.">',
     '<meta name="description" content="Privacy notice for Fleetly, a Grok Bot and a Notion template.">'),
    # F36 beta What beta testers get
    ("beta/index.html",
     '<p>Beta testers get Fleetly free to keep, early access, and 6 months of free updates and direct support, then special beta-tester pricing on updates.</p>',
     '<p>Beta testers use Fleetly during the test, get early access, and get 6 months of Updates &amp; Support. Public launch is Tuesday, December 15. $49 today includes 6 months of Updates &amp; Support. After 6 months, you\'ll be charged $8/month automatically until you cancel. Cancel anytime.</p>'),
    # F42 beta card body
    ("beta/index.html",
     '<p>Each request goes to the AI best suited for it, including free tiers, so your paid usage stretches further.</p>',
     '<p>Each request goes to the AI best suited for it \u2014 Grok, Claude, ChatGPT or Muse. When one hits its limit, work shifts to one with room.</p>'),
    # F37 setup insert price line after intro, before steps list (anchor on old sub text; F40.2 runs after)
    ("setup/index.html",
     '  <p class="sub">Duplicate the Fleetly Notion Template, add your license key, then hand the rest to the Fleetly bot.</p>\n\n  <ol class="steps">',
     '  <p class="sub">Duplicate the Fleetly Notion Template, add your license key, then hand the rest to the Fleetly bot.</p>\n\n  ' + PRICE_P + '\n\n  <ol class="steps">'),
    # F40.1 setup meta description
    ("setup/index.html",
     'How to set up Fleetly: duplicate the Notion template, add your license key, and paste the setup block into Fleetly.',
     'How to set up Fleetly: duplicate the Notion template, add your Fleetly key, and paste the setup block into Fleetly.'),
    # F40.2 setup intro
    ("setup/index.html",
     'Duplicate the Fleetly Notion Template, add your license key, then hand the rest to the Fleetly bot.',
     'Duplicate the Fleetly Notion Template, add your Fleetly key, then hand the rest to the Fleetly bot.'),
    # F40.3a setup step 2 heading
    ("setup/index.html",
     '<strong>2. Paste your license key</strong>',
     '<strong>2. Paste your Fleetly key</strong>'),
    # F40.3b setup step 2 body field name
    ("setup/index.html",
     'paste your key into the <strong>License key</strong> field.',
     'paste your key into the <strong>Fleetly key</strong> field.'),
    # F40.4 setup form-property list
    ("setup/index.html",
     'Owner name, Email, License key, Grok Bot Email Inbox,',
     'Owner name, Email, Fleetly key, Grok Bot Email Inbox,'),
    # F38 onboarding insert price line after intro, before checklist section
    ("onboarding/index.html",
     '  <section class="checklist" aria-label="Onboarding checklist">',
     '  ' + PRICE_P + '\n\n  <section class="checklist" aria-label="Onboarding checklist">'),
    # F39a onboarding delete unused API address comment (leave LICENSE_API_URL = null)
    ("onboarding/index.html",
     "  /* Inline key validation on blur.\n     Optional server-side check: null = format-only for now.\n     When the API ships, set to e.g. 'https://api.fleetlybots.com/v1/license/validate' */\n",
     ""),
    # F39b onboarding delete Task #161 comment (leave autoLowercase function)
    ("onboarding/index.html",
     "  /* Auto-lowercase (Task #161): the email and username fields convert\n     capitals to lowercase as the buyer types, so capitalization alone\n     never errors or blocks submission. The license key is unaffected\n     (it is uppercased separately). */\n",
     ""),
    # F41.1 onboarding Notion connect test phrases
    ("onboarding/index.html",
     'tell me the last 5 characters of the License key. You should see 5 characters that match the end of the License key in your Settings.',
     'tell me the last 5 characters of the Fleetly key. You should see 5 characters that match the end of the Fleetly key in your Settings.'),
    # F41.2a onboarding field heading
    ("onboarding/index.html",
     '<h3 class="basic-group">License key</h3>',
     '<h3 class="basic-group">Fleetly key</h3>'),
    # F41.2b onboarding label
    ("onboarding/index.html",
     '<label for="license">Your Fleetly license key <span class="req">*</span></label>',
     '<label for="license">Your Fleetly key <span class="req">*</span></label>'),
    # F41.3 onboarding generated setup block JS
    ("onboarding/index.html",
     "      'License key: ' + key,",
     "      'Fleetly key: ' + key,"),
]

failed = []
for i, (fname, old, new) in enumerate(EDITS, 1):
    with open(fname, encoding="utf-8") as f:
        text = f.read()
    n = text.count(old)
    if n != 1:
        print(f"EDIT {i} ({fname}): anchor count {n} != 1 — SKIPPED")
        failed.append(i)
        continue
    text = text.replace(old, new)
    with open(fname, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"EDIT {i} ({fname}): applied")

print(f"\n{len(EDITS) - len(failed)}/{len(EDITS)} applied; failed: {failed}")
sys.exit(1 if failed else 0)
