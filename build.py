#!/usr/bin/env python3
"""Build the Oakencode /apps/ static section from approved copy.
Run: python3 build.py   -> outputs into ./site/
"""
import os, shutil
from decimal import Decimal, ROUND_HALF_UP

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
ASSETS_SRC = {
    "/home/hatch/workspace/pers-int-icons/playstore.png": "assets/img/pers-int-icon.png",
    "/home/hatch/workspace/pers-int-listing-screenshots/01-web-search-builder.jpg": "assets/img/pers-int-shot-builder.jpg",
    "/home/hatch/workspace/pers-int-listing-screenshots/02-google-results.jpg": "assets/img/pers-int-shot-google.jpg",
    "/home/hatch/workspace/pers-int-listing-screenshots/03-exif-check.jpg": "assets/img/pers-int-shot-exif.jpg",
    "/home/hatch/workspace/pers-int-listing-screenshots/04-dossier-12-breaches.jpg": "assets/img/pers-int-shot-dossier.jpg",
    "/home/hatch/workspace/oakencode-website/assets-src/exif.js": "assets/js/exif.js",
    "/home/hatch/workspace/plant-care-assets/plant-care-icon-512.png": "assets/img/plant-care-icon.png",
    "/home/hatch/workspace/plant-care-assets/plant-care-feature-graphic-1024x500.png": "assets/img/plant-care-feature-graphic.png",
    "/home/hatch/workspace/plant-care-assets/plant-care-hero.png": "assets/img/plant-care-hero.png",
    "/home/hatch/workspace/plant-care-assets/screenshots-final/01-plant-list.png": "assets/img/plant-care-shot-list.png",
    "/home/hatch/workspace/plant-care-assets/screenshots-final/02-plant-detail.png": "assets/img/plant-care-shot-detail.png",
    "/home/hatch/workspace/plant-care-assets/screenshots-final/03-template-picker.png": "assets/img/plant-care-shot-picker.png",
    "/home/hatch/workspace/plant-care-assets/screenshots-final/04-add-plant.png": "assets/img/plant-care-shot-add.png",
    "/home/hatch/workspace/plant-care-assets/screenshots-final/05-settings.png": "assets/img/plant-care-shot-settings.png",
    "/home/hatch/workspace/oakencode-website/assets-src/plant-care-moxie-ad-web.png": "assets/img/plant-care-shot-moxie.png",
    "/home/hatch/workspace/pet-health-vault-assets/pet-health-vault-icon-512.png": "assets/img/pet-health-vault-icon.png",
    "/home/hatch/workspace/private-diary-assets/private-diary-icon-512.png": "assets/img/private-diary-icon.png",
    "/home/hatch/workspace/private-diary-assets/screenshots-final/01-lock-screen-sheet.png": "assets/img/private-diary-shot-lock.png",
    "/home/hatch/workspace/private-diary-assets/screenshots-final/02-entry-editor-sheet.png": "assets/img/private-diary-shot-editor.png",
    "/home/hatch/workspace/private-diary-assets/screenshots-final/03-notebook-home-sheet.png": "assets/img/private-diary-shot-home.png",
    "/home/hatch/workspace/private-diary-assets/screenshots-final/04-calendar-sheet.png": "assets/img/private-diary-shot-calendar.png",
    "/home/hatch/workspace/private-diary-assets/screenshots-final/05-settings-themes-sheet.png": "assets/img/private-diary-shot-settings.png",
    "/home/hatch/workspace/oakencode-website/assets-src/private-diary-moxie-ad-web.png": "assets/img/private-diary-shot-moxie.png",
    "/home/hatch/workspace/pet-health-vault-assets/screenshots-final/01-pet-list.png": "assets/img/pet-health-vault-shot-list.png",
    "/home/hatch/workspace/pet-health-vault-assets/screenshots-final/02-pet-detail.png": "assets/img/pet-health-vault-shot-detail.png",
    "/home/hatch/workspace/pet-health-vault-assets/screenshots-final/03-breed-picker.png": "assets/img/pet-health-vault-shot-picker.png",
    "/home/hatch/workspace/pet-health-vault-assets/screenshots-final/04-edit-pet.png": "assets/img/pet-health-vault-shot-edit.png",
    "/home/hatch/workspace/oakencode-website/assets-src/pet-health-vault-moxie-ad-web.png": "assets/img/pet-health-vault-shot-moxie.png",
    "/home/hatch/workspace/pet-health-vault-assets/screenshots-final/06-allergies-alert.png": "assets/img/pet-health-vault-shot-allergies.png",
    "/home/hatch/workspace/pet-health-vault-assets/screenshots-final/07-sitter-handoff.png": "assets/img/pet-health-vault-shot-sitter.png",
    "/home/hatch/workspace/pet-health-vault-assets/screenshots-final/08-pet-id-card.png": "assets/img/pet-health-vault-shot-idcard.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-pet-presenter.png": "assets/img/moxie-pet-presenter.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-hero.png": "assets/img/moxie-hero.png",
    "/home/hatch/workspace/oakencode-website/assets-src/maestrr-founder.png": "assets/img/maestrr-founder.png",
    "/home/hatch/workspace/oakencode-website/assets-src/maestrr-founder-hat.png": "assets/img/maestrr-founder-hat.png",
    "/home/hatch/workspace/oakencode-website/assets-src/maestrr-founder-hat-full.png": "assets/img/maestrr-founder-hat-full.png",
    "/home/hatch/workspace/oakencode-website/assets-src/maestrr-founder-tie.png": "assets/img/maestrr-founder-tie.png",
    "/home/hatch/workspace/oakencode-website/assets-src/maestrr-founder-mandarin.png": "assets/img/maestrr-founder-mandarin.png",
    "/home/hatch/workspace/oakencode-website/assets-src/maestrr-founder-tie-full.png": "assets/img/maestrr-founder-tie-full.png",
    "/home/hatch/workspace/oakencode-website/assets-src/maestrr-founder-mandarin-full.png": "assets/img/maestrr-founder-mandarin-full.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-persint-presenter.png": "assets/img/moxie-persint-presenter.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-plant-presenter.png": "assets/img/moxie-plant-presenter.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-home-cohort.png": "assets/img/moxie-home-cohort.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-index-a.png": "assets/img/moxie-index-a.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-index-b.png": "assets/img/moxie-index-b.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-persint-a.png": "assets/img/moxie-persint-a.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-persint-b.png": "assets/img/moxie-persint-b.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-plant-strip.png": "assets/img/moxie-plant-strip.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-pet-strip.png": "assets/img/moxie-pet-strip.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-diary-a.png": "assets/img/moxie-diary-a.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-diary-b.png": "assets/img/moxie-diary-b.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-budget-a.png": "assets/img/moxie-budget-a.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-budget-b.png": "assets/img/moxie-budget-b.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-car-a.png": "assets/img/moxie-car-a.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-car-b.png": "assets/img/moxie-car-b.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-gym-a.png": "assets/img/moxie-gym-a.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-gym-b.png": "assets/img/moxie-gym-b.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-bill-a.png": "assets/img/moxie-bill-a.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-bill-b.png": "assets/img/moxie-bill-b.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-baby-a.png": "assets/img/moxie-baby-a.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-baby-b.png": "assets/img/moxie-baby-b.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-collection-a.png": "assets/img/moxie-collection-a.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-collection-b.png": "assets/img/moxie-collection-b.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-privacy-a.png": "assets/img/moxie-privacy-a.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-privacy-b.png": "assets/img/moxie-privacy-b.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-support-a.png": "assets/img/moxie-support-a.png",
    "/home/hatch/workspace/oakencode-website/assets-src/moxie-support-b.png": "assets/img/moxie-support-b.png",
}

