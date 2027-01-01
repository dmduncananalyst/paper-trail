# Authorized translation completion phase - October 27, 2026

The owner explicitly authorized completing all new and updated project content
in English and the nine existing additional languages using the existing Google
Cloud Translation workflow. This supersedes the earlier review-phase paid-call
hold. Reuse correct saved translations; generate only missing results and integrate
the actual localized HTML, navigation, cards, selectors, canonical/hreflang and
sitemaps. Preserve existing usage accounting, deduplication and uncertain-request
protections. No HubSpot submissions, attachment uploads, staging, commits, pushes,
deployment or publication are authorized. Keep everything local for final review.

# Paper Trail blog updates

The owner has given standing approval to translate every new or edited blog into
all nine existing languages: Spanish, Persian, Armenian, Simplified Chinese,
Korean, Tagalog, Telugu, Russian, and Arabic. Include the full articles, archive
cards, metadata, image alt text, language routes, and translation sitemap.
Paid Google Translation calls for that work are authorized. Do not ask again.

After editing English blogs, run `tools/update-blog-translations.ps1` (or
`tools/sync-blog-translations.py --refresh` using the available Python runtime
with Google authentication packages). It reuses the
existing project, saved translation fields, static routes, and page design.
Inventory without `--refresh` makes no paid calls. Reuse saved results; never
retry an uncertain paid call automatically. Do not treat untranslated English
copies as completed language versions. Verify all nine language archives and
article links before calling a blog update complete.

Keep work local. No commits, pushes, publishing, deployments, or live website
changes unless the owner separately authorizes them.

## Repository security and file protection

These instructions apply throughout this repository, including development tools,
verification folders and audit folders. Preserve all other project instructions.

- Never commit browser profiles or user-data directories, browser cookies, saved
  login databases, authentication snapshots, or sensitive browser session files.
- Create disposable browser profiles and testing output in system temporary
  directories outside Git repositories. Do not reuse personal or saved sessions.
  Preserve existing persistent browser workflows; flag their dependencies and
  obtain approval before migrating or changing them.
- Do not commit unnecessary generated screenshots, temporary testing logs, caches,
  temporary downloads, or other disposable testing artifacts. Retain approved
  reports, source snapshots and documentation; review uncertain files with the owner.
- Preserve legitimate website/application files, required development tools,
  images, icons, business data, translations, SEO/AEO content, configuration,
  sitemaps, forms, integrations and approved project reports.
- Respect existing .gitignore rules and pre-commit security hooks. Do not bypass
  or weaken them to stage suspicious files. Enable the repository's .githooks in
  each checkout where available; local hook activation does not follow a clone.
- Before every commit, inspect the complete staged file list, statuses and diff.
  Verify that only the explicitly approved changes are included and that required
  assets remain tracked. Run the staged-file protection check where available.
- Flag suspicious or sensitive files before committing. Report paths and exposure
  types only; never print or expose actual password, credential, token, cookie,
  private-key or session values in reports, logs or chat.
- Never rewrite Git history, force push, or change repository visibility without
  the owner's explicit approval.
- Never commit, push, deploy or publish without the owner's explicit approval.
  Approval for one action does not authorize a subsequent push or deployment.
- Never modify unrelated website content or application functionality.
- Do not delete local files or remove approved documentation/assets as incidental
  cleanup. Keep requested changes local and reviewable until approved.

## Mandatory photography production standards

These requirements apply to every photograph, blog, service page and website assignment, including recurring batches.

1. Read the specific article or page and identify what the photograph must communicate. Make the main subject and activity specific to that assignment.
2. Review the existing collection and compare candidates side by side. Vary the main subject, activity, perspective, composition, objects and visual story. Changing people, clothing or backgrounds does not create a different concept.
3. Position documents, devices and equipment toward the people using them. Use observational camera angles and let naturally obscured information stay obscured.
4. Verify all visible words, numbers, charts and professional identification. Use meaningful sample figures with checked calculations and fictional records. Reject nonsense, mislabeled graphs, blank active displays, unnecessary logos, watermarks and confidential information.
5. Match the work, attire, identification, equipment and setting to the profession. Use correctly spelled SECURITY identification and, when the subject is armed security, realistic safely holstered duty equipment. Clearly distinguish police where relevant. Match cleaning tools and protective equipment to the specific service. Use subject-specific financial and marketing activities. Real property listings use actual property photography only.
6. Check anatomy, hands, posture, activity and the physical setting. Avoid hands resting on faces or heads and repeated staged conversations. Represent White, Black, Asian, Middle Eastern and Mexican people naturally across the collection.
7. Open and visually inspect the actual candidate. Compare it with the relevant published and new images, reject failures, optimize the accepted photograph as WebP, write accurate alt text and inspect the image in the rendered page and archive at all required viewports.
8. Research authentic professional document formats before generating any image containing invoices, payroll statements, financial reports, marketing reports, real estate documents or similar materials. Use realistic document structure, appropriate fields, restrained professional typography, meaningful fictional information and checked calculations. Review the rendered document against the reference format and make sure it naturally faces the user of the document or screen.

