# Slide Visual Standard

Approved by Byron on 30 September 2026 after reviewing the Kick Off sample.
This standard governs visual presentation, not approval of example coaching content.
It supersedes the 29 September logo-only title and text-footer rules.

## Source of truth

Use the [shared slideshow shell](shared/README.md), reusable slide libraries, and ordered playlists.
The [library and playlist contract](README.md) defines composition.
The [presentation information design standard](../../style-guides/presentation-information-design.md) governs the communication job.
The [presentation development workflow](../../workflows/presentation-development.md) governs authoring and verification.

## Stage and typography

Center a 16:9 warm neutral slide on a dark surround when desktop space permits.
Use `#1b1f24` for the surround, `#f6f4ef` for the canvas, and white for panels.
Bundle Geist Sans and Geist Mono locally. Do not request online fonts.
Use Geist Sans for titles and body text. Use Geist Mono for compact labels.
Use blue `#326ab6` for structure, green `#54b570` for action, and orange `#a94f1f` for meaningful gaps.
Artwork may use blue `#326ab5` and green `#54b570` sparingly.
Keep headline-to-content spacing about 24 to 37 pixels on desktop.
On the desktop stage, centre the title and its content together as one block between the top of the slide and the footer, so a short slide does not leave the bottom half empty. Slides that fill the page do not move.
Supporting text uses a shared scale across card layouts, reaching 24 pixels at presentation sizes.
Type keeps its 1280 by 720 proportion up to 1920 by 1080 (25-Nov-2026). Card role labels never drop under 14 pixels.
Beside a picture (`art_side`) the ask takes about 45% of the width at 20 pixels or more. A drawing the room must read sets `art_large` and keeps the wide picture column; a names-only focus picture sets `art_small`.
Do not shrink dense-card text merely to preserve empty space.
Reference tables that hold a whole framework on one slide may drop to 13 to 18 pixels, provided they still fit at 1280 by 720.

## Opening slide

Every populated opening slide includes a relevant visual image.
Place the headline and green hairline beside the illustration on wide screens.
Stack them on a phone. Preserve readable type and the full illustration.
Keep logos in the footer rather than duplicating them in the title content.
The approved opening example shows generic figures collaborating on a shared plan.

## Footer

Place `darlison.com` at bottom left on every slide.
It links to https://www.darlison.com/ and opens in a new tab (Byron, 28-Dec-2026).
For Metronomics presentations, place the Metronomics logo at bottom right on every slide.
Use the logo instead of the words “Metronomics Coaching”.
Keep both marks quiet and clear of content and controls.
Use a white logo on the dark closing slide.
Other presentation sources can omit the Metronomics logo through playlist branding.
Do not add a second domain or the old brand-line.
On long mobile slides, the footer follows the content at the bottom of the slide.

## Illustration style

Use the approved [character reference](shared/references/character-style-reference.png).
Characters have rounded, featureless heads, neutral grey bodies, fine grey outlines, and minimal anatomy.
Avoid distinctive clothing, realistic faces, hair, gender cues, and unnecessary detail.
Use simple activity and props to communicate the slide’s point.
Keep backgrounds white or transparent. Use restrained green or blue accents.
Match the character family across all sources in a compiled presentation.
Reuse suitable approved artwork. Generate new artwork against the reference when needed.
The built-in image tool produced the approved September 30 artwork.
Nano Banana is also permitted when requested. The visual reference governs the result.
Preserve prompts, source attribution, alt text, and generated assets with the source slides.
Use native slide text for critical labels when practical.

## Content rules (Byron, 14-Nov-2026)

Learned editing the Metronomics Kick Off. They apply to every deck.

1. **Teach only what this session does.** No lines about later quarters ("confirmed at Q4", "comes later"). No slides for work the board places in a later session.
2. **The Mural board is the reference.** Every exercise slide matches an area on the client board, in its words and order. No board area, no slide.
3. **Byron's teaching wins where he has a rule.** Check his articles, other decks and the board before keeping a source deck's version.
4. **Every exercise slide says what to do.** A bare question confuses. State the action on screen in one short line.
5. **One worked example beats a step-by-step build.** Show the finished thing once, clearly.
6. **One name per idea, everywhere.** Slides, artwork and notes use the same term.
7. **Pictures fit the deck and the slide.** Use only the character style above, checked against the reference. The picture shows what the slide asks people to do. No picture beats the wrong one. When the diagram is the point, use full-width artwork (`art_full`).
8. **Show where we are.** At each new stage, show the cascade with what is done and what is next.
9. **Point at the example; don't redraw it.** To teach one part of a worked example, reuse the exact drawing, dim everything else, and add one callout. Add no boxes or new labels, and use the same words as the drawing's legend.
10. **Animate once, on arrival.** An animated SVG plays once each time its slide is reached and holds its last frame: no loops. Use `fill="freeze"`, never `repeatCount="indefinite"`, and set `"replay": true` on the artwork.
11. **Same subject, same image (Byron, 16-Nov-2026).** When two slides are about the same thing, such as the professional and personal good-news rounds, reuse the same picture. Do not invent a second scene for variety.