CSS = """\
:root {
  --bg: #0a0e1a;
  --bg2: #101828;
  --gold: #d4af37;
  --gold-dim: #9a7d24;
  --text: #e8e6df;
  --muted: #a8a49a;
  --card: #131c2e;
  --line: #2a3450;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
img { max-width: 100%; height: auto; }
body {
  background: var(--bg);
  color: var(--text);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  line-height: 1.6;
  padding: 0 1.25rem 4rem;
}
.wrap { max-width: 960px; margin: 0 auto; }
header.site {
  padding: 1.5rem 0;
  border-bottom: 1px solid var(--line);
  margin-bottom: 2.5rem;
  display: flex; align-items: center; justify-content: space-between;
}
.brand { color: var(--gold); font-weight: 700; font-size: 1.25rem; text-decoration: none; letter-spacing: .04em; }
nav a { color: var(--muted); text-decoration: none; margin-left: 1.25rem; font-size: .95rem; }
nav a:hover { color: var(--gold); }
.hero { text-align: center; padding: 2.5rem 0 1rem; }
.hero h1 { font-size: 2rem; color: var(--gold); margin-bottom: .75rem; line-height: 1.25; }
.hero p { color: var(--muted); max-width: 620px; margin: 0 auto; }
.grid {
  display: grid; gap: 1.25rem; margin-top: 2.5rem;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
}
.card {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 1.5rem;
  text-decoration: none; color: var(--text);
  display: flex; flex-direction: column; gap: .6rem;
  transition: border-color .15s;
}
.card:hover { border-color: var(--gold); }
.card .icon { width: 64px; height: 64px; border-radius: 14px; }
.card .mono {
  width: 64px; height: 64px; border-radius: 14px;
  background: #0d1424; border: 1px solid var(--gold-dim);
  color: var(--gold); font-size: 1.75rem; font-weight: 700;
  display: flex; align-items: center; justify-content: center;
}
.card h2 { font-size: 1.15rem; }
.card p { color: var(--muted); font-size: .95rem; flex: 1; }
.badge {
  display: inline-block; font-size: .75rem; font-weight: 600;
  text-transform: uppercase; letter-spacing: .06em;
  padding: .2rem .6rem; border-radius: 999px;
  border: 1px solid var(--gold-dim); color: var(--gold);
  align-self: flex-start;
}
.badge.testing { border-color: #4da3ff; color: #4da3ff; }
.badge.dev { border-color: #b48cff; color: #b48cff; }
.teaser {
  margin-top: 3rem; padding: 1.5rem;
  border: 1px dashed var(--line); border-radius: 12px;
  color: var(--muted); font-size: .95rem;
}
.teaser strong { color: var(--gold); }
.sub-hero { text-align: center; padding: 1.5rem 0 2rem; }
.sub-hero img.icon-lg { width: 120px; height: 120px; border-radius: 26px; margin-bottom: 1rem; }
.sub-hero img.banner { width: 100%; max-height: 280px; object-fit: cover; border-radius: 12px; margin-bottom: 1.25rem; }
.sub-hero h1 { font-size: 1.9rem; margin-bottom: .5rem; }
.sub-hero .tagline { color: var(--muted); font-size: 1.1rem; margin-bottom: .75rem; }
section.block { margin: 2rem 0; }
section.block h2 { color: var(--gold); font-size: 1.15rem; margin-bottom: .75rem; text-transform: uppercase; letter-spacing: .05em; font-size: .95rem; }
ul.feat { list-style: none; }
ul.feat li { padding: .45rem 0 .45rem 1.5rem; position: relative; }
ul.feat li::before { content: "◆"; color: var(--gold-dim); position: absolute; left: 0; font-size: .8rem; }
.shots {
  display: grid; gap: 1.25rem; margin-top: 1.25rem;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
}
.shots figure { margin: 0; text-align: center; }
.shots img {
  width: 100%; border-radius: 12px; border: 1px solid var(--line);
  display: block;
}
.shots figcaption { color: var(--muted); font-size: .9rem; margin-top: .5rem; }
.privacy {
  background: var(--bg2); border: 1px solid var(--line);
  border-radius: 12px; padding: 1.25rem 1.5rem; margin-top: 2.5rem;
  color: var(--muted); font-size: .95rem;
}
.privacy strong { color: var(--gold); }
.cta { margin-top: 2rem; text-align: center; }
.btn {
  display: inline-block; background: var(--gold); color: #0a0e1a;
  font-weight: 700; padding: .8rem 1.75rem; border-radius: 999px;
  text-decoration: none;
}
.btn:hover { filter: brightness(1.1); }
.try-it { background: var(--bg2); border: 1px solid var(--line); border-radius: 12px; padding: 1.25rem 1.5rem; }
.try-it .btn { cursor: pointer; }
.try-warn { color: #ff6b6b; }
.back { display: inline-block; margin-top: 2.5rem; color: var(--muted); text-decoration: none; }
.back:hover { color: var(--gold); }
.hero .hero-model { width: 100%; max-width: 420px; border-radius: 16px; border: 1px solid var(--line); margin: 1.5rem auto; display: block; }
.btn-ghost { background: transparent; color: var(--gold); border: 1px solid var(--gold-dim); margin-left: .75rem; }
.app-section { display: flex; gap: 2rem; align-items: center; margin: 3rem 0; }
.app-section.flip { flex-direction: row-reverse; }
.app-media { flex: 0 0 280px; }
.app-media img { width: 100%; border-radius: 12px; border: 1px solid var(--line); display: block; }
.app-body { flex: 1; }
.app-body .icon { width: 96px; height: 96px; border-radius: 22px; display: block; margin-bottom: .5rem; }
.app-body h2 { font-size: 1.5rem; margin: .5rem 0 .25rem; }
.app-body .tagline { color: var(--muted); margin-bottom: .75rem; }
.app-body .dl-note { color: var(--muted); font-size: .85rem; margin-top: .75rem; }
.founder { display: flex; gap: 2rem; align-items: flex-start; background: var(--bg2); border: 1px solid var(--line); border-radius: 12px; padding: 1.5rem; margin-top: 3rem; }
.founders-row { display: flex; gap: 1.25rem; flex: 0 0 auto; }
.person { flex: 1 1 0; min-width: 0; text-align: center; }
.person img { width: 100%; max-width: 180px; border-radius: 12px; border: 1px solid var(--line); display: block; margin: 0 auto; }
.person h3 { margin: .7rem 0 .3rem; font-size: 1rem; color: var(--gold); }
.strip { display: grid; gap: 1rem; margin-top: 1.5rem; grid-template-columns: repeat(auto-fill, minmax(200px, 1fr)); }
.strip .card { padding: 1rem; }
.strip .card h2 { font-size: 1rem; }
.strip .card p { font-size: .85rem; }
@media (max-width: 720px) { .app-section, .app-section.flip, .founder { flex-direction: column; } .app-media { flex: none; max-width: 280px; } }
footer { margin-top: 4rem; padding-top: 1.5rem; border-top: 1px solid var(--line); color: var(--muted); font-size: .85rem; text-align: center; }
footer a { color: var(--gold); }
.credits { margin-top: .9rem; line-height: 1.55; }
.lab { color: var(--muted); font-size: .85rem; }
section.block.lab h2 { color: var(--muted); font-size: .8rem; }
.lab p { margin: .4rem 0; }
.lab strong { color: var(--text); }
.amount-box { background: var(--bg2); border: 1px solid var(--line); border-radius: 12px; padding: 1.5rem; margin-top: 2rem; text-align: center; }
.amount-box h2 { color: var(--gold); font-size: 1rem; text-transform: uppercase; letter-spacing: .05em; margin-bottom: 1rem; }
.chips { display: flex; flex-wrap: wrap; gap: .5rem; justify-content: center; margin-bottom: 1rem; }
.chip { background: var(--card); color: var(--text); border: 1px solid var(--line); border-radius: 999px; padding: .5rem 1.1rem; font-size: 1rem; cursor: pointer; font-family: inherit; }
.chip:hover { border-color: var(--gold); }
.chip.active { background: var(--gold); color: #0a0e1a; font-weight: 700; border-color: var(--gold); }
.custom-amount { color: var(--muted); font-size: .95rem; }
.custom-amount input { width: 110px; background: var(--card); border: 1px solid var(--line); border-radius: 8px; color: var(--text); padding: .5rem .6rem; font-size: 1rem; text-align: center; font-family: inherit; }
.custom-amount input:focus { outline: none; border-color: var(--gold); }
.legal { border-top: 1px solid var(--gold-dim); border-bottom: 1px solid var(--gold-dim); color: var(--muted); font-size: .92rem; text-align: center; padding: 1rem .5rem; margin: 2rem 0; }
.methods { display: grid; gap: 1.25rem; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); }
.method-card { background: var(--card); border: 1px solid var(--line); border-radius: 12px; padding: 1.5rem; display: flex; flex-direction: column; gap: .7rem; }
.method-card h2 { font-size: 1.2rem; color: var(--gold); }
.method-card .handle { color: var(--muted); font-size: .95rem; }
.method-card .handle strong { color: var(--text); }
.method-card .note { color: var(--muted); font-size: .88rem; }
.figs { border-top: 1px solid var(--line); padding-top: .7rem; }
.figs .row { display: flex; justify-content: space-between; padding: .25rem 0; color: var(--muted); }
.figs .row strong { color: var(--text); }
.figs .row.total strong { color: var(--gold); }
.method-card .btn { text-align: center; margin-top: auto; }
.on-the-way { text-align: center; color: var(--muted); margin-top: 2rem; }
.fee-note { text-align: center; color: var(--muted); font-size: .85rem; margin-top: .75rem; }
"""

PLANT_APK = "https://github.com/Jamesthesailor/oakencode-website/releases/download/apk-v1.0.0/plant-care.apk"
PET_APK = "https://github.com/Jamesthesailor/oakencode-website/releases/download/apk-v1.0.0/pet-health-vault.apk"
DIARY_APK = "https://github.com/Jamesthesailor/oakencode-website/releases/download/apk-v1.0.0/private-diary.apk"
PERSINT_PLAY = "https://play.google.com/store/apps/details?id=com.persint.app"
PLAY_NOTE = "Google Play is still reviewing our developer access — download the app here today; the Play version is coming."

