# Very Wear Apparel

Storefront, archive, stylist services, Sip & Thrift invites and appointment booking for **@very_wear_apparel**. Plain HTML, CSS and JavaScript. No build tools needed to run it.

Live address (once Pages is on): `https://wearrare.github.io/verywearapparel/`

## 1. Turn the site on (one time)

1. Repo **Settings > Pages**
2. Source: **Deploy from a branch**. Branch: **main**, folder **/ (root)**. Save.
3. Wait about a minute. The address appears at the top of that page.

## 2. The files you will actually edit

| File | What it controls |
|---|---|
| `config.js` | Venmo handle, links, showroom hours, services, Sip & Thrift date, where requests are delivered |
| `products.js` | Every piece in the shop and the Archive |
| `images/pieces/` | Photos of pieces |
| `tools/build.py` | Page copy (headlines, paragraphs). Run `python3 tools/build.py` after editing, then commit the changed `.html` files |

Edit any file on GitHub with the pencil icon, then **Commit changes**. The site updates in about a minute.

## 3. Adding pieces and photos

1. Upload photos to `images/pieces/` (**Add file > Upload files**). Name them clearly, like `wr-007-front.jpg`.
2. Open `products.js`, copy the EXAMPLE block at the top, paste it at the top of the list, and fill it in.
3. Commit.

Statuses: `available` (buyable), `hold`, `sold`, `archive` (not for sale, shown in The Archive), `coming` (placeholder frame). To fill the empty frames, change `status` to `available` or `archive`, add a price and photos, and fill in the details.

Tip: crop photos to 4:5 portrait and keep each under about 500 KB so the site stays fast.

## 4. Checkout (Venmo)

Pieces go into a bag. At checkout the buyer enters details, then taps **Open Venmo**. On a phone this opens the Venmo app with the amount and note filled in. On a computer it opens his Venmo profile and shows the exact amount and note to enter. He confirms payment in the Venmo app, then arranges pickup or shipping with the buyer.

Because every piece is one of one, mark a piece `sold` in `products.js` as soon as it is paid for.

**Venmo and business sales:** Venmo has a separate business profile for sellers. Reported fees are 1.9% + $0.10 per payment received (first 30 days free). It may come with its own @username, so if he switches, update `venmo` in `config.js`.

## 5. Google booking and forms (free)

**Appointments: Google Calendar booking page**
1. Google Calendar > **Create > Appointment schedule**.
2. Set his open days and hours, the length of a visit, and a buffer between visits. Add a question or two (what are you looking for?).
3. Open **Share** and copy the booking link. If there is an Embed option, copy the address inside `src="..."` instead.
4. Paste it into `config.js` as `google.bookingUrl`, commit, and the Book page switches to his live Google calendar. Google blocks double bookings, so no two guests get the same slot.

A free Google account gets one booking page, so use one schedule with a "service" question (showroom visit, styling, closet edit, sourcing). Add an **Address** question for closet edits, since he travels to those.

**Invites: Google Form**
1. Make a form at forms.google.com for Sip & Thrift: name, Instagram, email, plus one?, drink, anything to know.
2. In the form: **Responses > bell icon > Get email notifications for new responses**.
3. **Send > the `<>` tab**, copy the address inside `src="..."`, and paste it into `config.js` as `google.forms.sipThrift`.

Until you paste links, the built-in versions of both work, and requests go to his Instagram DM (or to email if you add one in `config.js`).

## 6. Orders
When someone pays, Venmo notifies him with the amount and the note, which lists the order number and the piece numbers, for example `Order VWA-4K2QX, shirt VWA-001, VWA-004`. He messages the buyer to arrange pickup or shipping, and marks those pieces `sold` in `products.js`.

## 7. Sip & Thrift

Fill in `sipThrift` in `config.js` once the date is set. The page is built for an invitation-only event: guests request an invite, he selects who comes, and the address is shared only with those he invites.

## 8. Password entry

Turn on: `python3 tools/set_password.py "the password"` (needs Python; or send the password to whoever manages the site). It stores only a scrambled version in `config.js`. Turn off: `python3 tools/set_password.py --off`. Commit `config.js` to publish. Every page is locked, including the QR landing page (`links.html`). To leave a page open, add its file name to `gate.exempt` in `config.js`.