Learned building the Metronomics Q1 deck (Byron, 16-Nov-2026):

12. **Hold the session’s purpose until the close (Byron, 24-Nov-2026).** The “What would make today valuable?” slide shows a sticky with a question mark, so the coach’s answer does not lead the room. The close shows the coach’s purpose on the sticky, such as “Functional clarity with team accountability” at Q1, with no check mark: the team decides whether it was met.
13. **One continuing example in every deck.** Use our own subscription company everywhere: the same people, functions and numbers. Shannon's examples are a source to check against, not to copy. A person who holds two functions shows in red. The Kick Off's Function Chart and example pages are the canon for names, owners and numbers: check a later deck's example against them before adding a person or a figure (Byron, 16-Nov-2026: the Q1 Team View had invented a CEO, "Sam", where the Kick Off has Pat).
14. **Teach why, not only what.** Each part of a tool says on screen why it matters, then the question to ask. End each tool by asking what it changes: the 3HAG capabilities, the KFFM, the 1HAG and the QHAG.
15. **Build a picture before the plan it tests.** At Q1, the Market Map comes before the 3HAG pass. Its findings then test the 3HAG, the 1HAG and the QHAG.
16. **One slide per confirm pass.** At a quarterly, a BHAG, 3HAG or 1HAG pass uses its Kick Off test slide. Do not add a separate review slide.
17. **Shared notes say which session they serve.** A note that only one deck needs starts "At the Kick Off," or "At a quarterly,". Never write a slide number in a note. Name the slide instead.
18. **To check something the Kick Off taught, ask on the Kick Off's slide.** Reuse its slide by reference with a playlist `override`: a new title, one ask line (`support` on a card slide) and notes. Do not build a new grid or example. The team recognises what it agreed to, and the ask sits on top of it. The meeting check at Q1 is the model.
19. **A reused slide names its subject (Byron, 17-Nov-2026).** A slide moved out of its home section loses the slides that introduced it. Give it a title that names the thing: "Does your BHAG still hold?", not "Is the ambition clear, connected and exciting?". Use a playlist `override`.
20. **Name every label in a drawing.** A box that holds a priority says "Company priority #1" above it. A finished week says "Complete", never "Done" beside a "Done by" date. One idea keeps one word across every drawing in the deck.
21. **A path map with more than eight stages uses two rows.** One row of ten shrinks the labels below what a projector shows.
22. **A new meeting gets its own agenda slide.** Give a newly taught meeting its own agenda slide. The Q3 check asks whether each of four existing meetings works. Answer Yes or No.

Learned reviewing the Q3 deck (Byron, 23-Nov-2026):

23. **A check the team does in Metronome says so, the same way everywhere.** Start the slide's instruction line with "In Metronome: open [menu name]", then the ask. Copy the menu name exactly from Metronome's menu. Use a quarterly playlist `override` when the team checks existing work in Metronome. The Kick Off account is set up before the session ends. Use text, never a screenshot of Metronome. Full-width artwork can carry an instruction line.

Learned reviewing the Q3 deck (Byron, 24-Nov-2026):