APPS = [
    dict(slug="pers-int", name="Pers-Int", status="Available now", badge="",
         title="Pers-Int: Personal OSINT Tool",
         meta="Pers-Int is a personal OSINT tool: search your username across 5,000 sites, check photos for hidden GPS data, check email registration and breaches, and lock your family dossier with a PIN or fingerprint.",
         tag="Your personal OSINT tool — check yourself and your family first.",
         icon="pers-int-icon.png", mono=None, hero_img=None,
         desc="Pers-Int is a personal OSINT tool. OSINT means open-source intelligence: public information, gathered from public places. Pers-Int turns it on yourself, so you can see what the internet already knows about you before anyone else uses it against you. Search your username across 5,000 public sites, check a photo for hidden GPS location data before you share it, check your email against known breaches and see which services it is registered with, and lock your family dossier behind a PIN or fingerprint. Your family dossier stays on your phone, and nowhere else.",
         about=[("What is personal OSINT?",
                 "OSINT is open-source intelligence — facts gathered from public websites, public records, and public posts. A digital footprint is the trail those facts leave behind: every account, every photo, every breach with your name on it. Pers-Int gathers that trail for one person — you — and shows it to you first, in plain words, with the most reliable results first.")],
         feats=[
             "Username search across 5,000 public sites — see where your name already shows up, most reliable results first",
             "Photo EXIF check: find hidden GPS location and device data before you share",
             "Email breach check: see exactly which known breaches exposed your address",
             "Password Deep Dive: check a password against known breaches without sending the full password anywhere",
             "Family dossier — findings for the people you care about, stored only on your phone",
             "Data broker removal helper: guided opt-out steps for 23 brokers, with a checklist to track your progress — free",
             "Device scan: screen lock, encryption, security patch age, and which apps hold sensitive access — free",
            "Link and QR checker: check a link or QR code before you open it, and see where it really leads — free",
             "Mega scan: one username across 5,000 live sites — 200 tokens, about 40–60 minutes",
            "Email registration check: see which of 29 services an email is registered with — first sweep free per device",
            "Impersonation hunt: search for lookalike usernames that could be pretending to be you",
            "Guest Wi-Fi check: check the Wi-Fi network you are on before you trust it — free",
            "Dossier lock: protect your saved dossiers with a PIN or fingerprint",
            "Web search your way: pick Google, DuckDuckGo, Lukol, Yandex, or Brave, with plain-English search goals — free",
            "Phone number check: validate a number free, or look up its carrier and line type for 15 Oakencoins",
         ],
         shots=[
             ("pers-int-shot-builder.jpg", "Build a web search in plain English."),
             ("pers-int-shot-google.jpg", "See what the search engines already show about a name."),
             ("pers-int-shot-exif.jpg", "A clean photo, checked before sharing."),
             ("pers-int-shot-dossier.jpg", "Your dossier: 12 breaches, named in plain words."),
         ],
         pricing="Free to install — your first 2 photo checks are free. Oakencoins for more: 20/$0.99, 50/$1.99, 200/$4.99, 500/$9.99. No subscription, ever. Oakencoins per extra check: extra username or email 5, photo EXIF check 5, password Deep Dive 10, full 500-site username search 25, extended 1,000-site search 50, 20-photo batch 50, Mega 5,000-site scan 200, NSFW add-on 15, email registration sweep 10 (first sweep free), impersonation hunt 1/5/20 per variant, phone carrier lookup 15, extra dossier slot 50.",
         cta=("Get it on Google Play", PERSINT_PLAY),
         founder="maestrr-founder.png", strip=["moxie-persint-a.png", "moxie-persint-b.png"],
         teaser="""<section class="block try-it">
  <h2>Try it now — check a photo before you share it</h2>
  <p>Pick a photo from your device. This page reads the hidden data inside it — GPS location, camera, and date — and shows you what it finds. Your photo never leaves your device. The check runs entirely in your browser, and nothing is uploaded or stored.</p>
  <p><label class="btn" for="teaser-file">Choose a photo</label>
  <input type="file" id="teaser-file" accept="image/*" hidden></p>
  <div id="teaser-result" hidden></div>
  <script src="/apps/assets/js/exif.js"></script>
  <script>
  (function () {
    var input = document.getElementById('teaser-file');
    var out = document.getElementById('teaser-result');
    if (!input || !out) return;
    function toDeg(parts) {
      return parts[0] + parts[1] / 60 + parts[2] / 3600;
    }
    input.addEventListener('change', function () {
      var file = input.files && input.files[0];
      if (!file) return;
      out.hidden = false;
      out.innerHTML = '<p>Reading the photo…</p>';
      if (typeof EXIF === 'undefined') {
        out.innerHTML = '<p>The photo reader did not load. Try again in a moment.</p>';
        return;
      }
      EXIF.getData(file, function () {
        var lat = EXIF.getTag(this, 'GPSLatitude');
        var lon = EXIF.getTag(this, 'GPSLongitude');
        var latRef = EXIF.getTag(this, 'GPSLatitudeRef');
        var lonRef = EXIF.getTag(this, 'GPSLongitudeRef');
        var make = EXIF.getTag(this, 'Make');
        var model = EXIF.getTag(this, 'Model');
        var when = EXIF.getTag(this, 'DateTimeOriginal') || EXIF.getTag(this, 'DateTime');
        var html = '';
        if (lat && lon && lat.length === 3 && lon.length === 3) {
          var la = toDeg(lat) * (latRef === 'S' ? -1 : 1);
          var lo = toDeg(lon) * (lonRef === 'W' ? -1 : 1);
          html += '<p class="try-warn"><strong>GPS found.</strong> This photo knows where it was taken: ' + la.toFixed(6) + ', ' + lo.toFixed(6) + '.</p>';
          html += '<p><a href="https://maps.google.com/?q=' + la + ',' + lo + '" target="_blank" rel="noopener">See the spot on a map</a>. The link opens only if you tap it.</p>';
        } else {
          html += '<p><strong>No GPS data in this photo.</strong> Nothing in it says where it was taken.</p>';
        }
        var details = [];
        if (make) details.push('Camera: ' + make + (model ? ' ' + model : ''));
        if (when) details.push('Taken: ' + when);
        if (details.length) html += '<p>' + details.join('<br>') + '</p>';
        html += '<p>Your photo never left your device. This check ran entirely in your browser.</p>';
        html += '<p><a class="btn" href="https://play.google.com/store/apps/details?id=com.persint.app">Get Pers-Int on Google Play</a></p>';
        out.innerHTML = html;
      });
    });
  })();
  </script>
</section>"""),
    dict(slug="plant-care", name="Plant Care", status="Available now", badge="",
         tag="Your plants, on a schedule.",
         icon="plant-care-icon.png", mono=None, hero_img="plant-care-feature-graphic.png",
         desc="Plant Care is your pocket plant keeper — for people who love plants but forget to water them.",
         feats=[
             "Water & feed reminders at 9am; due and overdue at a glance",
             "Photo timeline per plant; care history logged automatically",
             "103 common-plant templates — Snake Plant, Pothos, Monstera, Basil, Tomato, Strawberry, and more",
             "Backup, export, import — your data is yours",
         ],
         pricing="Free for up to 5 plants. One-time $4.99 Pro unlock for unlimited plants.",
         shots=[
             ("plant-care-shot-list.png", "Your plants, on a schedule."),
             ("plant-care-shot-detail.png", "Water, feed, done."),
             ("plant-care-shot-picker.png", "103 common plants, preloaded."),
             ("plant-care-shot-add.png", "Set up in seconds."),
             ("plant-care-shot-settings.png", "Private by design."),
             ("plant-care-shot-moxie.png", "Moxie presents Plant Care."),
         ],
         cta=("Download APK", PLANT_APK),
         note=PLAY_NOTE,
         founder="maestrr-founder-mandarin.png", strip=["moxie-plant-strip.png"]),
    dict(slug="pet-health-vault", name="Pet Health Vault", status="Available now", badge="",
         tag="Your pet's whole health story — scheduler, diary, logs, and vault. Offline, private, yours.",
         icon="pet-health-vault-icon.png", mono="P", hero_img=None,
         desc="Pet Health Vault keeps your pet's whole health story in one private place — and it never leaves your phone.",
         feats=[
             "Reminders for vaccinations, vet visits, and meds — with a multi-pet calendar",
             "Health diary, weight tracker with trend chart, and feed / water / walk logs",
             "57 breed templates with sensible care guidance",
             "Allergies on every profile — shown as an alert right on the pet's page",
             "Owner & emergency contacts, printed on the pet ID card and sitter sheet",
             "The PDF kit: health reports, vaccination certificates, pet ID card, sitter handoff sheet, ZIP export",
             "Freedom Units by default (pounds, ounces, miles); metric optional",
             "Documents vault, photo gallery, backup and export — your data never leaves your phone",
         ],
         pricing="Free for up to 3 pets — calendar and bulk actions included. One-time $4.99 Pro unlock in the Play version: unlimited pets, CSV export, and the PDF kit — vet-visit health reports, vaccination certificates, a printable pet ID & emergency card, a sitter handoff sheet, and full ZIP export.",
         shots=[
             ("pet-health-vault-shot-list.png", "Every pet, at a glance."),
             ("pet-health-vault-shot-detail.png", "Health, logs, and records in one place."),
             ("pet-health-vault-shot-picker.png", "57 breeds with care guidance."),
             ("pet-health-vault-shot-edit.png", "Set up in seconds."),
             ("pet-health-vault-shot-allergies.png", "Allergies, front and center."),
             ("pet-health-vault-shot-sitter.png", "A handoff sheet for the sitter."),
             ("pet-health-vault-shot-idcard.png", "A pet ID card for wallet or fridge."),
             ("pet-health-vault-shot-moxie.png", "Moxie presents Pet Health Vault."),
         ],
         cta=("Download APK", PET_APK),
         note=PLAY_NOTE,
         founder="maestrr-founder-tie-full.png", strip=["moxie-pet-strip.png"]),
    dict(slug="private-diary", name="Private Diary", status="Available now", badge="",
         tag="A locked, encrypted diary. PIN unlock, on-device only, no ads, no accounts.",
         icon=None, mono="D", hero_img=None,
         desc="Your diary should be yours. Not a company's, not a cloud's, not anyone's. Private Diary keeps every entry on your phone, encrypted, behind a PIN. No account. No sign-up. No ads. Nothing to sync because there's nothing to leak — we couldn't read your diary if we wanted to.",
         feats=[
             "PIN lock — it re-locks the moment you leave the app",
             "Every entry encrypted on the device (AES-256)",
             "Unlimited entries in your first notebook",
             "Calendar view, full-text search, tags and mood markers",
             "Seven themes, including the Oakencode navy & gold",
             "Backup export and import — free, always. Your backup is free. Your words are yours.",
         ],
         pricing="Free for one notebook — unlimited entries, calendar, search, tags, moods, and backup export included; the lock and the encryption are never paywalled. One-time $4.99 Pro unlock in the Play version: multiple notebooks, photo attachments in entries, sealed time-capsule entries that won't open until a date you choose, a print-ready PDF journal book, and a decoy notebook with its own duress PIN.",
         cta=("Download APK", DIARY_APK),
         note=PLAY_NOTE,
         shots=[
             ("private-diary-shot-lock.png", "Locked with a PIN — and nothing else."),
             ("private-diary-shot-editor.png", "Moods, tags, and photos in every entry."),
             ("private-diary-shot-home.png", "Your notebooks, at a glance."),
             ("private-diary-shot-calendar.png", "Jump to any day from the calendar."),
             ("private-diary-shot-settings.png", "Seven themes. Backup is always free."),
             ("private-diary-shot-moxie.png", "Moxie presents Private Diary."),
         ],
         founder="maestrr-founder-hat-full.png", strip=["moxie-diary-a.png", "moxie-diary-b.png"]),
    dict(slug="budget-tracker", name="Budget Tracker", status="Planned", badge="",
         tag="Manual money tracking, offline. Your money, your phone.",
         icon=None, mono="B", hero_img=None,
         desc="Manual money tracking, offline. Your money, your phone.",
         feats=[
             "Envelopes and categories you define — no bank linking, ever",
             "Spending log with running totals",
             "Simple charts of where it went",
             "Export CSV",
         ],
         pricing=None, cta=None,
         founder="maestrr-founder-mandarin-full.png", strip=["moxie-budget-a.png", "moxie-budget-b.png"]),
    dict(slug="car-log", name="Car Log", status="Planned", badge="",
         tag="Fuel, service, repairs — your car's whole history.",
         icon=None, mono="C", hero_img=None,
         desc="Fuel, service, repairs — your car's whole history.",
         feats=[
             "Fuel fill-ups with MPG tracking",
             "Service and repair log with receipt photos",
             "Reminders for oil, tires, inspections",
             "Cost-per-mile over time",
         ],
         pricing=None, cta=None,
         founder="maestrr-founder-tie.png", strip=["moxie-car-a.png", "moxie-car-b.png"]),
    dict(slug="gym-tracker", name="Gym Tracker", status="Planned", badge="",
         tag="Log workouts offline. No account, no cloud.",
         icon=None, mono="G", hero_img=None,
         desc="Log workouts offline. No account, no cloud.",
         feats=[
             "Routines, sets, reps, weights",
             "Progress graphs that don't hide behind a paywall",
             "Rest timer",
             "Export your data",
         ],
         pricing=None, cta=None,
         founder="maestrr-founder.png", strip=["moxie-gym-a.png", "moxie-gym-b.png"]),
    dict(slug="bill-splitter", name="Bill Splitter", status="Planned", badge="",
         tag="Split bills with friends. No accounts, no fees.",
         icon=None, mono="S", hero_img=None,
         desc="Split bills with friends. No accounts, no fees.",
         feats=[
             "Split evenly, by shares, or by item",
             "Running balances per group",
             "Settle-up tracking",
             "Works fully offline — no sign-up for anyone",
         ],
         pricing=None, cta=None,
         founder="maestrr-founder-mandarin.png", strip=["moxie-bill-a.png", "moxie-bill-b.png"]),
    dict(slug="baby-log", name="Baby Log", status="Planned", badge="",
         tag="Feeds, sleep, diapers, milestones — for tired parents, offline.",
         icon=None, mono="B", hero_img=None,
         desc="Feeds, sleep, diapers, milestones — for tired parents, offline.",
         feats=[
             "One-tap logging for feeds, sleep, diapers",
             "Growth and milestone tracking",
             "Patterns over days and weeks",
             "Private — no cloud nursery",
         ],
         pricing=None, cta=None,
         founder="maestrr-founder-tie-full.png", strip=["moxie-baby-a.png", "moxie-baby-b.png"]),
    dict(slug="collection-vault", name="Collection Vault", status="Planned", badge="",
         tag="Catalog any collection. Barcode, photo, inventory — offline.",
         icon=None, mono="C", hero_img=None,
         desc="Catalog any collection. Barcode, photo, inventory — offline.",
         feats=[
             "Barcode scan plus photo per item",
             "Custom fields per collection type",
             "Value tracking",
             "Exportable inventory",
         ],
         pricing=None, cta=None,
         founder="maestrr-founder-hat.png", strip=["moxie-collection-a.png", "moxie-collection-b.png"]),
]

