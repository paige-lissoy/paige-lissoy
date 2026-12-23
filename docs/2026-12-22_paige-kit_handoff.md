# 2026-12-22 · Paige Lissoy kit · handoff

## What happened
I built a job-and-brand kit for Paige Lissoy, a licensed holistic esthetician in Tempe, AZ.

- **Website:** https://rileycohen5.github.io/paige-lissoy/ (GitHub Pages, no custom domain). It has a hero, about, services, before/after sliders, 5 reels, reviews and contact.
- **Resumes:** one tailored to McAuley & Co Aesthetics (Mesa) and a general one. Both are in `kit/`.
- **Cover letters:** one to McAuley and a fill-in template. Both are in `kit/`.
- **Business card:** a print PDF with bleed and a QR code to the site.
- **Reels:** five vertical 1080x1920 reels (`content/`). Most are silent; 02 keeps Paige's own voice. There are also 3 GIFs.
- **Plan page:** a private claude.ai page, https://claude.ai/artifact/McPYU5Rti8yW3ZSQQEd2R5. It holds the step-by-step checklist, jobs near Tempe/McAuley and in Orange County with contacts, copy-ready emails and a phone script, and reel captions. Riley shares it with Paige.

## What changed (commits)
- `2393957`: site, reels, results, resume kit.
- This commit: `source/` (resume, cover letter and card HTML; reel build scripts) and this log.

## How to change things later
- **Resumes, cover letters, card:** edit `source/docs/*.html`, then print to PDF with Chrome headless:
  `chrome --headless --print-to-pdf=out.pdf --no-pdf-header-footer file.html`
  Copy the result into `kit/`.
- **Reels:** the scripts in `source/video/` need the raw clips from Paige's Google Drive folder, ffmpeg, Pillow, and the Love in Motion `wedding-reels` skill (`build_reel.py`). The local workspace was deleted at Riley's request.
- **Push:** use the `GITHUB_TOKEN` from `C:\Dev\muse\.env` (the same method as the Love in Motion repo). Never print the token.

## Decided
- AZ jobs are ranked by convenience to both her home (Tempe) and McAuley (Mesa). Anything more than about 25 minutes from Tempe was dropped.
- Faint burned-in captions in Paige's old edits ruled out a few clips (studio shot before 2.5s, the towel clip).
- Before/after pairs 1, 3 and 4 were dropped as unclear; pair 5 was cropped to remove a watermark.

## Open / blocked (on Paige, via Riley)
- Confirm her end date at AZ House of Touch (the resume says "Aug 2025 – 2026").
- Her Instagram handle, so it can be added to the site.
- Client consent for the before/after photos and client faces in the videos.
- Her AZ laser technician certificate renewal (ADHS). McAuley requires it.
- A real headshot to replace the video-frame portrait.
- Note: this repo is public and includes her phone and email.

## Suggested next prompt
"Paige confirmed [end date / Instagram handle / headshot]. Update the resumes and site in rileycohen5/paige-lissoy (sources in `source/docs`), rebuild the PDFs, and push."

## Update (same day, later)
- Riley gave Paige's Instagram (@ppaigelissoyy). I saved 45 photos from her work account @paige.houseoftouch to `C:\Dev\Paige Lissoy\instagram\pro\`. Post 42, a professional headshot, is now the resume photo and the site's About portrait (`img/paige-headshot.jpg`).
- The resumes were redesigned: a photo header band, a contact block with Instagram, the website link and a QR code, a stats strip, and a two-column body. They're built by `source/docs/build_resumes.py` from `hero.part` + `resume.css`.
- Instagram was added to the site contact section and footer, the business card and the cover letters. The phone number was added to the site contact section.
- The local working folder is now `C:\Dev\Paige Lissoy\`: the website clone, research/jobs.md, messages/ and instagram/.
- Open: moving the repo to Paige's own GitHub account (transfer, then add rileycohen5 as collaborator).
- Commit `bfa745e`: headshot resume redesign; Instagram added to the site, card and letters. Checked live on Pages: headshot 200, Instagram link present.
- The message to Paige is drafted at `C:\Dev\Paige Lissoy\messages\text-to-paige.md` (not sent). Riley still has to share the plan page from claude.ai; it sits in the Insellerate org, so external sharing may be restricted.
- Flagged to Riley: @ppaigelissoyy is a personal feed (social photos) and now appears on the resumes. Suggest a separate work account; swapping the handle is a one-line change in `source/docs/hero.part`, the card and the letters.
- Not done: no photos were saved from her personal account (Chrome blocked the second download).

## Suggested next prompt (updated)
"Paige sent her GitHub username [x]. Transfer rileycohen5/paige-lissoy to her, update every link to the site (resumes, card QR, plan page, README in C:\Dev\Paige Lissoy), rebuild the PDFs and push."