24. **A later session checks. It does not teach again.** Once the team has the tool, one slide checks it: a title that asks, the ask on screen, and the teaching in the notes. Drop the example slide. The Function Chart check at Q2 and Q3 is the model. The session that first teaches the tool keeps its teaching slides.
25. **The check is on the screen.** A reused slide whose `override` changes only the notes still shows the old teaching. Change the title and the ask as well.
26. **Never assume where the team is.** One team arrives with the work finished, another with a draft, another with nothing. Write each slide so it is true for all three. Keep "draft", "later today" and "once we agree" off the screen.
27. **Every line on screen earns its place.** A person reading it cold must know why it is asked. Test a line before lifting it from the notes.
28. **Trace what each exercise needs.** When an exercise needs something the team must bring, an earlier session sets it as homework and this session checks it before the exercise starts. The A-Player grid needs a scorecard for every direct report, so direct reports have scorecards by Q3.
29. **Fix the pattern, not the slide.** When one slide is wrong, sweep the whole deck and its sister decks for the same fault. Bring Byron the full list before he finds the next one.
30. **A check asks whether the tool is being used, not only whether it is right.** Before removing a slide as a replay, ask what check it carries. The KFFM check walks all six levers every quarter: is each one being pushed, and what moved.
31. **Read the whole deck, then have three outsiders read it, before Byron sees it.** Read every slide in order, following the thread from each slide to the next. Then give the built deck to a cold reader, a copywriter and a visual designer who do not know what changed. Fix what they find. Bring Byron one list, with every new line marked, not one slide at a time.
32. **Measure drawing type the way it is presented.** Check the smallest label in every drawing with the sidebar hidden at 1280 by 720 and 1366 by 768. The floor is 13 pixels. A drawing inside a narrow side panel needs names only.
33. **Keep the generator with the drawing.** A drawing made by a script keeps that script in `libraries/kickoff/generators/`. A drawing with no script has to be reverse-engineered to change it. One script draws each picture, never two. Before publishing, run `source/tools/check_drawings.py`: it fails if any script would change a committed picture (25-Nov-2026).
34. **Sprint lanes: taught at Q2, one refresher at Q3, none after (Byron, 24-Nov-2026).** Every team starts sprint lanes at Q2. Do not wait a quarter. Q3 repeats one Q2 slide, "Sprint lanes are the weekly steps that deliver your QHAG.", by reference, before the team builds again. From Q4 the team has had enough exposure: no refresher.

Learned building the Q4 deck (24-Nov-2026):

35. **Sweep the notes of every reused slide.** A slide reused by reference brings its notes with it. Notes that name another session's news ("New today", the Kick Off's outcome, "the next slide shows") are wrong in the new deck. Read each reused slide's notes in the new deck's order and override the ones that no longer hold.
36. **Read the words inside every reused drawing.** A reused example can contradict the new session. The Kick Off's 1HAG example says "builds a 3HAG capability"; at the annual the team has replaced capabilities with differentiators. Where the drawing's words are wrong for the session, use a text slide or a new drawing. Do not reuse the picture.
37. **A text-only slide sets `copy_stack`.** Without it the title and lines render small in the corner. Every check slide and every plain ask slide in the quarterly decks uses it.
38. **Break a long run of text slides with a focus picture.** When several slides in a row work through the parts of one model, show the model beside each, names only, with the current part at full strength and the rest dimmed (rule 9). Three or more text-only slides in a row is the signal.
39. **A test must be answerable from what the team has.** "Does the year reach the first year of your 3HAG?" cannot be answered, because the 3HAG holds Year 3 numbers only. Before a check goes on a slide, name where each thing it compares was written down.
40. **Say where a number or a plan comes from before asking for it.** When an earlier step produced the numbers (the forecast before the 1HAG targets), the ask says "take the numbers from", not "what are". A cold reader starts from scratch otherwise.
41. **One picture shows position, and its stops are real (Byron, 25-Nov-2026).** The flow map is the only picture that shows where the team is in the session. Do not put a second position picture, such as the vertical planning chain, beside a check slide: two styles on consecutive slides are jarring. Name every stop for what the team works on there (3HAG, 1HAG, QHAG), never for a grouping the slides do not use (Plan). Each stop sits directly in front of the slides it names. The chain stays only where it teaches a level for the first time.
42. **When a comment exposes a flaw in the flow, lay out the whole stretch first.** List every slide from the stop before to the stop after, with what each picture shows, and make one considered change. Do not patch one slide at a time while the reviewer is reading.
43. **A return visit says validate (Byron, 25-Nov-2026).** When a later session comes back to something the team already set (Core Purpose, Profit per X, the BHAG at the annual), the stop title and the first line of each slide say the team is validating it, not creating it from scratch. A blind write is still fine, as long as the slide then brings the current answer back to compare.
44. **Read a slide before recommending its removal.** Open the slide as the deck renders it, with its playlist override. Do not judge it by its name. On 25-Nov-2026 the six BHAG tests were nearly cut because the slide was described from memory as a repeat.
45. **No term before its slide, and no board words (Byron, 25-Nov-2026).** A slide does not name a concept the team has not been taught yet (differentiators, before their own section). Only the agenda may name what is coming. Say what the team does in plain words: "Show your answers", not "Reveal", which is the board's private mode. Before publishing, search the compiled deck for each taught term and confirm its first use is on or after its teaching slide.
46. **A tool the team builds gets its steps, not only its picture.** Show how the team makes it, one step to a slide, and end on the finished example. When Byron has already drawn the tool, on the strategy site or elsewhere, open his drawing first and match its look.
47. A slide that carries the point of a section says what the thing is for, in its title. A title that only tells the team where to start is a stage direction. Before Byron sees such a slide, send its words to a copywriter and its picture to a designer, and rework it once from both.
48. On a path map, every step behind the current one is marked done. A step left unmarked reads as a mistake.
49. A page the team fills in is filled in its own order, top to bottom. If one block needs an exercise first, run the exercise before the page starts. Do not leave the page and come back to it.
50. A drawing of white space is white, and it follows one rule the coach can say in a sentence. Here: the gap between the company and its best competitor. Before the 3HAG line is drawn, the company’s line is today’s. Once it is drawn, it is the 3HAG line.
51. Check slides that sit together share one layout. When one check shows the example of its tool, the others show theirs. The Function Chart check (rule 24) keeps its card grid: it is the model for a check that asks four questions of a chart the team has open.
52. A "Next" slide ties the step to the one before it. Its title says why the next step follows, in the words the team just used, not only the name of the next tool.