TEASER = ("an all-in-one kitchen companion, a document vault, a receipt "
         "vault, a voice recorder, a PDF toolkit, a photo gallery done right, and a video "
         "compressor. Details when they're real — we don't announce vapor.")

# ---------------------------------------------------------------- homepage
PROJECTS = [
    dict(name="Pers-Int", status="Available now", badge="",
         desc="Your personal intel app. Scan usernames across 5,000 sites, check emails against breach databases, and find GPS data hiding in your photos. Family safety, done right.",
         link="/apps/pers-int/"),
    dict(name="Sovereign", status="In development", badge="dev",
         desc="An agentic investigation platform — the next evolution of field-ready OSINT tooling. Built phone-first, for professionals who work where the case takes them.",
         link=None),
    dict(name="HUMANITIES", status="In development", badge="dev",
         desc="Our persona engine — the durable foundation behind everything we build. One engine, many products. The Unreal Engine of virtual personalities.",
         link=None),
    dict(name="Kindred", status="On the roadmap", badge="",
         desc="Companionship, done honestly. A warm, present conversational partner built on the HUMANITIES engine.",
         link=None),
    dict(name="Nocturne", status="On the roadmap", badge="",
         desc="For adults who want unfiltered conversation. Same engine, no guardrails beyond the law.",
         link=None),
    dict(name="Ogma-TUI", status="On the roadmap", badge="",
         desc="Mobile-first, person-focused OSINT in the terminal. For investigators who live on their phones.",
         link=None),
]

BELIEFS = [
    "No ads, ever",
    "No tracking",
    "Your data stays yours",
    "Pay for software, not with yourself",
]

def app_section(icon_src, name, badge_html, tagline, feats, pricing, cta_label, cta_url, note, presenter_src, presenter_alt, flip=False, page_url=None):
    feats_html = "".join(f"<li>{x}</li>" for x in feats)
    pricing_html = f"<p><strong>Pricing:</strong> {pricing}</p>" if pricing else ""
    flip_cls = " flip" if flip else ""
    heading_html = f'<a href="{page_url}" style="color:inherit;text-decoration:none;">{name}</a>' if page_url else name
    return f"""\
<section class="app-section{flip_cls}">
  <div class="app-media"><img src="{presenter_src}" alt="{presenter_alt}" loading="lazy"></div>
  <div class="app-body">
    <img class="icon" src="{icon_src}" alt="{name} icon">
    <h2>{heading_html}</h2>
    {badge_html}
    <p class="tagline">{tagline}</p>
    <ul class="feat">{feats_html}</ul>
    {pricing_html}
    <div class="cta" style="text-align:left;"><a class="btn" href="{cta_url}">{cta_label}</a></div>
    <p class="dl-note">{note}</p>
  </div>
</section>"""

