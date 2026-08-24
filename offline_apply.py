#!/usr/bin/env python3
"""
LinkedIn Easy Apply — offline mode (no Cursor needed).

Friend-friendly:
  1. Put CV PDF in cv/
  2. Double-check APPLY-DATA.md once
  3. Run: ./start.sh
  4. Answer 3 questions in the terminal
  5. Browser opens and applies automatically
"""

from __future__ import annotations

import json
import re
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CV_DIR = ROOT / "cv"
APPLY_DATA = ROOT / "APPLY-DATA.md"
SESSION = ROOT / ".offline-session.json"
APPLICATIONS = ROOT / "APPLICATIONS.md"
PROFILE_DIR = ROOT / ".browser-profile"
REQUIREMENTS_OK = ROOT / ".venv"


def bold(msg: str) -> None:
    print(f"\033[1m{msg}\033[0m")


def ok(msg: str) -> None:
    print(f"\033[32m✓\033[0m {msg}")


def warn(msg: str) -> None:
    print(f"\033[33m!\033[0m {msg}")


def err(msg: str) -> None:
    print(f"\033[31m✗\033[0m {msg}", file=sys.stderr)


def ask(prompt: str) -> str:
    return input(prompt).strip()


def parse_apply_data(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    phone_m = re.search(r"Téléphone.*?\|\s*`?(\d{8,10})`?", text)
    phone = phone_m.group(1) if phone_m else "667582400"

    xp: dict[str, str] = {}
    for line in text.splitlines():
        if not line.startswith("|") or "Mot-clé" in line or "---" in line:
            continue
        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) < 2:
            continue
        key, val = parts[0], parts[1]
        if val.lower() in ("oui", "yes"):
            continue
        # normalize "< 1" -> "1"
        m = re.search(r"(\d+)", val.replace("<", "0"))
        if not m:
            if "<" in val:
                xp[key.lower()] = "1"
            continue
        num = m.group(1)
        if "<" in val and num == "1":
            num = "1"
        xp[key.lower()] = num
    return {"phone": phone, "xp": xp}


def answer_for_label(label: str, xp: dict[str, str]) -> str:
    lab = label.lower()
    # zero-skill keywords first
    zeros = [
        "java", "c#", "c++", "scala", "angular", "kotlin", "ruby", "opencv",
        "pytorch", "kubernetes", "aws", "gcp", "terraform", "trading",
    ]
    for z in zeros:
        if z in lab:
            return "0"

    rules = [
        (["python"], "python"),
        (["sql", "postgresql", "mysql"], "sql / postgresql / mysql"),
        (["spark", "pyspark"], "apache spark / pyspark"),
        (["kafka"], "apache kafka"),
        (["airflow"], "apache airflow"),
        (["docker"], "docker"),
        (["fastapi"], "fastapi"),
        (["flask"], "flask"),
        (["django"], "django"),
        (["node", "express"], "node.js / express"),
        (["react"], "react / react.js"),
        (["tensorflow", "keras"], "tensorflow / keras"),
        (["computer vision", "vision"], "computer vision"),
        (["deep learning", "cnn"], "deep learning / cnn"),
        (["machine learning", " ml", "ml ", "ia ", " intelligence"], "machine learning / ia / intelligence artificielle"),
        (["genai", "générative", "llm"], "ia générative"),
        (["data engineer", "etl", "pipeline", "big data", "analytique"], "data engineering / etl / pipelines"),
        (["git"], "git / github"),
        (["ci/cd", "intégration continue"], "docker"),
        (["agile", "scrum"], None),
        (["logiciel", "software", "ingénierie", "développement"], "développement logiciel (xp secteur)"),
        (["pandas"], "python"),
        (["mlops"], "machine learning / ia / intelligence artificielle"),
    ]
    for keys, map_to in rules:
        if any(k in lab for k in keys):
            if map_to is None:
                return "1"
            for xp_key, val in xp.items():
                if map_to.split("/")[0].strip() in xp_key or any(
                    part.strip() in xp_key for part in map_to.split("/")
                ):
                    return val
            # fuzzy: any keyword from map_to in xp keys
            for part in re.split(r"[/()]", map_to):
                part = part.strip().lower()
                if len(part) < 3:
                    continue
                for xp_key, val in xp.items():
                    if part in xp_key:
                        return val
            return "2"
    return "2"


def list_pdfs() -> list[Path]:
    return sorted(
        p
        for p in CV_DIR.glob("*.pdf")
        if p.name != "HAJLI-Aymane-cv-4.pdf"
    )