Learned reviewing Q4 Day 2 (27-Nov-2026):

53. **A slide that asks the team to open something carries its link (Byron, 27-Nov-2026).** When a slide asks the team to open a sheet, template, article or prompt, it carries a clickable link with the name of the thing. It also carries the QR code where the team opens it on their own devices. Surveys and assessments the coach sends, and books, are named without a link (Byron, 27-Nov-2026). The standard card is the name, the QR code and the link under it, as on the Q3 slide "Score your company and your competitors." When the picture needs the full width, the card gets its own slide just before it, and the picture slide keeps the link under the picture, as on the Q4 slide "The Attribution Map template, if you need it." When a slide reuses a picture from the session that introduced the thing, bring the link with it: reuse copies the picture, not the card. Q4 slides 39 and 40 reused the Q3 Attribution Map pictures and shipped with no link to the sheet.

## Slides that stand alone (Byron, 28-Dec-2026)

Learned building the AI-first deck. They apply most to decks people open without a coach.

- **Say who does each step.** Name the CEO, each leader or the whole team on the slide.
- **Keep the CEO's own work apart from the company's.** Don't mix them in one list of steps. When the leaders follow the same steps as the CEO, say so.
- **Explain every name.** Say who a person or company is where it first appears.
- **Lead from one slide to the next.** Read the titles in order, without the notes. Each one should follow from the one before.
- **Look again after every wording change.** Rebuild the deck, run the size checks and look at each changed slide. Longer text can clip or leave one word alone on a line.

## Layouts

- `title`: opening headline and relevant illustration.
- `comp-story`: one idea with a human scene or simple supporting panel. With `art_full`, add `art_fit` for a short, wide drawing such as a stage map, so its panel hugs the drawing instead of filling the slide.
- `comp-causal`: a connected sequence of panels, with clearly visible blue arrows.
- `comp-decision`: two choices or a bounded set of up to four cards.
- `comp-rule`: a concise closing takeaway on a dark blue background.
- `about-timeline`: a presenter introduction. Name, role and intro on the left; a scrolling list of dated moments on the right. The row in focus grows its photo, logo or illustration under its text. Real mouse movement, wheel, keys and touch move the focus. After 5 seconds idle the list tours itself at 3.5 seconds per row and loops. Wheel and scroll keys inside the list never change slides.
- `comp-attempts`: up to four numbered attempt cards, each with a year, heading, support and outcome. Failed attempts carry an orange top border and outcome. One card may be the win, filled blue.
- `comp-figure`: one inline SVG figure from the library, styled with the shell's `fig-*` classes. Scripts, event handlers, styles and references are refused.

## Sequences, cards, and emphasis