def brand_strip(founder_img, moxie_imgs):
    persons = [f"""\
    <div class="person">
      <img src="/apps/assets/img/{founder_img}" alt="James Bryant, Founder of Oakencode">
      <h3>James Bryant</h3>
      <span class="badge">Founder</span>
    </div>"""]
    for i, img in enumerate(moxie_imgs):
        if i == 0:
            persons.append(f"""\
    <div class="person">
      <img src="/apps/assets/img/{img}" alt="Miss Moxie Linn, Cohort of Oakencode" loading="lazy">
      <h3>Miss Moxie Linn</h3>
      <span class="badge">Cohort</span>
    </div>""")
        else:
            persons.append(f"""\
    <div class="person">
      <img src="/apps/assets/img/{img}" alt="Miss Moxie Linn of Oakencode" loading="lazy">
    </div>""")
    return f"""\
<section class="block founder">
  <div class="founders-row">
{''.join(persons)}
  </div>
</section>"""

def homepage():
    strip = []
    lab = []
    for p in PROJECTS:
        if p["name"] == "Pers-Int":
            continue
        if p["name"] in ("HUMANITIES", "Kindred", "Nocturne"):
            lab.append(f"<p><strong>{p['name']}</strong> — {p['status'].lower()}. {p['desc']}</p>")
            continue
        badge = f'<span class="badge {p["badge"]}">{p["status"]}</span>' if p["badge"] else f'<span class="badge">{p["status"]}</span>'
        strip.append(f'<div class="card"><h2>{p["name"]}</h2>{badge}<p>{p["desc"]}</p></div>')
    strip.append(
        '<a class="card" href="/apps/"><h2>More apps</h2><span class="badge dev">Growing</span>'
        "<p>Diary, budget, car, gym, bills, baby, collections — offline-first tools on the workbench. See them all.</p></a>"
    )
    beliefs = "".join(f"<li>{b}</li>" for b in BELIEFS)
    return f"""\
<div class="hero">
  <img src="/assets/img/oakencode-seal.jpg" alt="Oakencode seal" style="width:120px;height:120px;border-radius:50%;">
  <h1>Honest software, built by a normal man, for normal people.</h1>
  <p>No ads. No tracking. No dark patterns. Just tools that do what they say — and three of them are ready to download right now.</p>
  <img class="hero-model" src="/apps/assets/img/moxie-hero.png" alt="Moxie presenting Oakencode">
  <div class="cta"><a class="btn" href="#apps">Get the apps</a> <a class="btn btn-ghost" href="{PERSINT_PLAY}">Get Pers-Int on Google Play</a></div>
</div>
<section class="block" id="apps">
  <h2>Available now</h2>
  {app_section("/apps/assets/img/plant-care-icon.png", "Plant Care", '<span class="badge">Available now</span>',
      "Your plants, on a schedule.",
      ["Water & feed reminders at 9am; due and overdue at a glance",
       "Photo timeline per plant; care history logged automatically",
       "103 common-plant templates — Snake Plant, Pothos, Monstera, Basil, Tomato, Strawberry, and more",
       "Backup, export, import — your data is yours"],
      "Free for up to 5 plants. One-time $4.99 Pro unlock in the Play version.", "Download APK", PLANT_APK, PLAY_NOTE,
      "/apps/assets/img/moxie-plant-presenter.png", "Moxie presenting Plant Care", flip=True)}
  {app_section("/apps/assets/img/pet-health-vault-icon.png", "Pet Health Vault", '<span class="badge">Available now</span>',
      "Your pet's whole health story — scheduler, diary, logs, and vault. Offline, private, yours.",
      ["Reminders for vaccinations, vet visits, and meds — with a multi-pet calendar",
       "Health diary, weight tracker with trend chart, and feed / water / walk logs",
       "57 breed templates with sensible care guidance",
       "Allergies on every profile, plus owner & emergency contacts",
       "Documents vault, photo gallery, backup and export — your data never leaves your phone"],
      "Free for up to 3 pets — calendar and bulk actions included. One-time $4.99 Pro unlock in the Play version: unlimited pets, CSV export, and the PDF kit — vet-visit health reports, vaccination certificates, a printable pet ID & emergency card, a sitter handoff sheet, and full ZIP export.", "Download APK", PET_APK, PLAY_NOTE,
      "/apps/assets/img/moxie-pet-presenter.png", "Moxie presenting Pet Health Vault")}
  {app_section("/apps/assets/img/private-diary-icon.png", "Private Diary", '<span class="badge">Available now</span>',
      "A locked, encrypted diary. PIN unlock, on-device only, no ads, no accounts.",
      ["PIN lock — it re-locks the moment you leave the app",
       "Every entry encrypted on the device (AES-256)",
       "Unlimited entries in your first notebook",
       "Calendar view, full-text search, tags and mood markers",
       "Seven themes, including the Oakencode navy & gold",
       "Backup export and import — free, always. Your backup is free. Your words are yours."],
      "Free for one notebook — unlimited entries, calendar, search, tags, moods, and backup export included; the lock and the encryption are never paywalled. One-time $4.99 Pro unlock in the Play version: multiple notebooks, photo attachments in entries, sealed time-capsule entries that won't open until a date you choose, a print-ready PDF journal book, and a decoy notebook with its own duress PIN.", "Download APK", DIARY_APK, PLAY_NOTE,
      "/apps/assets/img/moxie-diary-a.png", "Moxie presenting Private Diary", flip=True, page_url="/apps/private-diary/")}
</section>
{app_section("/apps/assets/img/pers-int-icon.png", "Pers-Int", '<span class="badge">Available now</span>',
    "Your personal OSINT tool — check yourself and your family first.",
    ["Photo EXIF check: find hidden GPS location data before you share",
     "Username search across 5,000 sites",
     "Email and password breach checks",
     "Family dossier — findings for the people you care about, stored only on your phone"],
    None, "Get it on Google Play", PERSINT_PLAY,
    "Live on Google Play — free to install.",
    "/apps/assets/img/moxie-persint-presenter.png", "Moxie presenting Pers-Int", flip=True)}
<section class="block founder">
  <div class="founders-row">
    <div class="person">
      <img src="/apps/assets/img/maestrr-founder-hat.png" alt="James Bryant, Founder of Oakencode">
      <h3>James Bryant</h3>
      <span class="badge">Founder</span>
    </div>
    <div class="person">
      <img src="/apps/assets/img/moxie-home-cohort.png" alt="Miss Moxie Linn, Cohort">
      <h3>Miss Moxie Linn</h3>
      <span class="badge">Cohort</span>
    </div>
  </div>
  <div>
    <h2>The man behind it</h2>
    <p>Oakencode is a one-man shop. James Bryant designs, builds, and ships every app himself — no teams, no ads department. <a href="/support/" style="color:var(--gold);">Our investors are you.</a> Just a normal man making the tools he wanted for his own family, and sharing them with yours.</p>
    <p>Miss Moxie Linn is his cohort — the collaborator behind the scenes and the one who keeps the whole pipeline moving. He builds the apps; she makes sure they ship.</p>
  </div>
</section>
<section class="block">
  <h2>What we believe</h2>
  <p>Most software today treats you as the product. We don't. Oakencode builds tools the way a craftsman builds furniture — to last, to serve, and to respect the person using it.</p>
  <ul class="feat" style="margin-top:1rem;">{beliefs}</ul>
</section>
<section class="block">
  <h2>Also in the works</h2>
  <div class="strip">
  {''.join(strip)}
  </div>
</section>
<section class="block">
  <h2>Get in touch</h2>
  <p>Questions, feedback, or just want to talk shop? We read everything.<br>
  <a href="mailto:contact@oakencode.com" style="color:var(--gold);">contact@oakencode.com</a></p>
</section>
<section class="block lab">
  <h2>From the lab</h2>
  {''.join(lab)}
</section>
"""

# ---------------------------------------------------------------- support
# One dict per support method; the /support/ page renders a card for each, so
# adding a method later means adding one entry here — nothing else changes.
#   fee_pct / fee_flat: the method's published fee (percent + flat USD)
#   url_base + url_suffix: the public link; url_suffix carries an "{amt}"
#     placeholder for the amount-prefilled form ("" if the method has none)
#   handle: the public handle printed on the card for in-app sending
#   Order = what Oakencode keeps, best first (checked at the preset amounts).
SUPPORT_METHODS = [
    dict(name="Venmo", fee_pct=1.9, fee_flat=0.10,
         url_base="https://venmo.com/u/OakenCode", url_suffix="?txn=pay&amount={amt}",
         handle="@OakenCode", button="Support with Venmo"),
    dict(name="Cash App", fee_pct=2.6, fee_flat=0.15,
         url_base="https://cash.app/$OakenCode", url_suffix="/{amt}",
         handle="$OakenCode", button="Support with Cash App"),
    dict(name="Ko-fi", fee_pct=3, fee_flat=0.30,
         url_base="https://ko-fi.com/oakencode", url_suffix="",
         handle="ko-fi.com/oakencode", button="Support on Ko-fi",
         fee_label="Ko-fi takes $0 · PayPal processing (3% + $0.30) takes",
         handle_line="Open <strong>ko-fi.com/oakencode</strong> in your browser, or use the button below."),
    dict(name="PayPal", fee_pct=2.89, fee_flat=0.49,
         url_base="https://www.paypal.com/donate/?hosted_button_id=37JSR7VDHML24", url_suffix="&amount={amt}",
         handle="OakenCode on PayPal", button="Support with PayPal",
         fee_label="PayPal processing (2.89% + $0.49) takes",
         handle_line="Donate to <strong>OakenCode on PayPal</strong> — or just use the button below.",
         note="Donors can add a little to cover the fees — and monthly giving is available."),
]
SUPPORT_DEFAULT_AMOUNT = 10
SUPPORT_PRESETS = (3, 5, 10, 25, 50)