def wizard() -> dict:
    print()
    bold("════════════════════════════════════════")
    bold("  LinkedIn Apply — Easy mode")
    bold("════════════════════════════════════════")
    print()
    print("You only need to answer a few questions.")
    print("A browser will open and apply for you.")
    print()

    if not APPLY_DATA.exists():
        err("Missing APPLY-DATA.md")
        print("  Copy APPLY-DATA.example.md to APPLY-DATA.md and fill it once.")
        sys.exit(1)
    ok("Profile answers found (APPLY-DATA.md)")

    pdfs = list_pdfs()
    if not pdfs:
        err(f"No PDF in {CV_DIR}")
        print("  Put your CV PDF inside the cv/ folder, then run again.")
        sys.exit(1)

    print()
    bold("1) Choose your CV")
    for i, p in enumerate(pdfs, 1):
        print(f"  [{i}] {p.name}")
    if len(pdfs) == 1:
        cv = pdfs[0]
        ok(f"Using {cv.name}")
    else:
        while True:
            choice = ask(f"Number [1-{len(pdfs)}]: ")
            if choice.isdigit() and 1 <= int(choice) <= len(pdfs):
                cv = pdfs[int(choice) - 1]
                break
            warn("Type a valid number.")

    print()
    bold("2) Paste LinkedIn search link")
    print("  On LinkedIn: search jobs → turn on Easy Apply → copy the URL")
    while True:
        url = ask("Link: ")
        if "linkedin.com/jobs/" in url:
            break
        warn("Need a LinkedIn jobs search URL.")

    print()
    bold("3) How many jobs to apply to?")
    while True:
        n = ask("Number [1-50]: ")
        if n.isdigit() and 1 <= int(n) <= 50:
            max_apply = int(n)
            break
        warn("Type a number from 1 to 50.")

    print()
    bold("Summary")
    print(f"  CV:    {cv.name}")
    print(f"  Jobs:  {max_apply}")
    print(f"  URL:   {url[:70]}...")
    print()
    confirm = ask("Start applying now? [Y/n]: ") or "Y"
    if confirm.lower() not in ("y", "yes", ""):
        warn("Cancelled.")
        sys.exit(0)

    data = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "status": "ready",
        "cv_path": str(cv.resolve()),
        "cv_name": cv.name,
        "search_url": url,
        "max_apply": max_apply,
        "applied": 0,
        "applied_ids": [],
    }
    SESSION.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return data


def log_application(company: str, title: str, url: str, note: str) -> None:
    if not APPLICATIONS.exists():
        APPLICATIONS.write_text(
            "# Candidatures\n\n"
            "| Date | Entreprise | Titre | URL | Statut | Notes |\n"
            "|------|------------|-------|-----|--------|-------|\n",
            encoding="utf-8",
        )
    date = datetime.now().strftime("%Y-%m-%d")
    line = f"| {date} | {company} | {title} | {url} | envoyé | {note} |\n"
    text = APPLICATIONS.read_text(encoding="utf-8")
    # insert before trailing status legend if present
    if "Statuts :" in text:
        text = text.replace("Statuts :", line + "\nStatuts :")
    else:
        text = text.rstrip() + "\n" + line
    APPLICATIONS.write_text(text, encoding="utf-8")


