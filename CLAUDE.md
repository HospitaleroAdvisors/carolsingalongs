# carolsingalongs.org

Static directory of carol sing-along events in Windsor, Ontario. Hosted on GitHub Pages (`CNAME` = carolsingalongs.org). Run by Steve Grubich. No build step: plain HTML/CSS/JS, one file per year.

## Files
- `index.html` is the **current year** page (2026). Header, FAQ dropdowns interleaved with event cards, a welcome box, About This Guide, footer. Current order: header, "What is a carol sing-along?" dropdown, event cards (date order) with the "What do you get out of a sing-along?" dropdown and the Lessons & Carols dropdowns placed between them, the welcome card ("More December 2026 carol sing-alongs are being added...") sitting just above the Vineyard card, About This Guide, footer. **For 2027:** when the new year's page launches with few or no events, the welcome card goes at the TOP of `index.html`, directly under the header and above the first dropdown, and moves down into the card list as events fill the page (Steve's rule: an event card first is better once there are events). As more events are added, keep the dropdowns and welcome box spread between cards rather than bunched together.
- `archive.html` is the **archive index**: a table with one row per year (Year | Carol Sing-Along Listings Directory | Carol Crawl-ogue Dispatches), newest first, linked from every footer. Add a row each autumn.
- `2025.html` is the archived directory of last year. Has a banner at the top linking back to `index.html`. Treat as frozen; only fix real errors.
- `images/<year>/` holds flyers (`images/2025/`, `images/2026/`). Reference them with relative paths, e.g. `images/2026/Name.jpg`. Never embed base64 images.
- Social preview images live in the root, one per year: `og-image-2026.jpg` (used by `index.html`; 1200x630, green background, year in the title, Buddy quote) and `og-image.jpg` (the 2025 version, used by `2025.html`). Each year needs a new file with a new name, because Facebook caches preview images by URL.
- Every page's CSS is inline in its own `<head>`. There is no shared stylesheet, so a style change must be made in each page that needs it.

## How we work (important)
- **Never push to `main`.** Make a branch, commit, push, and open a pull request. Steve reviews and merges. Opening a PR with `gh pr create` fails here (GraphQL blocked); use `gh api repos/HospitaleroAdvisors/carolsingalongs/pulls -f title=... -f head=BRANCH -f base=main -F body=@file`.
- **Batch events**: when Steve gives several events at once, put them in one PR. One event = one PR is fine when urgent.
- Steve supplies event text and flyer images in chat. Save each flyer to `images/<year>/` with a descriptive filename (e.g. `Church_Name_Event_Dec_14.jpg`), and use the first line of the PR body to list the events added.
- Event outreach to hosts is handled separately in Claude Chat; don't draft campaigns here unless asked.
- After editing, open the page in headless Chromium (Playwright is installed) at desktop (1200px) and phone (390px) widths: confirm no console errors, no broken images, and that every dropdown opens.
- Don't invent event details. If a time, address or link is missing, ask or use "Date TBA".

## Event cards
Put cards in **date order**, between the header and "About This Guide", with the dropdowns and welcome box interspersed (see Files). Pick the layout that fits the flyer; copy from `2025.html` for exact markup.

1. **Portrait flyer (side by side)**: `<div class="event-card riverside-event">` with `.event-content` (title, date, location, optional `.event-description`, optional `.social-media-link`) and `.event-flyer` (flyer in `<a target="_blank">`).
2. **Landscape flyer**: `<div class="event-card">` with `.event-title-outside` and a `.event-table` (`.text-column` + `.flyer-column`).
3. **No flyer**: `<div class="event-card">` with `.event-title`, `.event-date-time`, `.event-location`, optional description and link.

Conventions:
- Title: `Event Name @ Venue`.
- Date line: `📅 Sun, Dec 7, 2026 • 5:30 PM - 7:30 PM`. Location line: `📍 Street address, Windsor, ON`.
- Link button text: "Event details on Facebook" or "Event details on website". Omit if there's no link.
- Alt text on flyers describes the event.
- Decorative dividers: the Buddy "New York City" quote sits between the Grace Bible and Malden Road cards, the participation note between the Vineyard and Grace Cafe cards, and the Buddy/Jovie quote between the Grace Cafe and St. Matthew's cards. As events are added, move them or add separators so no more than about two cards run in a row.
- If a link goes to a performer's or organization's page rather than an event page, label the button for what it is (e.g. "His Sinatra on Facebook"), not "Event details".
- **Flyer pending:** if a host has confirmed but the flyer isn't ready, use the table layout with `<div class="flyer-pending">Flyer Pending</div>` in place of the flyer link/image. When the flyer arrives, swap in the `<a><img></a>` and delete the placeholder.
- Mention audience singing in the description only when Steve confirms it.
- **Exceptions that are not sing-alongs** (for example the Dec 25 Rector's Christmas Dinner at St. Matthew's, which Steve listed as a good community event): end the description with an italic note in a separate `<p class="event-description">`, in Steve's wording ("Please note: this event is not a carol sing-along. It's an exceptional social experience gift on Christmas Day."). For any future exception, ask Steve for the wording.
- **"From Steve" note:** a short personal comment from Steve inside a card, as `<p class="steve-note"><strong>From Steve:</strong> ...</p>`. Used on the Grace Bible and Vineyard cards to describe what the 2025 edition of the service was like. Only use Steve's own words; don't write one for him.