Honest limits: this is a front door for a static site. It keeps casual visitors out. Anyone determined can read the page files, so don't treat it as bank-grade security, and pick a password that isn't a common word.

## 9. Music

1. Upload mp3 files to the `music/` folder (keep each under about 10 MB).
2. In `config.js`, under `music.tracks`, add `{ title: "Track name", src: "music/track-name.mp3" }` for each one.
3. Commit. A small player bar appears at the bottom of every page and starts when a visitor enters. Phones sometimes block sound until one tap on the play button.

## 10. Email sign-up ("The list")

A sign-up box sits above the footer on every page. It stays hidden until `signup.action` in `config.js` has an address. Make an account with an email tool (see below), create a sign-up form there, and copy two things from its embed code: the form's `action="..."` address and the name of its email field. Paste them into `signup.action` and `signup.emailField`. Some tools also need hidden fields; paste those into `signup.extra`.

Send updates from that same tool, not from a personal inbox. It handles unsubscribe links and spam rules for you, which the law requires for marketing email.

## 11. Adding many pieces at once (the tee sheet)

1. Fill the tee spreadsheet (one row per shirt: name, label, era, tag size, condition, measurements, price, number of photos). A row needs an ID, a name and a price to go live.
2. Export it: **File > Download > Comma separated values (.csv)**.
3. Put the batch's photos in one folder. Either name them `VWA-014_1.jpg`, `VWA-014_2.jpg` (ID, underscore, photo number; 1 is the cover), or leave the phone names and set the **Photos** column: photos are handed out in ID order.
4. Check: `python3 tools/import_pieces.py sheet.csv photos-folder` shows what will happen and makes a contact sheet picture to eyeball.
5. Publish: add `--write`, then commit and push. The tool shrinks photos, makes the small grid pictures, and updates `products.js`.

Needs Python 3 with Pillow (`pip install pillow`; add `pillow-heif` for iPhone HEIC photos). Or send the CSV and the photos to whoever manages the site and they run it.

Measurements shown on each piece: pit to pit (laid flat, armpit seam to armpit seam), length (back of collar to hem), shoulder (seam to seam), sleeve (shoulder seam to cuff). Inches.

## 12. Orders, shipping and the Google Form inbox

**Shipping prices** live in `config.js` under `shipping`.
- US: `one` (1 piece), `few` (2 or more pieces) and `freeOver` (free shipping at that order total). International is one flat `intl.flat` price.
- International: each country is mapped to a USPS price group, and each group has a price for up to 1 lb (1 piece) and up to 3 lb (2 or 3 pieces). These are the USPS First-Class Package International Service retail prices from USPS Notice 123. 4 or more pieces shows "message us".
- Local pickup (free) is `shipping.pickup`. Delete that block to turn it off.
- When USPS changes its prices, update `groups` (and `us.one` / `us.few`). Delete a line from `countries` to stop shipping to a country.

**Order inbox.** `config.js` `orderForm` sends every order to a Google Form, and the Form fills a Google Sheet.
1. Make a Google Form with these short-answer fields, in this order: Order, Name, Email, Country, Shirt codes, Pieces, Shipping paid, Total, Address (paragraph), Notes (paragraph).
2. In the Form: Responses > Link to Sheets (this makes the orders spreadsheet). In Responses, turn on "Get email notifications for new responses".
3. Form menu (three dots) > Get pre-filled link. Fill every field with its own name (type "order" in Order, "name" in Name, and so on), click Get link, and copy it. The link holds each field's `entry.NNNN` number.
4. Put the form's `.../formResponse` address in `action`, the entry numbers in `fields`, and the normal public form link in `fixUrl`.

## 13. Search (SEO) and shirt pages

Every available shirt gets its own page (`piece-vwa-001.html` and so on) with its photos, details and price in a format Google reads, plus `sitemap.xml` and `robots.txt`.
After importing new shirts (section 11), run `python3 tools/build.py` and commit. That rebuilds the shirt pages and the sitemap.
The site address used in those files is `SITE` at the top of `tools/build.py`. If the site moves to its own domain, change it there and rebuild.
The password screen blocks Google. Turn it off before the drop (`python3 tools/set_password.py --off`) and then submit the sitemap in Google Search Console.
