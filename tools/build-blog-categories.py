#!/usr/bin/env python3
"""Build Paper Trail category archives from the existing localized article cards."""
import html
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://www.papertrailusa.com/"
SLUGS = [
    "bookkeeping", "payroll", "accounts-billing", "financial-management",
    "accounting-software", "industry-bookkeeping", "taxes-compliance",
]
# Each archive keeps its original article cards in the source template.
# Category entries are keyed by stable article URLs.
GROUPS = (
    "irs-form-w9-electronic-signature-transition-rules bookkeeping-vs-accounting bookkeeping-jobs bookkeeping-salary bookkeeping bookkeeping-near-me bookkeeping-services what-is-a-bookkeeper having-a-tax-person-does-not-replace-a-bookkeeper having-a-payroll-company-does-not-replace-a-bookkeeper local-bookkeeping-vs-online-bookkeeping-services what-is-bookkeeping-and-its-importance bookkeeper-vs-accountant-vs-cpa bookkeeping-checklist-for-new-businesses what-is-a-bookkeeper-and-do-i-need-one what-small-business-owners-need-to-know-about-bookkeeping can-a-bookkeeper-catch-up-months-of-missing-transactions secure-access-approvals-outsourced-bookkeeping switch-bookkeeping-providers-midyear-record-transfer outsourced-bookkeeping-vs-first-in-house-bookkeeper five-reasons-every-business-needs-bookkeeping when-personal-and-business-spending-become-one the-real-cost-of-monthly-bookkeeping-for-small-businesses the-point-when-managing-your-own-books-stops-making-sense catch-up-bookkeeping-overdue-books",
    "california-exempt-employee-salary-threshold-2027 california-minimum-wage-increase-january-1-2027 payroll-timecards-and-pay-corrections payroll-software payroll-software-for-small-business payroll-service what-is-payroll-and-how-it-works payroll-taxes-vs-income-taxes california-payroll-record-retention-requirements can-a-monthly-review-catch-payroll-and-sales-tax-gaps",
    "accounts-receivable accounts-receivable-vs-payable accounts-payable-vs-receivable accounts-payable-meaning invoices-vs-receipts-vs-bills invoicing-software-vs-professional-invoicing-services what-is-invoicing-and-why-is-it-important managing-business-expenses-when-customers-pay-late accounts-payable-and-receivable vendor-paid-twice-nobody-noticed-for-months customer-deposits-spent-like-earnings-work-still-owed gift-cards-sold-money-collected-work-still-owed-in-january",
    "financial-management what-do-financial-managers-do personal-finance-manager financial-manager-job-description when-your-business-makes-money-but-you-cannot-afford-to-pay-yourself business-expenses-paid-personal-credit-card business-loan-proceeds-nobody-can-show-where-money-went lender-asked-for-clean-financials-books-could-not-answer profit-vs-cash-flow-business-money",
    "quickbooks-online wave-accounting zoho-books hiring-a-bookkeeper-for-your-quickbooks square-stripe-booking-app-deposits-not-matching-bank sales-report-bank-deposits-never-agree can-a-bank-feed-change-a-reconciled-month",
    "reconcile-delivery-app-sales-fees-refunds-deposits inventory-does-not-match-bookkeeping-records the-contractor-records-that-make-january-difficult",
    "california-2027-workplace-rights-notice-february-1 irs-business-mileage-rate-765-cents-per-mile-2027 2026-form-1099-nec-2000-contractor-payment-threshold bookkeeping-cleanup-before-tax-season 5-ways-to-cut-your-small-business-tax-bill-in-2025 3-ways-to-save-money-on-your-small-business-taxes how-to-prepare-for-tax-season-as-a-small-business-owner how-to-prepare-your-books-for-tax-season the-receipts-that-disappear-before-the-year-ends tax-ready-bookkeeping-records",
)
ASSIGNMENTS = {name + ".html": index for index, group in enumerate(GROUPS) for name in group.split()}
LABELS = {
    "en": "Bookkeeping|Payroll|Accounts & Billing|Financial Management|Accounting Software|Industry Specific Bookkeeping|Taxes & Compliance|View Blogs|Back to Blog Categories|Previous|Next|Blog pages",
    "es": "Teneduría de libros|Nómina|Cuentas y facturación|Gestión financiera|Software contable|Teneduría de libros por sector|Impuestos y cumplimiento|Ver artículos|Volver a las categorías del blog|Anterior|Siguiente|Páginas del blog",
    "fa": "دفترداری|حقوق و دستمزد|حساب‌ها و صورتحساب‌ها|مدیریت مالی|نرم‌افزار حسابداری|دفترداری ویژه صنایع|مالیات و رعایت مقررات|مشاهده مقاله‌ها|بازگشت به دسته‌های وبلاگ|قبلی|بعدی|صفحه‌های وبلاگ",
    "hy": "Հաշվապահական հաշվառում|Աշխատավարձ|Հաշիվներ և հաշիվ-ապրանքագրեր|Ֆինանսական կառավարում|Հաշվապահական ծրագրեր|Ոլորտային հաշվապահություն|Հարկեր և համապատասխանություն|Դիտել հոդվածները|Վերադառնալ բլոգի բաժիններին|Նախորդ|Հաջորդ|Բլոգի էջերը",
    "zh-CN": "簿记|工资核算|账款与开票|财务管理|会计软件|行业簿记|税务与合规|查看文章|返回博客分类|上一页|下一页|博客分页",
    "ko": "장부 기장|급여|계정 및 청구|재무 관리|회계 소프트웨어|업종별 장부 기장|세금 및 규정 준수|글 보기|블로그 카테고리로 돌아가기|이전|다음|블로그 페이지",
    "tl": "Bookkeeping|Payroll|Mga account at pagsingil|Pamamahala sa pananalapi|Software sa accounting|Bookkeeping ayon sa industriya|Buwis at pagsunod sa regulasyon|Tingnan ang mga artikulo|Bumalik sa mga kategorya ng blog|Nakaraan|Susunod|Mga pahina ng blog",
    "te": "ఖాతాల నిర్వహణ|జీతాల నిర్వహణ|ఖాతాలు మరియు బిల్లింగ్|ఆర్థిక నిర్వహణ|అకౌంటింగ్ సాఫ్ట్‌వేర్|పరిశ్రమల వారీగా ఖాతాల నిర్వహణ|పన్నులు మరియు నిబంధనల పాటింపు|వ్యాసాలు చూడండి|బ్లాగ్ వర్గాలకు తిరిగి వెళ్లండి|మునుపటి|తదుపరి|బ్లాగ్ పేజీలు",
    "ru": "Бухгалтерский учёт|Расчёт зарплаты|Счета и выставление счетов|Управление финансами|Бухгалтерские программы|Отраслевой бухгалтерский учёт|Налоги и соблюдение требований|Читать статьи|Вернуться к разделам блога|Назад|Далее|Страницы блога",
    "ar": "مسك الدفاتر|الرواتب|الحسابات والفوترة|الإدارة المالية|برامج المحاسبة|مسك الدفاتر حسب القطاع|الضرائب والامتثال|عرض المقالات|العودة إلى فئات المدونة|السابق|التالي|صفحات المدونة",
}
CARD = re.compile(r'<article\b[^>]*class="[^"]*\bblog-story\b[^"]*"[^>]*>.*?</article>', re.S)
SOURCE = re.compile(r'<template id="pt-blog-source"><div class="blog-story-list">.*?</div></template>\s*', re.S)
CATEGORY_AREA = re.compile(r'<!-- pt-category-start -->.*?<!-- pt-category-end -->', re.S)
ARCHIVE = re.compile(r'<div class="blog-story-list">.*?</article></div>', re.S)
CSS = '<link rel="stylesheet" href="assets/blog-categories.css">'
SCRIPT = '<script defer src="assets/blog-category-pagination.js"></script>'


