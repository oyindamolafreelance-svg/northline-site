"""Kayonne Growth pages. US English, English only (no German version).

/growth/ uses kind="growth_hub" and every /growth/<niche>/ page uses kind="growth_niche".
To add a trade, copy the "growth/septic" entry, change its text, and add it to the Growth
items in divisions.py so it shows in the menu, the footer and the "Who we work with" list.

Sections set to None are hidden: fill "video", "results" or "testimonial" to show them.
"""

TRUST = [("badge", "30-day guarantee"), ("lock", "Your leads are never shared")]
GUARANTEE = "If we don't deliver in your first 30 days, you don't pay our fee."

PAGES = {}

PAGES["growth"] = dict(
    kind="growth_hub", division="growth",
    title="Kayonne Growth | More customers for local service businesses",
    desc="Kayonne Growth brings local service businesses a steady flow of new customers who are ready to book. Book a free 15-minute call.",
    label="Kayonne Growth",
    h1="More customers. Less guessing.",
    lede="Kayonne Growth brings local service businesses a steady flow of new customers who are ready to book.",
    phone=dict(company="Your Company", sub="Local home services",
               ad="Need it fixed this week? Friendly local crew, appointments this week.",
               notice="New inquiry", notice_sub="Homeowner, nearby"),
    who_h="Who we work with",
    who="We work with service businesses whose customers have a real, urgent need. We focus on one trade at a time, so we understand your customers before we start.",
    trades_h="Trades we currently work with",
    trades=[("growth/septic", "Septic companies", "drop")],
    # Growth services, side by side: (link, title, short text, icon). The first is this page's own service.
    services_h="Growth services",
    services=[("growth/septic", "Customer growth for local service businesses", "We bring local service businesses a steady flow of new customers.", "chart"),
              ("growth/executive-career-search", "Executive Career Search", "A dedicated researcher, powered by AI, finds your next senior role.", "search")],
    video=None,  # e.g. dict(src="/media/growth-hello.mp4", poster="/media/growth-hello.webp", caption="A quick hello from the team.")
    get_h="What you get",
    get=[("pin", "New inquiries from homeowners in your area"),
         ("shield", "Only serious inquiries, checked before they reach you"),
         ("chart", "Clear updates, so you always know what's working")],
    faq=[("Do I need a website?", "No. We can get you customers whether you have a website or not."),
         ("Is there a long contract?", "No. We start with 30 days. If it works, we keep going month to month."),
         ("Who are you?", "Kayonne Growth is part of Kayonne Creatives, a UK company that also builds websites and handles translation for businesses.")],
    results=None,  # future case studies: list of dict(title=..., text=...)
    closing="Let's see if we're a good fit. It takes 15 minutes.",
    smallprint="",
)

PAGES["growth/septic"] = dict(
    kind="growth_niche", division="growth",
    title="Kayonne Growth | More jobs for septic companies",
    desc="More drain-field and replacement jobs for your septic company: homeowners in your area with real septic problems, ready to book an estimate.",
    label="Kayonne Growth · Septic companies", crumb="Septic companies",
    h1="More drain-field and replacement jobs for your septic company.",
    lede="We bring you homeowners in your area with real septic problems, ready to book an estimate.",
    phone=dict(company="Your Septic Co.", sub="Septic service and repair",
               ad="Septic backing up? Local septic pros. Estimates this week.",
               notice="New inquiry: septic backup", notice_sub="4 miles away"),
    pains_h="Sound familiar?",
    pains=["Most of your work comes from word of mouth, so some months are busy and others go quiet.",
           "Lead websites often share the same inquiry with other companies.",
           "You spend time on calls that go nowhere."],
    calendars=dict(h="Quiet month vs busy month", left="Word of mouth only", right="With Kayonne Growth"),
    changes_h="What changes when you work with us",
    changes=[("phone", "More calls from homeowners who need you now"),
             ("lock", "Inquiries that come only to you, never shared with competitors"),
             ("clock", "Less time wasted on people who were never going to book")],
    example_h="Example inquiry",
    example=[("Homeowner", "4 miles away"), ("Problem", "sewage backing up"), ("Owns the home", "Yes"), ("Wants it fixed", "this week")],
    calc_h="What would a few extra jobs be worth to you?",
    faq=[("Does this work for bigger jobs, not just pumping?", "Yes. We focus on the jobs you want most."),
         ("Is there a long contract?", "No. We start with 30 days, then go month to month.")],
    testimonial=None,  # dict(quote=..., name=..., company=...) once a septic client agrees to be quoted
    closing="Want to see if your area is a good fit? It takes 15 minutes.",
    smallprint="Kayonne Growth is part of Kayonne Creatives, UK.",
)