## Mandatory photography standard for professional screens and charts

Apply this standard to every photograph on every blog and service page. Research authentic examples of the relevant professional software, report, or document before preparing a photograph. Use meaningful, realistic, topic-specific information on every visible screen, tablet, laptop, document, chart, and graph.

Where applicable, give charts a descriptive title, readable category labels, accurate values, labeled axes and units, a reporting period, and a legend explaining the colors. Check that totals reconcile, percentages use the correct denominator, and graphics encode the actual values. Use professional typography and layout. Omit decorative graphs, unlabeled charts, arbitrary lines, and placeholder dashboard components. Create a separate verified sample dashboard when needed and integrate it into the scene.

Position screens and documents toward the people using them. Inspect every generated photograph at full resolution before integrating it. Reject and correct any visible interface, chart, or document with unrealistic content, incorrect figures, or misleading presentation. All existing photography standards also apply.

## Permanent layout spacing and publication checks

Leave at least 30 CSS px of clear space between major content sections unless
an existing approved design intentionally joins them. Space headings,
subheadings, paragraphs, images, icons, navigation links, cards, and buttons
comfortably. Keep card and row gaps consistent. Give cards, forms, and dialogs
balanced interior padding. Keep the final content element and standalone buttons
clear of the next section and footer. Do not let unrelated elements touch.
Use readable type and natural content heights without oversizing containers
or creating unnecessary empty areas.

On every applicable blog page, measure exactly 30 CSS px of rendered clear
space from the last article card row to numbered pagination, from pagination
to the next existing button or section, or from the last article card row
directly to that button or section when there is no pagination. Measure the
gap from the bottom of the last category card to the next section and from
the bottom of any existing standalone contact button to the start of the
footer. When a full-width section follows, measure to its visible top edge.
Maintain balanced spacing on main Blog, category, pagination, and article
pages whenever new articles or routes are published.

Before requesting approval, visually inspect the rendered result and measure
element edges at phone, tablet, smaller laptop, desktop, and large-monitor
widths in all applicable languages. Check how margins, padding, container
dimensions, and breakpoints interact. Verify the intended spacing and
readability in screenshots and in the browser, and correct discrepancies
before presenting the work.


## Blog category pagination

Show at most four articles per category page on mobile and six on tablets,
laptops, and desktops. Order articles newest first. Show numbered pagination
when the category has more articles than the applicable limit, with Previous
and Next where applicable. Rebuild pagination and the sitemap whenever a blog
is published. Verify that each article is reachable once in each pagination
sequence and that the required 30 CSS px spacing renders at every width.
Center a single article card or any incomplete final row as a group on
category and pagination pages. Keep the card dimensions and gaps used
in full rows, and verify the alignment at each responsive breakpoint.

## Paper Trail category archive and photography

Assign every new article URL in tools/build-blog-categories.py. After updating
the archive card and finishing the saved translation workflow, run
python tools/build-blog-categories.py to rebuild all ten category archives,
their numbered pagination, language navigation routes and sitemaps. Retain
the original localized article cards in the archive source template.

Use original finished category photographs with financial records visible
at the point of review. Before preparing the scene, consult a professional
reference for the screen or report. Typeset any information that cannot be
reproduced faithfully in the photograph, and integrate the verified record
at the same viewing angle as the person using it. Inspect the original
image at 100% scale and zoom in to check labels, amounts and totals. Reject
blank displays, unreadable or distorted financial information and images
where a shallow depth of field obscures the record.

## Numbered website lists

In numbered lists of companies, products, suppliers, or websites, follow each name with a colon and a clickable domain linked to the official website. Use light blue, underlined links. Keep other external references in Resources and out of informational paragraphs.

## Professional activity and storefront photography