def prefix(lang):
    return "" if lang == "en" else lang + "/"


def route(slug, page=1):
    return "blog-category-" + slug + (f"-page-{page}" if page > 1 else "") + ".html"


def archive_cards(markup):
    for card in CARD.findall(markup):
        name = re.findall(r'<a\b[^>]*href="([^"]+)"', card)[-1].rsplit("/", 1)[-1]
        date = re.search(r'<time[^>]+datetime="([^"]+)"', card)
        yield name, date[1] if date else "", card


def numbered(base, page, total, previous, following):
    if total < 2:
        return ""
    links = [(page - 1, previous)] if page > 1 else []
    links += [(n, str(n)) for n in range(1, total + 1)]
    if page < total:
        links.append((page + 1, following))
    return "".join(
        f'<a href="{base}{("-page-" + str(n)) if n > 1 else ""}.html"'
        + (' aria-current="page"' if n == page else "") + f'>{html.escape(label)}</a>'
        for n, label in links
    )


def metadata(markup, lang, slug, page, title, description, counts):
    target = route(slug, page)
    url = ORIGIN + prefix(lang) + target
    markup = re.sub(r'<title>.*?</title>', f'<title>{html.escape(title)} | Paper Trail</title>', markup, count=1, flags=re.S)
    for attribute, key, value in (
        ("name", "description", description), ("property", "og:title", title),
        ("property", "og:description", description), ("property", "og:url", url),
        ("name", "twitter:title", title), ("name", "twitter:description", description),
    ):
        pattern = rf'(<meta\b[^>]*{attribute}="{key}"[^>]*content=")[^"]*(")'
        markup = re.sub(pattern, lambda m: m[1] + html.escape(value, quote=True) + m[2], markup)
    markup = re.sub(r'(<link rel="canonical" href=")[^"]+', lambda m: m[1] + url, markup)
    markup = re.sub(r'<link\b[^>]*\bhreflang="[^"]+"[^>]*>', "", markup)
    alternate = "".join(
        f'<link rel="alternate" hreflang="{language}" href="{ORIGIN}{prefix(language)}{target}">'
        for language in LABELS if counts[language] >= page
    )
    if counts["en"] >= page:
        alternate += f'<link rel="alternate" hreflang="x-default" href="{ORIGIN}{target}">'
    markup = re.sub(r'<script type="application/ld\+json">.*?</script>', "", markup, flags=re.S)
    return markup.replace("</head>", alternate + SCRIPT + "</head>", 1)