Anything ordered runs green to blue: `#54b570`, `#4ca282`, `#438f93`, `#3b7da5`, `#326ab6`.
Use the full five for the BHAG to sprint lane cascade. For fewer steps, use green first and blue last.
Cards share one shape: white panel, thin border, 4-pixel top border in the sequence colour, and a numbered blue badge before the heading.
Bullets use green markers. Put the key term in bold blue.
Define a term with a hover box on the term itself, never a side panel. Use the source's wording word for word.
Open the hover box downward when the term sits near the top of the slide.
For each tool introduced, inspect the shared teaching slides. Select the definition, worked example and exercise that let participants use the tool in the room. Record the named sources and any material omissions in the ledger. When the room needs a framework to answer a question, teach it first.

Speaker notes hold the full explanation of the slide, in Byron's words, complete enough to draft an article from (Byron, 22-Nov-2026). Anything that must happen in the room goes on the slide, not in the notes. No sources or credits in the notes; keep them in the source records. Put session-specific cues and the named coach reference to the tool's shared Instructions on [coach.darlison.com](https://coach.darlison.com) after the narration in separately labelled paragraphs, with the Instructions reference as its own labelled item. Verify the reference from the notes panel. The coach uses the site to prepare. CEOs can complete the session without visiting it.
EOA Meeting 4's `deck.css` in coaching-slides is the reference implementation until these patterns move into the shared shell.

Composition badges stay hidden in audience view.
Use `?review=template` to show them during template editing.
Preserve the approved hierarchy and whitespace when adapting content.

## Responsive behaviour and controls

Desktop uses the centered 16:9 stage.
Small or short screens use naturally scrolling slides with readable text.
Stack cards on narrow phones. Keep all content reachable without horizontal scrolling.
Do not compress a desktop slide into an unreadable phone thumbnail.
Vertical touch gestures scroll; horizontal swipes move between slides.
Offer visible previous/next controls and a slide count on small screens.
Keep tap targets at least 44 pixels and the menu clear of slide content.
Use the sidebar as a drawer below 1180 pixels. Keep its selected slide visible.
On small screens, the menu button and the controls share one solid toolbar at the bottom. Nothing floats over the slide.
On a small screen, tapping a drawing opens a zoom view inside the deck, with a Close button. Never open artwork in a new page.
Photos and the deck QR code do not zoom and never stand taller than the screen.
Definition boxes stay inside the screen: on small screens they open as a sheet above the toolbar.
Controls never hide on a touch screen.
Desktop controls stay quiet until approached or focused.
Support arrow keys, Home/End, N for notes, S for sidebar, and F for full screen.
Honor reduced-motion preferences.
In full screen, remove sidebar space and center the content.
On exit, restore the prior sidebar choice and preserve the selected slide.

## Verification before adoption

Check every populated slide for clipping, overlap, readable hierarchy, and artwork loading.
Inspect settled rendered screenshots, including the full content of scrolling phone slides.
Check these ten sizes:

- 1686 × 1267, owner desktop
- 1920 × 1080, full HD
- 1440 × 900, wide desktop
- 1366 × 768, projector
- 1280 × 720, presentation
- 1280 × 900, a laptop window with the sidebar open (28-Dec-2026: text cut off here and nowhere else)
- 1024 × 768, tablet landscape
- 768 × 1024, tablet portrait
- 390 × 844, phone portrait
- 844 × 390, phone landscape

Exercise navigation, touch-friendly controls, notes, full-screen entry/exit, and resizing.
Compile a playlist that reuses sources from different libraries.
Verify that artwork, notes, ordering, and provenance survive compilation.
A token check alone is not a visual pass.
Browser-sized phone checks do not establish physical-device compatibility.
Check the two phone sizes with device emulation (touch and a mobile viewport), not a narrow desktop window.
Drawings fill their panel. Their smallest type follows the reference-table floor above; the 16-Nov-2026 record lists two that do not yet meet it.
Keep a clear gap, at least 12 pixels, between content and the footer logo.
Test the last text line of every stacked-copy slide against the footer at 1440 × 900 with the sidebar open. A slide can fit the browser pane and still clip there (Q2, 17-Nov-2026).
A hover definition must show in full: hover each underlined term and read the whole box.

## Sharing

Keep editable source in GitHub. Share HTML presentations through the established hosting route.
Source libraries and the compiler live in this repository under `source/`.
Public copies can be published through `coaching-slides` GitHub Pages after separate publication approval.
A saved source change affects future builds; already-published decks change only after rebuilding and publishing.