## Dispatches: the 2026 Carol Sing-Along Crawl-ogue
Steve writes a first-person "dispatch" about events he attends, usually the day after. They live in `crawl-ogue-2026/` (series index at `crawl-ogue-2026/index.html`, one page per dispatch, e.g. `crawl-ogue-2026/festival-of-carols.html`). Series title: "2026 Carol Sing-Along Crawl-ogue" (the hyphen is deliberate), subtitle "Steve's travelogue through Windsor's carol sing-alongs".

- **Steve writes the text; paste it in as he wrote it.** Keep his ellipses, CAPS emphasis, parentheses and asides. Do not smooth, shorten or rewrite. Sign-off is "SG". Typos may be flagged, not silently fixed.
- **The course (a v1 outline, not a rule):** hook; how he found it; setting and why it matters; the people (first names only, plus one detail each); the turn (surprise, digression, stumped moment); the closing detail or callback; optional "join us at the next stop" box linking to the next event's card; sign-off. Skip or reorder gates freely. Typical length 300 to 600 words.
- **Photos:** `images/2026/crawl-ogue/<dispatch-name>/`. Only web-sized copies go in this public repo, never originals. Prepare each with `python3 tools/prep_photo.py INPUT OUTPUT.jpg` (fixes rotation, shrinks to 1600px, and strips hidden location/camera data). Each photo gets alt text and a caption ending in a credit line ("Photo: The Salvation Army South Windsor Citadel", "Photo: Steve Grubich"). Do not use someone else's photo until Steve confirms the owner approved it; photos of identifiable people need their approval too. Never push an unapproved photo, even to a draft branch (the repo is public): keep it local and out of git until Steve confirms. Artwork or product images (for example the Otter Steve sweater) need the artist's permission and a credit.
- **Layout parts:** cream `.top-links` box at the top, with "Carol Crawl-ogue Home" on the left and "Carol Sing-Along Event Listings" on the right (the right link always goes to the root `index.html`, which is the current year's page; no year in the label); body with inline photos (`.dispatch-photo.full` for wide photos, `.dispatch-photo.photo-right.desk-only` to float a portrait photo beside the text on desktop, `.photo-pair` for two portrait photos side by side). For a photo that sits in a different place on phones, use a desktop copy plus a `.dispatch-photo.mobile-only` copy (both `loading="lazy"`; the hidden one is not downloaded): the Otter Steve photo floats inside the first paragraph on desktop (`.inline-photo` span, starting at the Vickie sentence) and sits after the paragraph on phones; the tuba duo floats before its paragraph on desktop and sits after it on phones; after the sign-off, `.dispatch-nav` with an "All Dispatches" button on the left and a "Next Dispatch" button on the right (a grey `.nav-disabled` span until the next dispatch exists, then a link); a green `.join-card` ("Interested in joining us for a carol sing-along? Here's a link to the event list. Hope to see you there!", styled like the Buddy quote); a cream `.signup-box` (a "Get Carol Sing-Along News" button to the Google Form, `https://forms.gle/MCgEjxTn9TTep8746`, plus Steve's email address beside it; the form's responses go to Steve's own Google Sheet and he manages the list by hand, emailing it by BCC with a "reply 'unsubscribe'" line). The shared footer also has a small "Want to know about event and dispatch updates? Get Carol Sing-Along News" line linking to the same form (one name for the form everywhere). Index cards carry the event flyer as a thumbnail. The closing line of a dispatch names the next dispatch ("Next dispatch: ...") and becomes a link when that article is posted.
- **Publishing a dispatch:** (1) remove `<meta name="robots" content="noindex">` from the page (the template carries it so unfinished pages are not indexed); (2) point og:image/twitter:image at the dispatch's lead photo (web-sized, ideally 1200x630); (3) add its card to `crawl-ogue-2026/index.html` and link previous/next dispatches; (4) add a "Read Steve's Crawl-ogue dispatch" button (`social-media-link` style) to the event's card on `index.html`; (5) link the Crawl-ogue from the 2026 page once there is a published dispatch.
- Naming people: first names only, with a short description. Steve's dispatches do not need hosts' approval, but he offers hosts a preview or a confirmation when their photos are used.

## Open items (update as they close)
- **Roseland-Trinity dispatch (Sun Dec 6 event):** Steve is writing it. When it arrives: new page `crawl-ogue-2026/roseland-trinity.html` copied from the Festival dispatch, a card on `crawl-ogue-2026/index.html` (newest first), a "Read Steve's Crawl-ogue dispatch" button on the Roseland card in `index.html`, turn the Festival dispatch's "Next Dispatch" span (and the "Next dispatch: ..." closing sentence) into links, and activate "Next Dispatch" on the new page only when a later one exists. Photos need the owner's approval before they are pushed.
- **Visiting choir (Windsor Seventh-day Adventist Church choir, performing at several churches):** Steve emailed the church on Dec 4 to ask whether the programs include all-hands singing, and has had no reply. Treat it as dropped unless they answer; list nothing without Steve's confirmation that the audience sings.
- **Facebook preview images:** each dispatch has its own (`og-crawl-ogue-<dispatch>.jpg`) and the Crawl-ogue home has `og-crawl-ogue-home-2026.jpg` (the same gathering photo with the series subtitle; swap in a better photo as dispatches arrive). After ANY new or changed preview image goes live, Steve runs the Facebook Sharing Debugger (developers.facebook.com/tools/debug/) on the page address and clicks Scrape Again until the image shows, before sharing. The "fb:app_id missing" warning is harmless; ignore it.
- Preview image recipe: 1200x630, a green header band reading "2026 Carol Sing-Along Crawl-ogue" (subtitle: the dispatch name or the series line) over a cleared photo; see `og-crawl-ogue-festival-of-carols.jpg`. Files live in the repo root.

## Recurring hosts (watch for them next year)
- **Malden Road Gospel Hall (LaSalle):** hosts its "Tidings of Comfort and Joy" Christmas Program and Dinner every year on a Sunday in mid-December (2026 was the 4th annual; they moved from Wyandotte & Partington in Windsor to LaSalle in 2023). Program (per the church's message to Steve): traditional carols sung together, a Sunday School presentation, a Gospel message, then a free dinner at 1 PM; attending is free. Watch for their flyer in 2027.

## Keep as-is
- **One footer on every page** (the home page, the Crawl-ogue home and every dispatch): the green footer with "Comments • Questions • email", the organizer invitation, and a centered `.footer-nav` line: "Carol Sing-Along Event Home • Carol Crawl-ogue Home • Browse the Archive". Change it in all pages together, including `archive.html` (link prefixes differ: `../` on Crawl-ogue pages). The "Browse the Archive" link is the permanent home of the archive link, so the welcome box can move or be removed later without losing it. (`2025.html` keeps its own footer.)
- The design (colors, fonts, rounded cards), the Buddy Hobbs header quote, the FAQ dropdowns, the "About This Guide" box, and the footer with carolsingalong@gmail.com.
- The "Lessons & Carols Service: What is it?" dropdown appears directly above each Lessons & Carols card (currently Emmanuel United on Dec 13 and St. Mary's on Dec 20), so readers who land on a later listing see it. If an earlier Lessons & Carols event is ever added, move the first copy above it.
- The accordion script at the bottom of each page (event delegation, sizes panels with `scrollHeight`) and the CSS that hides closed panel borders. Don't go back to inline `onclick`.

## When the first 2026 event is added
Done: the welcome box now has no heading and reads "More December 2026 carol sing-alongs are being added...", with the "Browse the 2025 Directory" button and organizer email. Steve kept the "December" framing even though the first event is Nov 29. Propose any further wording changes in chat first and wait for his approval.

## Rolling over to a new year (each autumn)
1. Copy the finished `index.html` to `<year>.html` and add the "return to current year" banner (copy it from `2025.html`). Update its title and og:url.
2. Move that year's flyers to `images/<year>/` and fix the `<img>` paths.
3. Make a new `og-image-<newyear>.jpg` and point `index.html`'s og:image/twitter:image at it. Reset `index.html` to the new year: new title/h1/meta, remove event cards, restore the welcome card at the top of the page (directly under the header, above the first dropdown), point its welcome-box archive button at the previous year's page (or at `archive.html`), and add an empty `images/<newyear>/.gitkeep`.
4. Update `archive.html`: the finished year's row now links to its own page (`<year>.html`) instead of `index.html`, and add a row for the new year (with its Crawl-ogue folder, e.g. `crawl-ogue-<newyear>/`).

## Contact
Event organizers submit to carolsingalong@gmail.com.