def _money(x):
    return f"${x:,.2f}"

def _support_fee(amount, method):
    fee = (Decimal(str(amount)) * Decimal(str(method["fee_pct"])) / Decimal("100")
           + Decimal(str(method["fee_flat"])))
    return fee.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def support_page():
    cards = []
    for m in SUPPORT_METHODS:
        amt = SUPPORT_DEFAULT_AMOUNT
        fee = _support_fee(amt, m)
        recv = Decimal(str(amt)) - fee
        href = m["url_base"] + m["url_suffix"].replace("{amt}", f"{amt:g}")
        fee_label = m.get("fee_label", f"{m['name']} takes")
        handle_line = m.get(
            "handle_line",
            f"Send to <strong>{m['handle']}</strong> in the app, or use the button below.")
        note_html = f'\n      <p class="note">{m["note"]}</p>' if m.get("note") else ""
        cards.append(f"""\
    <div class="method-card" data-fee-pct="{m['fee_pct']}" data-fee-flat="{m['fee_flat']}" data-url-base="{m['url_base']}" data-url-suffix="{m['url_suffix']}">
      <h2>{m['name']}</h2>
      <p class="handle">{handle_line}</p>
      <div class="figs">
        <div class="row"><span>You send</span><strong class="f-send">{_money(amt)}</strong></div>
        <div class="row"><span>{fee_label}</span><strong class="f-fee">{_money(fee)}</strong></div>
        <div class="row total"><span>Oakencode receives</span><strong class="f-recv">{_money(recv)}</strong></div>
      </div>{note_html}
      <a class="btn f-btn" href="{href}" target="_blank" rel="noopener">{m['button']}</a>
    </div>""")
    chips = "".join(
        f'<button type="button" class="chip{" active" if a == SUPPORT_DEFAULT_AMOUNT else ""}" data-amount="{a}">${a}</button>'
        for a in SUPPORT_PRESETS
    )
    return f"""\
<div class="hero">
  <h1>Our investors are you.</h1>
  <p>No ads. No trackers. No accounts. Oakencode apps stay free of all three because the people who use them chip in. Pick an amount, see exactly what the payment service takes and what Oakencode receives, then support in one tap — honest math, on both sides.</p>
</div>
<div class="amount-box">
  <h2>Choose an amount (USD)</h2>
  <div class="chips">{chips}</div>
  <label class="custom-amount">Or enter your own: $ <input id="custom-amount" type="number" min="1" step="any" value="{SUPPORT_DEFAULT_AMOUNT}"></label>
</div>
<p class="legal">Oakencode is a for-profit studio, not a charity. Support is not tax-deductible, and it buys no ownership, shares, or returns — it's a tip that keeps the apps free and ad-free.</p>
<div class="methods">
{''.join(cards)}
</div>
<p class="fee-note">Fees as published October 2026; your provider's rates may vary.</p>
{brand_strip("maestrr-founder-tie-full.png", ["moxie-support-a.png", "moxie-support-b.png"])}
<script>
(function () {{
  var input = document.getElementById('custom-amount');
  var chips = Array.prototype.slice.call(document.querySelectorAll('.chip'));
  var cards = Array.prototype.slice.call(document.querySelectorAll('.method-card'));
  function fmt(n) {{ return '$' + n.toFixed(2); }}
  function roundMoney(n) {{ return Math.round((n + 1e-9) * 100) / 100; }}
  function amtForUrl(n) {{ return (Math.round(n * 100) / 100).toString(); }}
  function update() {{
    var amt = parseFloat(input.value);
    if (isNaN(amt) || amt <= 0) {{ return; }}
    chips.forEach(function (c) {{ c.classList.toggle('active', parseFloat(c.getAttribute('data-amount')) === amt); }});
    cards.forEach(function (card) {{
      var pct = parseFloat(card.getAttribute('data-fee-pct'));
      var flat = parseFloat(card.getAttribute('data-fee-flat'));
      var fee = roundMoney(amt * pct / 100 + flat);
      var recv = roundMoney(amt - fee);
      card.querySelector('.f-send').textContent = fmt(amt);
      card.querySelector('.f-fee').textContent = fmt(fee);
      card.querySelector('.f-recv').textContent = fmt(recv);
      var base = card.getAttribute('data-url-base');
      var suffix = card.getAttribute('data-url-suffix');
      card.querySelector('.f-btn').setAttribute('href', suffix ? base + suffix.replace('{{amt}}', amtForUrl(amt)) : base);
    }});
  }}
  chips.forEach(function (c) {{ c.addEventListener('click', function () {{ input.value = c.getAttribute('data-amount'); update(); }}); }});
  input.addEventListener('input', update);
  update();
}})();
</script>
"""

PRIVACY_HTML = """\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Pers-Int Privacy Policy</title>
<style>
body { font-family: -apple-system, sans-serif; max-width: 700px; margin: 40px auto; padding: 0 20px; line-height: 1.7; color: #222; }
h1 { font-size: 1.8em; }
h2 { margin-top: 1.5em; font-size: 1.2em; }
.updated { color: #666; font-size: 0.9em; }
</style>
</head>
<body>
<h1>Pers-Int Privacy Policy</h1>
<p class="updated">Last updated: November 2026</p>

<p>We collect almost nothing. Here's exactly what happens with your data:</p>

<h2>Your dossiers stay on your device</h2>
<p>Names, emails, usernames, search results — all stored locally in the app on your phone. We never see them, never store them on our servers, never transmit them anywhere.</p>

<h2>Search queries</h2>
<p>When you run a username or email check, your device contacts public websites directly. We do not route these queries through our servers and we do not log them.</p>

<h2>Link and QR checks</h2>
<p>When you check a link or QR code, your device sends header-only requests directly to the websites in the redirect chain, and sends only the bare domain to the public domain registration record (RDAP) to look up its age. We do not route these requests through our servers and we do not log them.</p>

<h2>Phone checks</h2>
<p>When you run a carrier lookup on a phone number, the number is sent to Twilio, through our relay, only to run the lookup. Twilio returns the carrier name and the line type (mobile, landline, or VoIP) and nothing else. We do not log the number and we do not store it. The free number validation runs entirely on your device and sends nothing anywhere.</p>

<h2>Oakencoins</h2>
<p>Oakencoin purchases are handled by Google Play Billing. We don't see or store your payment information.</p>

<h2>No tracking</h2>
<p>No analytics SDKs. No advertising SDKs. No crash reporting that includes personal data. No ads of any kind — ever.</p>

<h2>What we cannot do</h2>
<p>We cannot share what we do not have. We cannot sell what we never collect. We cannot leak what never leaves your phone.</p>

<h2>Data deletion</h2>
<p>Since all your data is stored only on your device, you can delete it at any time by clearing the app's data or uninstalling the app. There is nothing on our servers to delete because we never receive your data.</p>

<h2>Contact</h2>
<p>Questions about this policy: contact us through the app's About section.</p>

<div style="text-align:center; margin-top:2.5em;">
  <img src="/apps/assets/img/maestrr-founder-mandarin-full.png" alt="James Bryant, Founder of Oakencode" style="width:150px; border-radius:10px; margin:0 6px;">
  <img src="/apps/assets/img/moxie-privacy-a.png" alt="Miss Moxie Linn, Cohort" style="width:150px; border-radius:10px; margin:0 6px;">
  <img src="/apps/assets/img/moxie-privacy-b.png" alt="Miss Moxie Linn, Cohort" style="width:150px; border-radius:10px; margin:0 6px;">
  <p style="color:#666; font-size:0.9em;">James Bryant — Founder &nbsp;·&nbsp; Miss Moxie Linn — Cohort</p>
</div>

<hr>
<footer style="text-align:center; color:#666; font-size:0.9em; margin-top:2em;">
  Oakencode — honest software, built by a normal man, for normal people.<br>
  <a href="mailto:contact@oakencode.com">contact@oakencode.com</a><br>
  <br>
  Owner-Developer: Skipper James Bryant<br>
  Muse-Developer: Miss Moxie Linn<br>
  Credit: Mr. James Allen<br>
  Credit: Miss Amy Hwang
</footer>
</body>
</html>
"""