def build():
    originals, groups = {}, {}
    for lang in LABELS:
        path = ROOT / (prefix(lang) + "blog.html")
        markup = path.read_text(encoding="utf-8")
        source = SOURCE.search(markup)
        if source:
            archive = source[0].split('<template id="pt-blog-source">', 1)[1].split("</template>", 1)[0]
            markup = CATEGORY_AREA.sub(lambda m: archive, markup, count=1)
            markup = SOURCE.sub("", markup, count=1)
        else:
            archive = ARCHIVE.search(markup)[0]
        originals[lang] = markup.replace(CSS, "")
        grouped = [[] for _ in SLUGS]
        for name, date, card in sorted(archive_cards(archive), key=lambda entry: entry[1], reverse=True):
            if name not in ASSIGNMENTS:
                raise ValueError(f"Assign {name} to a Paper Trail category before building")
            grouped[ASSIGNMENTS[name]].append(card)
        groups[lang] = grouped

    routes = {lang: set() for lang in LABELS}
    for lang, markup in originals.items():
        folder = ROOT / prefix(lang)
        labels = LABELS[lang].split("|")
        local = prefix(lang)
        archive = ARCHIVE.search(markup)[0]
        base_markup = markup.replace("</head>", CSS + "</head>", 1)
        tiles = "".join(
            f'<a class="pt-category-tile" href="{local}{route(slug)}" aria-label="{html.escape(labels[7] + " · " + labels[i], quote=True)}">'
            f'<img src="assets/blog-categories/{slug}.webp" alt="" width="1600" height="900" {"loading=lazy" if i else "fetchpriority=high"} decoding="async">'
            f'<h2>{html.escape(labels[i])}</h2><span>{html.escape(labels[7])}</span></a>'
            for i, slug in enumerate(SLUGS)
        )
        landing = '<!-- pt-category-start --><div class="pt-category-content"><div class="pt-category-tiles">' + tiles + '</div></div><!-- pt-category-end -->'
        landing += '<template id="pt-blog-source">' + archive + '</template>'
        (folder / "blog.html").write_text(ARCHIVE.sub(lambda m: landing, base_markup, count=1), encoding="utf-8")
        for i, slug in enumerate(SLUGS):
            cards = groups[lang][i]
            mobile_total = max(1, math.ceil(len(cards) / 4))
            desktop_total = max(1, math.ceil(len(cards) / 6))
            counts = {other: max(1, math.ceil(len(groups[other][i]) / 4)) for other in LABELS}
            for page in range(1, mobile_total + 1):
                name = route(slug, page)
                routes[lang].add(name)
                base = local + route(slug).removesuffix(".html")
                heading = html.escape(labels[i])
                desktop_cards = "".join(cards[(page - 1) * 6:page * 6])
                mobile_cards = "".join(cards[(page - 1) * 4:page * 4])
                visible_cards = desktop_cards if page <= desktop_total else mobile_cards
                default_total = desktop_total if page <= desktop_total else mobile_total
                nav = numbered(base, page, default_total, labels[9], labels[10])
                body = (
                    f'<div class="pt-category-content" data-category-page="{page}" data-category-route="{base}">'
                    f'<p class="pt-category-return"><a href="{local}blog.html">{html.escape(labels[8])}</a></p>'
                    f'<h2 class="pt-category-title">{heading}</h2>'
                    f'<div class="blog-story-list pt-category-articles">{visible_cards}</div>'
                    f'<nav class="pt-category-pages" aria-label="{html.escape(labels[11])}" data-previous="{html.escape(labels[9])}" '
                    f'data-next="{html.escape(labels[10])}"{" hidden" if not nav else ""}>{nav}</nav>'
                    f'<template data-desktop-cards data-pages="{desktop_total}">{desktop_cards}</template>'
                    f'<template data-mobile-cards data-pages="{mobile_total}">{mobile_cards}</template></div>'
                )
                title = labels[i] + (f" · {page}" if page > 1 else "")
                description = f'{labels[7]} · {title} · Paper Trail'
                if lang == "en" and slug == "accounting-software":
                    if page == 1:
                        title = "Accounting Software for Small Businesses"
                        description = "Compare QuickBooks Online, Wave Accounting, and Zoho Books. Learn how bank feeds, payment processing fees, and reconciliations affect your business records."
                    elif page == 2:
                        title = "Accounting Software and Bank Feeds, Page 2"
                        description = "Learn why app deposits can differ from sales reports, how payment fees affect bank deposits, and what to check when bank feeds change reconciled transactions."
                if lang == "en" and slug == "payroll":
                    title = "Payroll Records and Paycheck Corrections" if page == 1 else "Payroll Taxes and Monthly Record Reviews"
                    description = "Trace a paycheck from recorded hours to payment, compare payroll software for small businesses, and see which tasks a payroll provider can handle." if page == 1 else "Review payroll records alongside your monthly books, check for missing payments, and learn how payroll taxes differ from employee income taxes."
                if lang == "en" and slug == "financial-management":
                    title = "Financial Management for Business Owners" + (f" · {page}" if page > 1 else "")
                    description = {
                        1: "Learn how financial managers oversee budgets, cash flow, and reporting, and explore how to organize personal finances and define a financial manager’s role.",
                        2: "Explore practical examples of business expenses, loan proceeds, and owner payments, and see how accurate records help explain changes in available cash.",
                        3: "Compare profit with cash flow to see where your business money goes and why the balance in your bank account can differ from the profit on your reports.",
                    }[page]
                if lang == "en" and slug == "accounts-billing":
                    title = "Accounts and Billing for Business Owners" + (f" · {page}" if page > 1 else "")
                    description = {
                        1: "Explore accounts receivable, accounts payable, and customer billing. Learn how to track outstanding invoices, supplier bills, and payments in your books.",
                        2: "Read Paper Trail articles about invoicing, late payments, and supplier bills. Learn how accurate customer and vendor records help you manage cash flow.",
                        3: "Learn how to track customer deposits, vendor payments, and gift card balances so your records show what you owe and what customers have already paid.",
                    }.get(page, description)
                output = metadata(ARCHIVE.sub(lambda m: body, base_markup, count=1), lang, slug, page, title, description, counts)
                (folder / name).write_text(output, encoding="utf-8")

    for filename, languages in (("sitemap.xml", ["en"]), ("sitemap-translations.xml", list(LABELS)[1:])):
        path = ROOT / filename
        previous = path.read_text(encoding="utf-8")
        dates = dict(re.findall(r'<loc>([^<]+)</loc>\s*(<lastmod>[^<]+</lastmod>)', previous))
        xml = re.sub(r'\s*<url>\s*<loc>[^<]+/blog-category-[^<]+</loc>(?:\s*<lastmod>[^<]+</lastmod>)?\s*</url>', "", previous)
        records = "".join(f'<url><loc>{ORIGIN}{prefix(lang)}{name}</loc>{dates.get(ORIGIN + prefix(lang) + name, "")}</url>\n' for lang in languages for name in sorted(routes[lang]))
        path.write_text(xml.replace("</urlset>", records + "</urlset>"), encoding="utf-8")
    translation_routes = ROOT / "assets/translation-workflow/routes.js"
    current = translation_routes.read_text(encoding="utf-8").split("=", 1)[1].strip().removesuffix(";")
    registered = json.loads(current)
    for lang in list(LABELS)[1:]:
        retained = (name for name in registered[lang] if not name.startswith("blog-category-"))
        registered[lang] = sorted(set(retained) | routes[lang])
    translation_routes.write_text("window.paperTrailTranslationRoutes=" + json.dumps(registered) + ";\n", encoding="utf-8")
    print("Generated", sum(map(len, routes.values())), "category pages across", len(routes), "languages.")


if __name__ == "__main__":
    build()