# A Growth service page (kind="growth_service"): explains the service; a button opens a short pop-up form.
TRIAL_EMAIL = "ogunsanmiboluwaji@gmail.com"  # where free-trial requests are sent (through FormSubmit)

PAGES["growth/executive-career-search"] = dict(
    kind="growth_service", division="growth",
    # This page is for job seekers anywhere, so it keeps the text exactly as supplied (not US English).
    html_lang="en", og_locale="en_GB",
    title="Executive Career Search | Kayonne Growth | Kayonne Creatives",
    desc="A dedicated researcher, powered by AI, searches for the right senior roles for you every day. Free 3-day trial.",
    label="Kayonne Growth",
    h1="Executive Career Search",
    lede="A dedicated researcher searches for your next role every day, using AI to cover more ground, faster. You get only the opportunities worth your time.",
    button="Request a free trial",
    why_h="The job search has changed",
    why=["Among recruiters surveyed by LinkedIn, 93% planned to increase their use of AI in 2026 to find and assess candidates. "
         '<span class="source">(Source: LinkedIn, 2026)</span>',
         "Most senior roles are filled through recruiters and networks before a job post ever appears.",
         "Job boards are flooded with automated applications, so strong candidates get lost."],
    why_close="Automated tools alone add to the noise. What works is human judgement, made faster with AI.",
    how_h="How it works",
    how=[("Get to know you", "A short conversation about your experience, target roles, sectors, salary range and locations."),
         ("Daily research by a real person", "Your researcher searches job boards, company career pages and industry news every day, using AI tools to scan far more than one person could alone. They also track early signals such as new funding, acquisitions and leadership changes, which often mean a senior hire is coming before a role is advertised."),
         ("Your daily brief", "You receive the 3–5 best opportunities, each with why it fits you and the likely hiring contact or recruiter. Every one has been read and judged by a person, not just matched by a machine.")],
    diff_h="Human research, powered by AI",
    diff=["A dedicated researcher, not just software",
          "AI covers thousands of sources; a person decides what's actually right for you",
          "Finds early signals before roles are advertised",
          "No mass applying. You decide where to apply.",
          "International search, including roles in other countries and languages"],
    private_h="Your search stays private",
    private="We never contact your current employer, never share your details publicly, and never apply anywhere without your approval.",
    faq=[("Is this just an AI tool?", "No. A real person researches for you every day. AI helps them search more widely and quickly, but every opportunity is chosen by a human."),
         ("Do you guarantee a job?", "No one can honestly guarantee that. We save you time and help you see the right opportunities earlier."),
         ("Do you apply on my behalf?", "Only for roles you have approved. We never mass-apply."),
         ("Is there a free trial?", "Yes, 3 days, with no card and no contract."),
         ("Which countries do you cover?", "We search internationally, with a focus on the US, UK, Europe and the Gulf."),
         ("Is this a recruitment agency?", "No. We don't place candidates or take fees from employers. We run your search for you, so you stay in control.")],
    closing_h="Let someone else do the searching",
    closing="Try it free for 3 days and see what your researcher finds.",
    # Header button, mobile bar and footer on this page talk about the trial, not the lead generation call.
    header_cta=("Request a free trial", "/contact/?team=growth#trial"),
    footer=("Try Executive Career Search free for 3 days.", ["Free 3-day trial, no card and no contract", "Your search stays private", "No mass applying"]),
    form=dict(
        title="Request your free trial",
        name="Name", email="Email", email_help="A personal email is best.", role="Role you&#39;re looking for",
        notes="Anything else we should know?", consent="I agree to Kayonne Creatives contacting me about my trial.",
        send="Send request", thanks="Thank you. We&#39;ll be in touch within 1 working day.",
        subject="Executive Career Search: free trial request",
    ),
)

for _p in PAGES.values():
    _p.setdefault("html_lang", "en-US")
    _p.setdefault("og_locale", "en_US")
    _p.update(script='<script src="/js/growth.js" defer></script>')