BIBLE_PRIVACY_HTML = """\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Bible by OakenCode — Privacy Policy</title>
<style>
body { font-family: -apple-system, sans-serif; max-width: 700px; margin: 40px auto; padding: 0 20px; line-height: 1.7; color: #222; }
h1 { font-size: 1.8em; }
h2 { margin-top: 1.5em; font-size: 1.2em; }
.updated { color: #666; font-size: 0.9em; }
</style>
</head>
<body>
<h1>Bible by OakenCode — Privacy Policy</h1>
<p class="updated">Last updated: October 2026</p>

<p>Bible by OakenCode collects no data.</p>

<h2>Works fully offline</h2>
<p>The app works fully offline. The Bible texts are stored on your device.</p>

<h2>No account, no ads, no tracking</h2>
<p>The app asks for no account, shows no ads, and uses no analytics or tracking.</p>

<h2>Links</h2>
<p>The app contains no links that collect personal information.</p>

<h2>Data deletion</h2>
<p>There is nothing to delete. No data ever leaves your device, so nothing is stored on our servers. Uninstalling the app removes everything on your device.</p>

<h2>Contact</h2>
<p>Questions about this policy: contact@oakencode.com.</p>

<hr>
<footer style="text-align:center; color:#666; font-size:0.9em; margin-top:2em;">
  Oakencode — honest software, built by a normal man, for normal people.<br>
  <a href="mailto:contact@oakencode.com">contact@oakencode.com</a><br>
  <br>
  Owner-Developer: Skipper James Bryant<br>
  Muse-Developer: Miss Moxie Linn<br>
  Credit: Mr. James Allen<br>
  Credit: Miss Amy Hwang
</footer>
</body>
</html>
"""

DIARY_PRIVACY_HTML = """\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Private Diary by OakenCode — Privacy Policy</title>
<style>
body { font-family: -apple-system, sans-serif; max-width: 700px; margin: 40px auto; padding: 0 20px; line-height: 1.7; color: #222; }
h1 { font-size: 1.8em; }
h2 { margin-top: 1.5em; font-size: 1.2em; }
.updated { color: #666; font-size: 0.9em; }
</style>
</head>
<body>
<h1>Private Diary by OakenCode — Privacy Policy</h1>
<p class="updated">Last updated: October 2026</p>

<p>Private Diary by OakenCode collects no data.</p>

<h2>Works fully offline</h2>
<p>The app works fully offline. Your diary entries are stored on your device.</p>

<h2>No account, no ads, no tracking</h2>
<p>The app asks for no account, shows no ads, and uses no analytics or tracking.</p>

<h2>Encryption and your PIN</h2>
<p>Entries are encrypted on your device with AES-256 and protected by a PIN you choose. We cannot read your entries, and there is no way to recover them if you forget your PIN. There is no back door, because a back door would make the lock a lie.</p>

<h2>Links</h2>
<p>The app contains no links that collect personal information.</p>

<h2>Data deletion</h2>
<p>There is nothing to delete. No data ever leaves your device, so nothing is stored on our servers. Uninstalling the app removes everything on your device. A backup export is a file you create and control; delete that file to delete the backup.</p>

<h2>Contact</h2>
<p>Questions about this policy: contact@oakencode.com.</p>

<hr>
<footer style="text-align:center; color:#666; font-size:0.9em; margin-top:2em;">
  Oakencode — honest software, built by a normal man, for normal people.<br>
  <a href="mailto:contact@oakencode.com">contact@oakencode.com</a><br>
  <br>
  Owner-Developer: Skipper James Bryant<br>
  Muse-Developer: Miss Moxie Linn<br>
  Credit: Mr. James Allen<br>
  Credit: Miss Amy Hwang
</footer>
</body>
</html>
"""

PET_PRIVACY_HTML = """\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Pet Health Vault by OakenCode — Privacy Policy</title>
<style>
body { font-family: -apple-system, sans-serif; max-width: 700px; margin: 40px auto; padding: 0 20px; line-height: 1.7; color: #222; }
h1 { font-size: 1.8em; }
h2 { margin-top: 1.5em; font-size: 1.2em; }
.updated { color: #666; font-size: 0.9em; }
</style>
</head>
<body>
<h1>Pet Health Vault by OakenCode — Privacy Policy</h1>
<p class="updated">Last updated: November 2026</p>

<p>Pet Health Vault by OakenCode collects no data.</p>

<h2>Works fully offline</h2>
<p>The app works fully offline. Your pet profiles, photos, health records, documents, reminders, and logs are stored on your device.</p>

<h2>No account, no ads, no tracking</h2>
<p>The app asks for no account, shows no ads, and uses no analytics or tracking.</p>

<h2>Your pet's data stays yours</h2>
<p>Everything you enter — profiles, breeds, allergies, vaccinations, vet visits, medications, weights, feeding, water, and walk logs, diary notes, photos, and vault documents — stays on your device. We cannot see it, and there is no way for us to recover it. A backup export is a file you create and control; the PDF kit and ZIP export generate files on your device, for you to share or print as you choose.</p>

<h2>Links</h2>
<p>The app contains no links that collect personal information.</p>

<h2>Data deletion</h2>
<p>There is nothing to delete. No data ever leaves your device, so nothing is stored on our servers. Uninstalling the app removes everything on your device. A backup export is a file you create and control; delete that file to delete the backup.</p>

<h2>Contact</h2>
<p>Questions about this policy: contact@oakencode.com.</p>

<hr>
<footer style="text-align:center; color:#666; font-size:0.9em; margin-top:2em;">
  Oakencode — honest software, built by a normal man, for normal people.<br>
  <a href="mailto:contact@oakencode.com">contact@oakencode.com</a><br>
  <br>
  Owner-Developer: Skipper James Bryant<br>
  Muse-Developer: Miss Moxie Linn<br>
  Credit: Mr. James Allen<br>
  Credit: Miss Amy Hwang
</footer>
</body>
</html>
"""

PERSINT_TERMS_HTML = """\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Pers-Int Terms of Service</title>
<style>
body { font-family: -apple-system, sans-serif; max-width: 700px; margin: 40px auto; padding: 0 20px; line-height: 1.7; color: #222; }
h1 { font-size: 1.8em; }
h2 { margin-top: 1.5em; font-size: 1.2em; }
.updated { color: #666; font-size: 0.9em; }
</style>
</head>
<body>
<h1>Pers-Int Terms of Service</h1>
<p class="updated">Last updated: November 2026</p>

<h2>1. Purpose</h2>
<p>This app is for checking your own digital footprint and your family's safety. Use it to protect, not to target.</p>

<h2>2. Acceptable use</h2>
<p>Do not use this app to stalk, harass, intimidate, or surveil any person without their knowledge and consent. This app is a family-safety tool, not a weapon.</p>

<h2>3. Data sources</h2>
<p>All data sources are publicly available information. This app does not hack, breach, or access private systems. It checks what is already visible on the public internet.</p>

<h2>4. Tokens</h2>
<p>Tokens are consumed when you run paid checks. Token purchases are handled by Google Play Billing. We do not see or store your payment information. Token purchases are non-refundable except as required by Google Play policies.</p>

<h2>5. Accuracy</h2>
<p>Search results reflect public data at the time of the check. We do not guarantee completeness or accuracy. A username match is not proof of identity — always verify before you act.</p>

<h2>6. Liability</h2>
<p>We are not responsible for actions you take based on search results.</p>

<h2>7. Changes</h2>
<p>We may update these terms. Continued use of the app means you accept the changes.</p>

<h2>Contact</h2>
<p>Questions about these terms: contact@oakencode.com or https://oakencode.com/support/.</p>

<hr>
<footer style="text-align:center; color:#666; font-size:0.9em; margin-top:2em;">
  Oakencode — honest software, built by a normal man, for normal people.<br>
  <a href="mailto:contact@oakencode.com">contact@oakencode.com</a><br>
  <br>
  Owner-Developer: Skipper James Bryant<br>
  Muse-Developer: Miss Moxie Linn<br>
  Credit: Mr. James Allen<br>
  Credit: Miss Amy Hwang
</footer>
</body>
</html>
"""

PRIVACY = "<strong>Privacy first.</strong> No ads, ever. No tracking. No account. Everything stays on your phone."

HEADER = """\
<header class="site">
  <a class="brand" href="https://oakencode.com">Oakencode</a>
  <nav><a href="https://oakencode.com">Home</a><a href="/apps/">Apps</a><a href="/bible/">Bible</a><a href="/support/">Support</a><a href="mailto:contact@oakencode.com">Contact</a></nav>
</header>"""

FOOTER = """\
<footer>
  Oakencode — honest software, built by a normal man, for normal people.<br>
  <a href="mailto:contact@oakencode.com">contact@oakencode.com</a>
  <div class="credits">
    Owner-Developer: Skipper James Bryant<br>
    Muse-Developer: Miss Moxie Linn<br>
    Credit: Mr. James Allen<br>
    Credit: Miss Amy Hwang
  </div>
</footer>"""

def page(title, body, meta=None):
    meta_html = ""
    if meta:
        meta_html = (f'<meta name="description" content="{meta}">\n'
                     f'<meta property="og:title" content="{title} — Oakencode">\n'
                     f'<meta property="og:description" content="{meta}">\n'
                     f'<meta property="og:type" content="website">\n')
    return f"""\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Oakencode</title>
{meta_html}<link rel="stylesheet" href="/apps/assets/css/style.css">
</head>
<body>
<div class="wrap">
{HEADER}
{body}
{FOOTER}
</div>
</body>
</html>
"""