Check that the tools, equipment, posture, technique, and work surface match
actual professional practice. Show commercial equipment for commercial
cleaning. Inspect the whole frame, including furnishings, lighting, and
background objects. Legal books should vary naturally in size and placement.
For commercial scenes, use legible, correctly spelled business signs in
realistic positions. Verify names and surroundings for identifiable locations.
Use plausible fictional names for generic scenes. Reject blank storefronts.
Show people engaged in a natural activity that belongs in the setting.
Avoid posed onlookers in empty streets or parking lots. For residential
property, yard, and construction photos, use lawns or turf where suitable,
ordinary shrubs, shade trees, and fruit trees. Exclude cacti, agave, yucca,
and other spiky or prickly landscaping.
For operating businesses, show maintained exteriors, appropriately occupied
parking, and normal customer activity. Reserve vacant or deteriorated settings
for topics that specifically call for them.

## Informational articles
Check for repeated prose before implementation. Similar topics are acceptable.
Request rewrite approval immediately if substantial duplication requires a rewrite.
Preserve the approved title. Keep sales pitches and contact actions out of article
bodies and endings. Preserve navigation, footers, Resources and event actions.
Keep external links out of ordinary narrative in new copy. In numbered lists of
named offerings use each name followed by a hyphen and a verified clickable URL.
Preserve existing approved links. Keep new work in English until instructed otherwise.

On phones, align numbered offerings at one shared left edge, retaining the existing vertical gaps. Format each entry as number, name, hyphen and clickable website address. Shorten long visible URLs to their domains while preserving the complete href, readable font size and desktop layout. Avoid horizontal scrolling.

Bold only the offering name on every screen. Keep the number, separator and URL regular weight. Never center individual entries independently.

## Blog paragraph spacing
Preserve the supplied article's paragraph boundaries in individual HTML paragraphs.
Distinguish PDF line wraps and page breaks from true paragraph breaks. Keep
sentences within a paragraph together. Use the existing article paragraph spacing
and verify the rendered gaps on phones and larger screens. Do not use empty
paragraphs or repeated line breaks for spacing.


## Permanent loading and navigation protection — 2027-01-01

The owner approved this site's current implementation. Before any assignment, including routine publishing, preserve the following source and all equivalent inline sections. Do not replace, rewrite, restructure, refactor, optimize or override any of this behavior. If protected behavior must change, explain the specific change and obtain explicit owner permission for that functionality before editing it.

### Paper Trail source

`assets/site.css`, `assets/navigation-ready.js`, `assets/service-package-overviews.css`, `assets/navigation-previews.js`, `assets/presentation.css`, `assets/design.css`, `assets/design.js`, `assets/site.js`, `assets/local-review-safety.js`, `assets/english-menu-review.js`, `assets/translation-workflow/navigation.js`, `assets/translation-workflow/display.css`.

Keep the header-layout link before site.css, embedded DM Sans and Libre Caslon faces, navigation-ready parser observer, organized pt-nav, pt-header, brand-art, header-tools, language selector and translated route base. Retain mobile through 650px, desktop from 651px, the 1101px fine-pointer split and locale-specific widths. Keep home-hero sizing, media room, opening posters and video-frame sizing. Use the same shell in tools/build-blog-categories.py output.

### Rules for every page and language

- Use this site's matching approved page template and its exact shared imports, ordering, header and initialization. This applies to articles, archives, categories, services, industries, locations, resources, landing pages, translations and new sections. Preserve relative paths and file preview behavior. Do not introduce per-page loading systems, parallel navigation, competing styles or late markup replacement.
- Preserve initial paint, transitions, font loading, logo and header geometry, dropdown position and sizing, hamburger and submenu behavior, hover, focus, opening and closing, media preloads, dimensions, poster and playback, hero layout, responsive breakpoints, viewport and scroll handling and content positioning. Prevent flashes, blank screens, delayed rendering, resizing, jumps and extra animations.
- Ordinary copy, metadata, dates, destinations, approved photographs and page additions remain editable. Add links within the existing structure without changing geometry or behavior. Preserve intrinsic dimensions and responsive media attributes. Never lock whole pages. Sitemap and SEO work must leave protected code intact.
- Before staging, compare protected files and inline head, header, styles, scripts and media attributes with the private local baseline at refs/local/rendering-20270101 and the inventory in .git/rendering-20270101. Review both existing and newly generated pages. On another clone use the release commit introducing this section as the reference. Use git show to recover only approved sections, preserving unrelated edits. Never publish the local records, push the private ref, silently update the baseline or bypass hooks. Keep AGENTS.md tracked and outside the published site.
