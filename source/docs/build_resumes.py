"""Builds resume-mcauley.html and resume-general.html from hero.part + the bodies below.
Then print each to PDF with Chrome headless (see README in the Dev folder)."""
from pathlib import Path

HERE = Path(__file__).parent
HERO = (HERE / "hero.part").read_text(encoding="utf8")

HEAD = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="doc.css"><link rel="stylesheet" href="resume.css">
</head><body><div class="page">
"""
FOOT = """<div class="foot">more than skin.</div>
</div></body></html>
"""

EXPERIENCE = """
<div class="job"><div class="top"><h3>AZ House of Touch</h3><div class="when">Phoenix, AZ · Aug 2025 – 2026</div></div>
<div class="t">Esthetician &amp; Skin Therapist</div>
<ul>
{hot}
</ul></div>
<div class="job"><div class="top"><h3>Pure Vanity</h3><div class="when">Scottsdale, AZ · Sep 2023 – Aug 2024</div></div>
<div class="t">Esthetician / Laser Technician</div>
<ul>
 <li>Performed HydraFacial, Jet Plasma, Bio RePeel and laser hair reduction treatments.</li>
 <li>Built treatment plans for acne, texture, fine lines and pigmentation, and tracked progress with before-and-after photos.</li>
 <li>Consistently met monthly product commission goals through client-focused recommendations.</li>
</ul></div>
<div class="job"><div class="top"><h3>Hospitality</h3><div class="when">Scottsdale, AZ · 2022 – 2025</div></div>
<div class="t">Server, Drunk Munk · Hostess, Alma</div>
<ul><li>Fast-paced guest service, reservations and calm problem solving with every kind of guest.</li></ul></div>
"""

RAIL_TAIL = """
<h2>Licensure</h2>
<p><b>Arizona Esthetician License</b><br>Active</p>
<p><b>Arizona Laser Technician</b><br>Renewal in progress</p>
<h2>Education</h2>
<p><b>Imaj Institute</b><br>Esthetics &amp; Laser Technician, 2023</p>
<p><b>Grand Canyon University</b><br>B.S. Behavioral Health, 2021</p>
"""

DOCS = {
    "resume-mcauley.html": dict(
        title="Paige Lissoy — Medical Aesthetician & Laser Technician — Resume",
        kicker="Licensed Esthetician &nbsp;·&nbsp; Corrective &amp; Holistic Skin",
        tag="Results-driven treatments, delivered with a calm, whole-person touch.",
        summary="""Arizona-licensed esthetician with three years of hands-on corrective skin work, including
<b>Jet Plasma, Bio RePeel, HydraFacial</b>, chemical peels, microneedling and laser hair reduction.
I pair results-driven treatment plans with a calm, whole-person approach grounded in a B.S. in Behavioral Health,
which builds the trust that turns first visits into rebookings and memberships.""",
        hot=""" <li>Performed customized corrective facials: chemical peels (including Circadia gel peels), microneedling, dermaplaning, extractions, high frequency and LED, plus back treatments.</li>
 <li>Known for buccal and myofascial facial massage, often named personally in five-star Google reviews.</li>
 <li>Built treatment plans around each client's skin goals and home care, turning first-time guests into regulars, members and retail buyers.</li>
 <li>Created the studio's short-form treatment videos and promos for Instagram.</li>""",
        rail="""<h2>Signature</h2>
<div class="chips"><span class="chip star">Jet Plasma</span><span class="chip star">Bio RePeel</span><span class="chip star">HydraFacial</span><span class="chip star">Laser Hair Reduction</span></div>
<h2>Also</h2>
<div class="chips"><span class="chip">Chemical Peels</span><span class="chip">Microneedling</span><span class="chip">Acne &amp; Extractions</span><span class="chip">Dermaplaning</span><span class="chip">Buccal Massage</span><span class="chip">Myofascial Massage</span><span class="chip">High Frequency</span><span class="chip">LED</span><span class="chip">Back Treatments</span></div>""",
        strengths="Client consultations · treatment planning · rebooking &amp; memberships · retail sales · social media content · teamwork",
        reviews=["Every step felt intentional and elevated. Nothing has ever compared to this."],
    ),
    "resume-general.html": dict(
        title="Paige Lissoy — Holistic Esthetician — Resume",
        kicker="Holistic Esthetician &nbsp;·&nbsp; Tempe, Arizona",
        tag="Mind, body and soul, through intentional touch.",
        summary="""I connect mind, body and soul through intentional touch, breathwork and personalized skincare.
Every facial is a plan built around the client's skin goals, and an hour where they get to fully let go.
Three years of hands-on work, from <b>buccal and myofascial facial massage</b> to <b>Jet Plasma, Bio RePeel and HydraFacial</b>,
with a B.S. in Behavioral Health behind the way I listen.""",
        hot=""" <li>Customized facials with buccal and myofascial massage, dermaplaning, chemical peels, microneedling, extractions, high frequency and LED, plus back treatments.</li>
 <li>Built lasting client relationships and repeat visits; often named personally in five-star Google reviews.</li>
 <li>Drove retail skincare and membership sales through product education.</li>
 <li>Created the studio's short-form treatment videos and promos for Instagram.</li>""",
        rail="""<h2>Treatments</h2>
<div class="chips"><span class="chip star">Holistic Facials</span><span class="chip star">Buccal Massage</span><span class="chip star">Myofascial Massage</span><span class="chip">HydraFacial</span><span class="chip">Jet Plasma</span><span class="chip">Bio RePeel</span><span class="chip">Chemical Peels</span><span class="chip">Microneedling</span><span class="chip">Dermaplaning</span><span class="chip">Extractions</span><span class="chip">High Frequency</span><span class="chip">LED</span><span class="chip">Laser Hair Reduction</span><span class="chip">Back Treatments</span></div>""",
        strengths="Client consultations · treatment planning · client retention · retail &amp; membership sales · social media content · teamwork",
        reviews=["Paige has the heart and hands of a goddess.", "My face looks and feels like silk."],
    ),
}

for name, d in DOCS.items():
    hero = HERO.replace("__KICKER__", d["kicker"]).replace("__TAG__", d["tag"])
    reviews = "".join(f'<div class="rv"><b>★★★★★</b>“{r}”</div>' for r in d["reviews"])
    body = f"""<div class="body"><main>
<h2>Profile</h2>
<p class="summary">{d['summary']}</p>
<h2>Experience</h2>
{EXPERIENCE.format(hot=d['hot'])}
<h2>Strengths</h2>
<p class="summary">{d['strengths']}</p>
</main>
<aside class="rail">
{d['rail']}
{RAIL_TAIL}
<h2>Kind words</h2>
{reviews}
</aside></div>
"""
    (HERE / name).write_text(HEAD.format(title=d["title"]) + hero + body + FOOT, encoding="utf8")
    print("wrote", name)