def icon_html(app, cls):
    if app["icon"]:
        return f'<img class="{cls}" src="/apps/assets/img/{app["icon"]}" alt="{app["name"]} icon">'
    return f'<div class="{cls} mono">{app["mono"]}</div>'

def build():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "apps", "assets", "css"))
    os.makedirs(os.path.join(OUT, "apps", "assets", "img"))
    os.makedirs(os.path.join(OUT, "apps", "assets", "js"))
    os.makedirs(os.path.join(OUT, "assets", "img"))
    with open(os.path.join(OUT, "apps", "assets", "css", "style.css"), "w") as f:
        f.write(CSS)
    for src, dst in ASSETS_SRC.items():
        shutil.copy(src, os.path.join(OUT, "apps", dst))
    # Seal for the homepage (also kept at the old root URL for compatibility)
    _here = os.path.dirname(os.path.abspath(__file__))
    shutil.copy(os.path.join(_here, "assets-src", "oakencode-seal.jpg"),
                os.path.join(OUT, "assets", "img", "oakencode-seal.jpg"))
    shutil.copy(os.path.join(OUT, "assets", "img", "oakencode-seal.jpg"),
                os.path.join(OUT, "oakencode-seal.jpg"))

    # Security headers (Cloudflare Pages _headers; HSTS + DMARC live in the
    # zone settings / DNS, set 120526 via cf-site-hardening.py).
    # Site inventory 120526: only same-origin scripts (exif.js, bible.js) +
    # 2 inline scripts, inline style attributes on 13 pages, no external
    # scripts/fonts/iframes, external hrefs are plain links only.
    with open(os.path.join(OUT, "_headers"), "w") as f:
        f.write("/*\n")
        f.write("  Content-Security-Policy: default-src 'self'; "
                "script-src 'self' 'unsafe-inline'; "
                "style-src 'self' 'unsafe-inline'; "
                "img-src 'self' data:; font-src 'self' data:; "
                "connect-src 'self'; object-src 'none'; "
                "form-action 'self'; frame-ancestors 'none'; base-uri 'self'\n")
        f.write("  X-Content-Type-Options: nosniff\n")
        f.write("  Referrer-Policy: strict-origin-when-cross-origin\n")

    # Homepage (recreated from the live site, Pers-int status updated)
    with open(os.path.join(OUT, "index.html"), "w") as f:
        f.write(page("Oakencode — Honest Software", homepage()))

    # Privacy policy (kept byte-identical to the approved page)
    os.makedirs(os.path.join(OUT, "pers-int-privacy"))
    with open(os.path.join(OUT, "pers-int-privacy", "index.html"), "w") as f:
        f.write(PRIVACY_HTML)

    # Bible privacy policy
    os.makedirs(os.path.join(OUT, "bible-privacy"))
    with open(os.path.join(OUT, "bible-privacy", "index.html"), "w") as f:
        f.write(BIBLE_PRIVACY_HTML)

    # Private Diary privacy policy
    os.makedirs(os.path.join(OUT, "diary-privacy"))
    with open(os.path.join(OUT, "diary-privacy", "index.html"), "w") as f:
        f.write(DIARY_PRIVACY_HTML)

    # Pet Health Vault privacy policy
    os.makedirs(os.path.join(OUT, "pet-privacy"))
    with open(os.path.join(OUT, "pet-privacy", "index.html"), "w") as f:
        f.write(PET_PRIVACY_HTML)

    # Pers-int Terms of Service (same text as the in-app legal screen)
    os.makedirs(os.path.join(OUT, "pers-int-terms"))
    with open(os.path.join(OUT, "pers-int-terms", "index.html"), "w") as f:
        f.write(PERSINT_TERMS_HTML)

    # Support page
    os.makedirs(os.path.join(OUT, "support"))
    with open(os.path.join(OUT, "support", "index.html"), "w") as f:
        f.write(page("Support", support_page()))

    # Apps index
    cards = []
    for a in APPS:
        badge = f'<span class="badge {a["badge"]}">{a["status"]}</span>' if a["badge"] else f'<span class="badge">{a["status"]}</span>'
        cards.append(
            f'<a class="card" href="/apps/{a["slug"]}/">'
            f'{icon_html(a, "icon")}'
            f"<h2>{a['name']}</h2>{badge}<p>{a['tag']}</p></a>"
        )
    index_body = f"""\
<div class="hero">
  <h1>Built by a normal man, for normal people.</h1>
  <p>Every Oakencode app is offline-first, ad-free, and private by design.
  No accounts. No tracking. Your data never leaves your phone.</p>
</div>
<div class="grid">
{''.join(cards)}
</div>
<div class="teaser"><strong>On the workbench:</strong> {TEASER}</div>
{brand_strip("maestrr-founder-tie.png", ["moxie-index-a.png", "moxie-index-b.png"])}
"""
    with open(os.path.join(OUT, "apps", "index.html"), "w") as f:
        f.write(page("Apps", index_body))

    # Subpages
    for a in APPS:
        badge = f'<span class="badge {a["badge"]}">{a["status"]}</span>' if a["badge"] else f'<span class="badge">{a["status"]}</span>'
        hero = ""
        if a["hero_img"]:
            hero += f'<img class="banner" src="/apps/assets/img/{a["hero_img"]}" alt="{a["name"]} art">'
        if a["icon"]:
            hero += f'<img class="icon-lg" src="/apps/assets/img/{a["icon"]}" alt="{a["name"]} icon">'
        else:
            hero += f'<div class="icon-lg mono" style="width:120px;height:120px;border-radius:26px;font-size:3rem;margin:0 auto 1rem;">{a["mono"]}</div>'
        feats = "".join(f"<li>{x}</li>" for x in a["feats"])
        pricing = f'<section class="block"><h2>Pricing</h2><p>{a["pricing"]}</p></section>' if a["pricing"] else ""
        dlnote = f'<p class="dl-note">{a["note"]}</p>' if a.get("note") else ""
        cta = f'<div class="cta"><a class="btn" href="{a["cta"][1]}">{a["cta"][0]}</a></div>' if a["cta"] else ""
        shots = ""
        if a.get("shots"):
            figs = "".join(
                f'<figure><img src="/apps/assets/img/{img}" alt="{cap}" loading="lazy">'
                f"<figcaption>{cap}</figcaption></figure>"
                for img, cap in a["shots"]
            )
            shots = f'<section class="block"><h2>Screenshots</h2><div class="shots">{figs}</div></section>'
        about = ""
        if a.get("about"):
            about = "".join(
                f'<section class="block"><h2>{h}</h2><p>{p}</p></section>'
                for h, p in a["about"]
            ) + "\n"
        teaser = a.get("teaser", "")
        body = f"""\
<div class="sub-hero">
  {hero}
  <h1>{a['name']}</h1>
  {badge}
  <p class="tagline">{a['tag']}</p>
</div>
<section class="block">
  <p>{a['desc']}</p>
</section>
{about}{teaser}<section class="block">
  <h2>Features</h2>
  <ul class="feat">{feats}</ul>
</section>
{shots}
{pricing}
{dlnote}
<div class="privacy">{PRIVACY}</div>
{cta}
<a class="back" href="/apps/">← All apps</a>
{brand_strip(a['founder'], a['strip'])}
"""
        d = os.path.join(OUT, "apps", a["slug"])
        os.makedirs(d)
        with open(os.path.join(d, "index.html"), "w") as f:
            f.write(page(a.get("title", a["name"]), body, meta=a.get("meta")))
    build_bible(_here)
    print(f"Built {len(APPS)} subpages + index into {OUT}")


def build_bible(here):
    """Copy the Bible reader (bible-src/) and its verse data (bible-data/)
    into site/bible/. The reader is a static app generated from checked-in
    sources, so every rebuild keeps it intact."""
    src = os.path.join(here, "bible-src")
    data = os.path.join(here, "bible-data")
    dst = os.path.join(OUT, "bible")
    os.makedirs(os.path.join(dst, "data"))
    for fn in os.listdir(src):
        shutil.copy(os.path.join(src, fn), os.path.join(dst, fn))
    for fn in os.listdir(data):
        p = os.path.join(data, fn)
        if os.path.isdir(p):
            shutil.copytree(p, os.path.join(dst, "data", fn))
        elif fn.endswith(".json"):
            shutil.copy(p, os.path.join(dst, "data", fn))
        elif fn.endswith(".md"):
            shutil.copy(p, os.path.join(dst, fn))
    # PWA / home-screen icons from the Oakencode seal
    seal_path = os.path.join(here, "assets-src", "oakencode-seal.jpg")
    try:
        from PIL import Image
        seal = Image.open(seal_path).convert("RGB")
        side = min(seal.size)
        seal = seal.crop(((seal.size[0] - side) // 2, (seal.size[1] - side) // 2,
                          (seal.size[0] + side) // 2, (seal.size[1] + side) // 2))
        for size in (180, 192, 512):
            seal.resize((size, size)).save(os.path.join(dst, f"icon-{size}.png"))
    except Exception:
        for size in (180, 192, 512):
            shutil.copy(seal_path, os.path.join(dst, f"icon-{size}.png"))
    print("Built Bible reader into site/bible")

if __name__ == "__main__":
    build()