def save_session(session: dict) -> None:
    SESSION.write_text(json.dumps(session, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def wait_login_if_needed(page) -> None:
    url = page.url.lower()
    if "login" in url or "authwall" in url or "signup" in url or "checkpoint" in url:
        bold("Login required")
        print()
        print("  A LinkedIn login page is open in the browser.")
        print("  1. Sign in (email / Google / Apple)")
        print("  2. Come back here and press Enter")
        print()
        input("Press Enter when you are logged in... ")
        page.wait_for_timeout(2000)


def normalize_search_url(url: str) -> str:
    """Keep Easy Apply filter; drop currentJobId so the full list loads."""
    from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

    parsed = urlparse(url)
    qs = parse_qs(parsed.query)
    qs.pop("currentJobId", None)
    if "f_AL" not in qs:
        qs["f_AL"] = ["true"]
    new_query = urlencode(qs, doseq=True)
    return urlunparse(parsed._replace(query=new_query))


def extract_ids_on_page(page) -> list[str]:
    return page.evaluate(
        """() => {
          const out = [];
          const push = (id) => { if (id && /^\\d{8,}$/.test(id)) out.push(String(id)); };

          document.querySelectorAll('[data-job-id], [data-occludable-job-id]').forEach(el => {
            push(el.getAttribute('data-job-id') || el.getAttribute('data-occludable-job-id'));
          });
          document.querySelectorAll('a[href*="/jobs/view/"]').forEach(a => {
            const m = (a.getAttribute('href') || '').match(/\\/jobs\\/view\\/(\\d+)/);
            if (m) push(m[1]);
          });
          // JSON blobs sometimes embedded in the page
          const html = document.body ? document.body.innerHTML : '';
          const re = /\"jobPostingId\":(\\d{8,})|\"jobId\":(\\d{8,})|\\/jobs\\/view\\/(\\d{8,})/g;
          let m;
          while ((m = re.exec(html)) !== null) {
            push(m[1] || m[2] || m[3]);
          }
          return [...new Set(out)];
        }"""
    )


def scroll_job_list(page) -> None:
    page.evaluate(
        """() => {
          const selectors = [
            '.jobs-search-results-list',
            '.scaffold-layout__list',
            'div.jobs-search-results-list',
            'ul.scaffold-layout__list-container',
            '.jobs-search__results-list',
            'main',
          ];
          for (const sel of selectors) {
            const el = document.querySelector(sel);
            if (el && el.scrollHeight > el.clientHeight + 50) {
              el.scrollTop = el.scrollTop + Math.max(600, el.clientHeight * 0.9);
              return sel;
            }
          }
          window.scrollBy(0, 1200);
          return 'window';
        }"""
    )


def click_see_more_jobs(page) -> bool:
    for name in (
        "See more jobs",
        "Afficher plus d’offres",
        "Afficher plus d'offres",
        "Show more",
        "Suivant",
        "Next",
    ):
        try:
            btn = page.get_by_role("button", name=re.compile(name, re.I))
            if btn.count() and btn.first.is_visible():
                btn.first.click(timeout=2000)
                return True
        except Exception:
            continue
    # pagination numbers
    try:
        clicked = page.evaluate(
            """() => {
              const next = document.querySelector(
                'button[aria-label*="Page suivante"], button[aria-label*="Next"], button.jobs-search-pagination__button--next'
              );
              if (next && !next.disabled) { next.click(); return true; }
              return false;
            }"""
        )
        return bool(clicked)
    except Exception:
        return False


def collect_job_ids(page, limit: int) -> list[str]:
    """Scroll + paginate until we have enough IDs (or no more results)."""
    ids: list[str] = []
    seen: set[str] = set()
    stagnant = 0
    target = max(limit * 2, limit)  # buffer: some won't be Easy Apply

    for round_i in range(25):
        batch = extract_ids_on_page(page)
        before = len(seen)
        for jid in batch:
            if jid not in seen:
                seen.add(jid)
                ids.append(jid)
        gained = len(seen) - before
        print(f"  … listed {len(ids)} offers so far")

        if len(ids) >= target:
            break

        scroll_job_list(page)
        page.wait_for_timeout(900)

        if gained == 0:
            stagnant += 1
            if stagnant >= 2:
                if click_see_more_jobs(page):
                    page.wait_for_timeout(2000)
                    stagnant = 0
                else:
                    stagnant += 1
            if stagnant >= 4:
                break
        else:
            stagnant = 0

    return ids


def dismiss_post_submit(page) -> None:
    for name in ("Done", "Terminé", "Dismiss", "Not now", "Non merci"):
        try:
            page.get_by_role("button", name=name).click(timeout=1500)
            page.wait_for_timeout(500)
            return
        except Exception:
            continue
    page.keyboard.press("Escape")
    page.wait_for_timeout(400)


def dialog(page):
    return page.locator("dialog").first


def fill_contact(page, phone: str) -> None:
    d = dialog(page)
    try:
        page.get_by_label(re.compile(r"Phone country code", re.I)).select_option(label="France (+33)")
    except Exception:
        try:
            page.evaluate(
                """() => {
                  const d = document.querySelector('dialog');
                  const sel = d && d.querySelector('select');
                  if (!sel) return;
                  for (const o of sel.options) {
                    if ((o.textContent||'').includes('France')) {
                      sel.value = o.value;
                      sel.dispatchEvent(new Event('change', {bubbles:true}));
                      return;
                    }
                  }
                }"""
            )
        except Exception:
            pass
    for name in [
        "Numéro de téléphone portable*",
        "Mobile phone number*",
        "Phone*",
        "Phone number*",
    ]:
        try:
            page.get_by_role("textbox", name=name).fill(phone, timeout=2000)
            break
        except Exception:
            continue
    try:
        tel = d.locator('input[type="tel"]').first
        if tel.count():
            tel.fill(phone)
    except Exception:
        pass


def fill_questions(page, xp: dict) -> None:
    d = dialog(page)
    # Yes / Oui radios
    for label in ("Yes", "Oui"):
        radios = d.get_by_role("radio", name=label)
        n = radios.count()
        for i in range(n):
            try:
                radios.nth(i).click(timeout=1000)
            except Exception:
                pass
    # text inputs
    inputs = d.locator('input[type="text"]')
    n = inputs.count()
    for i in range(n):
        inp = inputs.nth(i)
        try:
            label = inp.get_attribute("aria-label") or ""
            val = inp.input_value()
            if val and val not in ("0",):
                # still overwrite years with our table when empty-ish
                pass
            ans = answer_for_label(label, xp)
            inp.fill(ans)
        except Exception:
            pass
    # selects — pick a mid option (often Professionnel)
    selects = d.locator("select")
    for i in range(selects.count()):
        sel = selects.nth(i)
        try:
            current = sel.input_value()
            if current:
                continue
            options = sel.locator("option")
            if options.count() >= 3:
                sel.select_option(index=2)
            elif options.count() >= 2:
                sel.select_option(index=1)
        except Exception:
            pass


def click_dialog_button(page, names: list[str]) -> bool:
    d = dialog(page)
    for name in names:
        try:
            d.get_by_role("button", name=name).click(timeout=2500)
            return True
        except Exception:
            continue
    # fallback text match
    try:
        clicked = page.evaluate(
            """(names) => {
              const d = document.querySelector('dialog');
              if (!d) return false;
              const buttons = [...d.querySelectorAll('button')];
              for (const name of names) {
                const b = buttons.find(x => (x.textContent||'').trim() === name);
                if (b) { b.click(); return true; }
              }
              return false;
            }""",
            names,
        )
        return bool(clicked)
    except Exception:
        return False


def apply_one(page, job_id: str, cv_path: str, phone: str, xp: dict) -> tuple[bool, str, str, str]:
    url = f"https://www.linkedin.com/jobs/view/{job_id}/"
    page.goto(url, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(2000)
    wait_login_if_needed(page)

    title = ""
    company = ""
    try:
        title = page.locator("h1").first.inner_text(timeout=3000).strip()
    except Exception:
        title = f"Job {job_id}"
    try:
        company = page.evaluate(
            """() => {
              const a = document.querySelector('.job-details-jobs-unified-top-card__company-name a, a[href*="/company/"]');
              return a ? a.textContent.trim() : 'Unknown';
            }"""
        )
    except Exception:
        company = "Unknown"

    # Easy Apply button
    has = page.evaluate(
        """() => {
          const b = document.querySelector('button[aria-label*="Easy Apply"], button.jobs-apply-button');
          if (!b) return false;
          const t = (b.innerText||'') + (b.getAttribute('aria-label')||'');
          if (/Easy Apply|Candidature simplifiée/i.test(t)) { b.click(); return true; }
          // sometimes only one apply button that is Easy Apply
          if (/Apply|Postuler/i.test(t) && !/Save/i.test(t)) { b.click(); return 'maybe'; }
          return false;
        }"""
    )
    if not has:
        return False, title, company, "no Easy Apply"

    page.wait_for_timeout(2500)
    if page.locator("dialog").count() == 0:
        return False, title, company, "no dialog"

    # Multi-step through form (max 6 pages)
    for _ in range(6):
        page.wait_for_timeout(800)
        text = ""
        try:
            text = dialog(page).inner_text(timeout=3000)
        except Exception:
            break

        if "Submit application" in text or "Envoyer la candidature" in text:
            click_dialog_button(page, ["Submit application", "Envoyer la candidature"])
            page.wait_for_timeout(2000)
            return True, title, company, "submitted"

        # contact page
        if re.search(r"phone|téléphone|coordonnées|contact info", text, re.I):
            fill_contact(page, phone)

        # resume page — LinkedIn usually keeps last resume; try upload if needed
        if re.search(r"\bCV\b|Resume|curriculum", text, re.I) and "Upload" in text:
            try:
                # if our file name already listed, just next
                if Path(cv_path).name not in text:
                    with page.expect_file_chooser(timeout=2000) as fc:
                        dialog(page).get_by_text(re.compile(r"Upload", re.I)).first.click()
                    fc.value.set_files(cv_path)
                    page.wait_for_timeout(1500)
            except Exception:
                pass

        # questions
        if re.search(r"question|années|years|additional", text, re.I):
            fill_questions(page, xp)

        if click_dialog_button(page, ["Next", "Suivant", "Continue", "Review", "Vérifier"]):
            page.wait_for_timeout(1200)
            continue

        # try submit if present
        if click_dialog_button(page, ["Submit application", "Envoyer la candidature"]):
            page.wait_for_timeout(2000)
            return True, title, company, "submitted"
        break

    # dismiss leftover dialog
    try:
        click_dialog_button(page, ["Dismiss", "Discard", "Annuler"])
    except Exception:
        pass
    return False, title, company, "stuck on form"


def run_apply(session: dict) -> None:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        err("Playwright not installed. Run ./start.sh again.")
        sys.exit(1)

    answers = parse_apply_data(APPLY_DATA)
    phone = answers["phone"]
    xp = answers["xp"]
    cv_path = session["cv_path"]
    max_apply = int(session["max_apply"])
    search_url = normalize_search_url(session["search_url"])

    PROFILE_DIR.mkdir(exist_ok=True)

    print()
    bold("Opening browser...")
    print("  First time: log into LinkedIn when asked.")
    print("  The window stays open until your limit is reached.")
    print()

    with sync_playwright() as p:
        launch_kwargs = dict(
            user_data_dir=str(PROFILE_DIR),
            headless=False,
            viewport={"width": 1280, "height": 900},
            args=["--disable-blink-features=AutomationControlled"],
        )
        try:
            context = p.chromium.launch_persistent_context(**launch_kwargs, channel="chrome")
        except Exception:
            context = p.chromium.launch_persistent_context(**launch_kwargs)
        page = context.pages[0] if context.pages else context.new_page()

        page.goto(search_url, wait_until="domcontentloaded", timeout=90000)
        page.wait_for_timeout(3000)
        wait_login_if_needed(page)

        # Always reload the full search list after login
        print("Loading job list…")
        page.goto(search_url, wait_until="domcontentloaded", timeout=90000)
        page.wait_for_timeout(3500)
        wait_login_if_needed(page)

        job_ids = collect_job_ids(page, max_apply)
        if not job_ids:
            err("No jobs found on this page. Check the search link / filters.")
            print("  Tip: use a search-results URL with Easy Apply enabled.")
            context.close()
            sys.exit(1)

        ok(f"Found {len(job_ids)} offers — will apply up to {max_apply} Easy Apply")
        print()

        applied = int(session.get("applied") or 0)
        applied_ids = list(session.get("applied_ids") or [])
        # fresh run from wizard resets applied to 0 already

        for jid in job_ids:
            if applied >= max_apply:
                break
            if jid in applied_ids:
                continue
            print(f"→ Trying job {jid} ({applied}/{max_apply} done) ...")
            success, title, company, note = apply_one(page, jid, cv_path, phone, xp)
            if success:
                applied += 1
                applied_ids.append(jid)
                session["applied"] = applied
                session["applied_ids"] = applied_ids
                session["status"] = "running"
                save_session(session)
                log_application(company, title, f"https://www.linkedin.com/jobs/view/{jid}/", note)
                ok(f"[{applied}/{max_apply}] {company} — {title}")
                dismiss_post_submit(page)
            else:
                warn(f"Skip {jid}: {note} ({company})")
            time.sleep(1.5)

        session["status"] = "done"
        save_session(session)

        print()
        if applied < max_apply:
            warn(
                f"Only applied to {applied}/{max_apply}. "
                f"Either few Easy Apply jobs in the list, or forms were skipped."
            )
            print("  Try another search link with more results, then run ./start.sh again.")

        # Keep browser open a moment so the user sees the last page
        page.wait_for_timeout(1500)
        context.close()

    print()
    bold("════════════════════════════════════════")
    ok(f"Done. Applied to {session.get('applied', 0)} job(s).")
    print(f"  Log: APPLICATIONS.md")
    print(f"  Session: .offline-session.json")
    bold("════════════════════════════════════════")
    print()


def main() -> None:
    session = wizard()
    run_apply(session)


if __name__ == "__main__":
    main()
