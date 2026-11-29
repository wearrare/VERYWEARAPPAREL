#!/usr/bin/env python3
"""Generates the static HTML pages. Run from the repo root:  python3 tools/build.py
Edit copy here, run it, commit the HTML. Prices, hours, links live in config.js / products.js."""
import os, html, json, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://wearrare.github.io/VERYWEARAPPAREL/"   # if the site moves to its own domain, change this and re-run build.py + seo step
DEFAULT_OG = "images/sip-and-thrift-flyer.png"
IG, SAGE, DEPOP, VENMO = "very_wear_apparel", "sagejoygold", "illa9", "very_wear_apparel"

NAV = [("shop.html", "Shop"), ("archive.html", "The Archive"), ("stylist.html", "Stylist"),
       ("sip-thrift.html", "Sip &amp; Thrift"), ("book.html", "Book"), ("faq.html", "FAQ")]

FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%23faf8f3'/%3E%3Cpath d='M16 3l13 13-13 13L3 16z' fill='%23111'/%3E%3C/svg%3E"


def page(fname, title, desc, body, wide_title=None, og=None, ld=None, og_type="website", logo_tag="h1"):
    canon = SITE if fname == "index.html" else SITE + fname
    og_url = (og or DEFAULT_OG)
    og_url = og_url if og_url.startswith("http") else SITE + og_url
    ld_tag = "" if not ld else '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    nav = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)
    out = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Very Wear Apparel">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{og_url}">
{ld_tag}
<meta name="theme-color" content="#faf8f3">
<link rel="icon" href="{FAV}">
<link rel="stylesheet" href="styles.css?v=20261129b">
<link rel="preload" href="fonts/BigShoulders-Bold.ttf" as="font" type="font/ttf" crossorigin>
<script src="config.js"></script>
<script src="gate.js"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="strip"><div class="wrap mono"><span>Vintage curation</span><span>South Carolina &middot; Appointment-only showroom</span><span>@{IG}</span></div></div>
<header class="mast"><a href="index.html" aria-label="Very Wear Apparel home"><{logo_tag} class="logo shoulders">Very Wear Apparel</{logo_tag}></a>
<div class="sub mono mute">The Holy Haberdashery &middot; Excellently curated gems</div></header>
<nav class="nav" aria-label="Main"><div class="wrap"><ul>{nav}</ul>
<button class="bagbtn" data-open-bag>Bag (<span data-bag-count>0</span>)</button></div></nav>
<main id="main">
{body}
<section class="su" data-signup><div class="wrap"><div class="su-box">
<span class="mono mute">The Drop List</span>
<h2 class="disp" style="font-size:clamp(34px,6vw,52px);margin:8px 0 8px">First Look At New Drops</h2>
<p class="mute" style="margin:0 0 16px;max-width:46ch">New pieces, appointment openings and events, sent to your inbox before they post anywhere else.</p>
<form class="su-form" novalidate>
<input type="text" name="name" placeholder="First name" autocomplete="given-name" aria-label="First name">
<input type="email" name="email" placeholder="Email" autocomplete="email" required aria-label="Email">
<input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
<button type="submit">Join</button></form>
<p class="su-msg mono" role="status" aria-live="polite"></p>
</div></div></section>
</main>
<footer class="site"><div class="wrap">
<div class="cols">
<div><div class="shoulders" style="font-size:44px;line-height:1">Very Wear Apparel</div>
<p class="mute" style="max-width:36ch">Vintage as art. Garments and accessories with value far beyond money, curated one piece at a time.</p></div>
<div><span class="mono">Explore</span><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}<li><a href="about.html">About</a></li></ul></div>
<div><span class="mono">Elsewhere</span><ul>
<li><a href="https://instagram.com/{IG}" target="_blank" rel="noopener">Instagram @{IG}</a></li>
<li><a href="https://www.depop.com/{DEPOP}" target="_blank" rel="noopener">Depop</a></li>
<li><a href="https://venmo.com/u/{VENMO}" target="_blank" rel="noopener">Venmo @{VENMO}</a></li>
<li><a href="https://instagram.com/{SAGE}" target="_blank" rel="noopener">Personal @{SAGE}</a></li></ul></div>
</div>
<div class="fine mono mute"><span>&copy; <span data-year>2026</span> Very Wear Apparel</span><span>Every piece is one of one</span></div>
</div></footer>
<noscript><div class="notice">The shop, bag and booking need JavaScript. You can always reach Very Wear Apparel on <a href="https://instagram.com/{IG}">Instagram @{IG}</a>.</div></noscript>
<script src="products.js"></script>
<script src="app.js?v=20261129b"></script>
<script src="signup.js"></script>
<script src="music.js"></script>
</body>
</html>
"""
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(out)


def head(kicker, h, lede=""):
    return f"""<section style="padding-bottom:0"><div class="wrap">
<span class="mono mute">{kicker}</span>
<h1 class="disp h1" style="margin:10px 0 16px">{h}</h1>
{f'<p class="lede">{lede}</p>' if lede else ''}
</div></section>"""


TICK = "".join(f"{w} &nbsp;&middot;&nbsp; " for w in ["Chanel","Gucci","Christian Dior","Rick Owens","One of one","Archive pieces","Excellently curated gems","Wear it. It's rare."]) + " &nbsp; "
# ---------------------------------------------------------------- HOME
home = f"""
<section class="hero"><div class="wrap">
<span class="mono mute">Vintage curation &middot; South Carolina &middot; Appointment-only showroom</span>
<h2 class="disp h1">Not just clothes.<br>A collection.</h2>
<p class="lede">Vintage garments and accessories are art, and their value runs far past money. Very Wear Apparel is a curated archive of rare pieces you can own, wear, and keep.</p>
<div class="row" style="justify-content:center"><a class="btn" href="shop.html">Shop the collection</a><a class="btn ghost" href="book.html">Book a showroom visit</a></div>
</div></section>
<div class="ticker mono"><span>{TICK}{TICK}</span></div>

<section><div class="wrap">
<div class="sec-head"><h2 class="disp h2">Latest pieces</h2><a class="mono" href="shop.html">See everything &rarr;</a></div>
<div data-mount="featured" data-limit="3"></div>
</div></section>

<section style="padding-top:0"><div class="wrap">
<div class="sec-head"><h2 class="disp h2">Three ways in</h2></div>
<div class="grid g3">
<div class="panel"><span class="mono mute">01 / Shop</span><h3 class="disp h3">The collection</h3><p>One of one pieces, priced and ready. Add to your bag, pay with Venmo or PayPal, done.</p><a class="btn sm" href="shop.html">Shop now</a></div>
<div class="panel"><span class="mono mute">02 / Showroom</span><h3 class="disp h3">By appointment</h3><p>Private visits only, open seven days. Pick a time, browse the racks, and buy on the spot.</p><a class="btn sm" href="book.html">Book a visit</a></div>
<div class="panel"><span class="mono mute">03 / Stylist</span><h3 class="disp h3">Style with us</h3><p>Personal styling, closet edits, and sourcing from someone fluent in the houses.</p><a class="btn sm" href="stylist.html">See services</a></div>
</div></div></section>

<section style="padding-top:0"><div class="wrap">
<div class="grid g2" style="align-items:center">
<div><span class="mono mute">The name</span><h2 class="disp h2" style="margin:10px 0 16px">Very Wear Apparel.</h2>
<p class="lede">Clothes are made to be worn, and the best of them are rare. Each piece here has already lived a life. You're next in line.</p>
<p><a class="btn ghost sm" href="archive.html">Enter the Archive</a></p></div>
<div class="panel"><span class="mono mute">Invitation only</span><h3 class="disp h3">Sip &amp; Thrift</h3>
<p>An evening in the showroom with tea, drinks, and the racks. Guests are selected, then invited.</p>
<p class="mono" data-sip-date></p><a class="btn sm" href="sip-thrift.html">Request an invite</a></div>
</div></div></section>

<section style="padding-top:0"><div class="wrap">
<hr class="rule2"><p class="mono mute" style="text-align:center;margin:16px 0">Find us at pop-ups &amp; markets &middot; T-Street &middot; ThriftCon ATL &middot; NC Bazaar &middot; PunkFlea &middot; The Senate &middot; USC</p><hr class="rule2">
</div></section>
"""
page("index.html", "Very Wear Apparel | Vintage Tees and Rare Pieces, South Carolina",
     "Very Wear Apparel is a curated vintage shop in South Carolina. One-of-one vintage band, anime, movie and wrestling tees plus rare garments, shipped across the US and worldwide. Book the showroom or work with a stylist.", home,
     ld={"@context": "https://schema.org", "@type": "ClothingStore", "name": "Very Wear Apparel", "url": SITE,
         "image": SITE + DEFAULT_OG, "description": "Curated vintage clothing: one-of-one vintage tees and rare garments.",
         "address": {"@type": "PostalAddress", "addressRegion": "SC", "addressCountry": "US"},
         "sameAs": [f"https://instagram.com/{IG}", f"https://www.depop.com/{DEPOP}"]})

# ---------------------------------------------------------------- SHOP
shop = head("The collection", "Shop", "Every piece is one of one. Tap a piece for photos and details, add it to your bag, and pay with Venmo or PayPal.") + """
<section><div class="wrap"><div data-mount="shop"></div>
<p class="hint" style="margin-top:34px">Shipping, local pickup, offers and how buying works are on the <a href="faq.html">FAQ page</a>. All sales are final.</p>
</div></section>
"""
page("shop.html", "Shop | Very Wear Apparel", "Shop the Very Wear Apparel collection of rare vintage garments and accessories. One of one pieces, pay with Venmo or PayPal.", shop)

# ---------------------------------------------------------------- FAQ
faq = head("Good to know", "FAQ", "How buying works, shipping, local pickup, international orders, and what to expect from vintage and used garments.") + """
<section><div class="wrap" style="max-width:820px">
<div class="faq-sec"><h2 class="disp h3">How It Works</h2>
<details><summary>How Do I Buy A Piece?</summary><div class="ans">Tap a piece to see photos and measurements, then add it to your bag. At checkout you enter your name, email and address, and your shipping is added to the total. Then you pay with Venmo (@very_wear_apparel) or PayPal (marzsoul@yahoo.com, shows as ILLA&#39;s closet). Keep the shirt code in the payment note so we can match your payment.</div></details>
<details><summary>Is A Piece Held When It Is In My Bag?</summary><div class="ans">No. Every piece is one of one, and the first payment we receive gets it. If you pay for a piece that was already sold, we refund you in full.</div></details>
<details><summary>Can I Make An Offer?</summary><div class="ans">Yes. Tap a piece and choose Make An Offer. We reply within 24 hours. If we accept, we hold the piece for you for 24 hours so you can pay. Accepted offers are final. Shipping is added on top of the agreed price.</div></details>
<details><summary>When Do I Hear From You?</summary><div class="ans">We email you to confirm your order after your payment arrives. If you ship, your tracking number comes by email too.</div></details>
<details><summary>How Do I Pay?</summary><div class="ans">Venmo (@very_wear_apparel) or PayPal (marzsoul@yahoo.com, shows as ILLA&#39;s closet). The amount is the price of your pieces plus shipping, shown on the payment screen. Your order is not final until we confirm your payment.</div></details>
</div>
<div class="faq-sec"><h2 class="disp h3">Shipping &amp; Processing</h2>
<details open><summary>Shipping &amp; Processing</summary><div class="ans">All orders ship from South Carolina within 2 to 3 business days via tracked USPS service. Once your label is created, you will automatically receive a tracking number via email.<ul style="margin:10px 0 0;padding-left:20px"><li><strong>U.S. Shipping:</strong> <span data-cfg="us.one"></span> flat rate for 1 item | <span data-cfg="us.few"></span> flat rate for 2 or more items | Free on U.S. orders <span data-cfg="us.freeOver"></span>+.</li><li><strong>International Shipping:</strong> <span data-cfg="intl.flat"></span> flat rate worldwide. (International buyers are responsible for any local customs fees, VAT, or import duties).</li><li><strong>Local Pickup / Showroom:</strong> Prefer to pick up in Columbia, SC? <a href="book.html">Book a private showroom appointment</a> or DM <a href="https://ig.me/m/very_wear_apparel" target="_blank" rel="noopener">@very_wear_apparel</a> prior to checkout to arrange local handoff.</li></ul></div></details>
<details><summary>How Much Is Shipping In The United States?</summary><div class="ans"><span data-cfg="us.one"></span> for 1 piece and <span data-cfg="us.few"></span> for 2 or more pieces, with free shipping on orders of <span data-cfg="us.freeOver"></span> or more, paid at checkout. All orders ship from South Carolina via tracked USPS service.</div></details>
<details><summary>Is Local Pickup Available?</summary><div class="ans">Yes, and it is free for Columbia, SC and nearby towns. Choose Local Pickup at checkout and enter your town, or <a href="book.html">book a private showroom appointment</a>, or DM <a href="https://ig.me/m/very_wear_apparel" target="_blank" rel="noopener">@very_wear_apparel</a> before checkout to arrange a local handoff. After you pay, we email you to set a time and share the pickup address.</div></details>
<details><summary>How Soon Will My Order Ship?</summary><div class="ans">All orders ship from South Carolina within 2 to 3 business days via tracked USPS service. Once your label is created, you will automatically receive a tracking number via email.</div></details>
<details><summary>Can I Change My Address After I Order?</summary><div class="ans">Yes. Use the link on the thank-you screen to send your shipping details again, or <a href="https://ig.me/m/very_wear_apparel" target="_blank" rel="noopener">message us</a> before your order ships.</div></details>
</div>
<div class="faq-sec"><h2 class="disp h3">International Shipping</h2>
<details><summary>Do You Ship Internationally?</summary><div class="ans">Yes. Use the <a href="international.html">international order page</a>. International shipping is <span data-cfg="intl.flat"></span>. Choose your country and the shipping is added to your total before you pay.</div></details>
<details><summary>How Is International Shipping Priced?</summary><div class="ans">International shipping is one flat <span data-cfg="intl.flat"></span> per order, however many pieces you buy. It ships by USPS First-Class Package International Service.</div></details>
<details><summary>How Long Does It Take?</summary><div class="ans">USPS does not publish a delivery time for this service. Delivery varies by destination and is not guaranteed. Tracking is available to select countries only.</div></details>
<details><summary>Who Pays Customs, Duties And Taxes?</summary><div class="ans">International buyers are responsible for any local customs fees, VAT, or import duties. These are not included in your order total. If they are not prepaid, the buyer usually pays them before the package is delivered. Other restrictions may apply based on the destination country, and you are responsible for knowing what your country allows.</div></details>
</div>
<div class="faq-sec"><h2 class="disp h3">Authenticity Guarantee</h2>
<details><summary>Is Every Piece Authentic?</summary><div class="ans">Every garment in the Very Wear Apparel collection is 100% authentic vintage or archive, never a modern reprint or reproduction. Each piece is individually sourced, inspected for era-accurate tags, stitching, and licensing details, and documented with detailed photos and condition notes.</div></details>
</div>
<div class="faq-sec"><h2 class="disp h3">Returns &amp; Exchanges Policy</h2>
<details><summary>What Is Your Return Policy?</summary><div class="ans">Because every garment in the Very Wear Apparel archive is a curated, one-of-a-kind vintage piece, all sales are final. Vintage items naturally carry signs of age and wear, and all measurements and condition details are documented in each listing prior to purchase. If you have questions about a piece, please ask before you buy: <a href="https://ig.me/m/very_wear_apparel" target="_blank" rel="noopener">message us on Instagram</a>.</div></details>
<details><summary>Are There Any Exceptions?</summary><div class="ans"><strong>Exceptions:</strong> If an item arrives with a significant undisclosed flaw or you received the incorrect piece, please contact us within 48 hours of delivery with photos so we can make it right with a full refund. Store-credit exchanges may be considered on a case-by-case basis within 3 days of delivery; items must be unwashed, unworn, and returned in original condition with our archive tag attached at the buyer&#39;s expense.</div></details>
<details><summary>Do You Do Wholesale?</summary><div class="ans">Yes. <a href="https://ig.me/m/very_wear_apparel" target="_blank" rel="noopener">Message us on Instagram</a> for wholesale.</div></details>
</div>
<div class="faq-sec"><h2 class="disp h3">About Vintage And Used Garments</h2>
<details><summary>Every Piece Is Pre-Owned Or Vintage</summary><div class="ans">Every garment and accessory is pre-owned or vintage. Fading, small marks, stretching, pilling, soft spots, small repairs, and other signs of age are normal and part of the piece. We describe the condition and show photos of each piece, and we ask you to look closely at the photos before you buy.</div></details>
<details><summary>Sold As Is</summary><div class="ans">Pieces are sold as is, with no warranty of any kind, express or implied, including no warranty that a piece is fit for a particular purpose. Because every piece is used, it can have flaws we did not notice.</div></details>
<details><summary>Sizing And Measurements</summary><div class="ans">Vintage 1980s, 1990s, and early-2000s garments often fit differently than modern retail sizing. We provide flat pit-to-pit (chest) and collar-to-hem (length) measurements in every listing. Please compare these measurements against a favorite shirt you own rather than relying solely on the neck tag size. Measurements are taken by hand with the garment laid flat, so they can vary slightly.</div></details>
<details><summary>Colors And Photos</summary><div class="ans">Colors can look different on different screens and in different light. Photos and descriptions on this site belong to Very Wear Apparel and may not be copied or reused without permission.</div></details>
<details><summary>Care</summary><div class="ans">Please wash or clean a piece before you wear it. Vintage fabric and prints can be delicate, so check any care label that is there, and consider washing gently or taking it to a cleaner. We are not responsible for damage that happens when a piece is washed or worn.</div></details>
<details><summary>Materials And Sensitivities</summary><div class="ans">Many vintage pieces have no fabric or care label. If you have allergies or fabric sensitivities, ask us about materials before you buy.</div></details>
<details><summary>Brand Names And Authenticity</summary><div class="ans">Brand names are used only to describe a piece. Very Wear Apparel is not affiliated with, sponsored by, or endorsed by any brand named on this site. We describe each piece honestly to the best of our knowledge, but we are not brand authenticators and we do not provide authentication certificates.</div></details>
</div>
<div class="faq-sec"><h2 class="disp h3">The Fine Print</h2>
<details><summary>Your Information</summary><div class="ans">We use your name, email and address to fill your order and to contact you about it. Our Drop List emails are separate, and you can join or leave that list whenever you like.</div></details>
<details><summary>Prices And Availability</summary><div class="ans">Prices are in US dollars. Because every piece is one of one, a piece can sell before an order is finished. We can correct errors in a listing, a price, or a shipping amount, and will contact you first if your order is affected.</div></details>
<details><summary>Questions</summary><div class="ans">For any question or inquiry, <a href="https://ig.me/m/very_wear_apparel" target="_blank" rel="noopener">message us on Instagram</a> @very_wear_apparel. Last updated November 29, 2026.</div></details>
</div>
</div></section>
"""
page("faq.html", "FAQ | Very Wear Apparel", "Shipping, local pickup, international orders, offers, final sale policy, and what to expect from vintage and used garments at Very Wear Apparel.", faq)

# ---------------------------------------------------------------- INTERNATIONAL ORDER
intl = head("Outside the United States", "International Order", "Fill in your details, choose your country, and your $35 shipping is added to the total before you pay with Venmo or PayPal.") + """
<section><div class="wrap"><div data-mount="intl"></div></div></section>
"""
page("international.html", "International Order | Very Wear Apparel", "International order page for Very Wear Apparel. Choose your country, see your USPS shipping price, and pay with Venmo or PayPal.", intl)

# ---------------------------------------------------------------- ARCHIVE
archive = head("Value beyond money", "The Archive",
               "Some pieces are not for sale. They are held, studied, and shown, because a garment can be an artifact: a hand, a decade, a body that once moved through the world in it.") + """
<section><div class="wrap">
<div class="grid g2" style="margin-bottom:40px">
<div><h2 class="disp h2" style="margin-bottom:14px">Clothing as collection</h2>
<p>Price tells you what something costs. It doesn't tell you what it is. In the Archive, pieces are kept for their craft, their era, their cut, and the culture they carry, and shown the way a gallery shows a work.</p>
<p>Some archive pieces eventually find a new keeper. Most stay. Ask about any plate, which is just our word for one archive piece.</p></div>
<div><span class="mono mute">What We Look At</span>
<ul class="list" style="margin-top:12px">
<li><span>Label &amp; construction</span><span class="mono mute">01</span></li>
<li><span>Era &amp; provenance</span><span class="mono mute">02</span></li>
<li><span>Condition &amp; wear</span><span class="mono mute">03</span></li>
<li><span>Cultural weight</span><span class="mono mute">04</span></li></ul></div></div>
<div class="sec-head"><h2 class="disp h3">The plates</h2><span class="mono mute">Not for sale unless noted</span></div>
<p class="hint" style="margin:-6px 0 22px;max-width:60ch">A plate is one archive piece on its own card, like a page in an art book: a photo, its name and era. Tap a card to see more.</p>
<div data-mount="archive"></div>
</div></section>"""
page("archive.html", "The Archive | Very Wear Apparel", "Vintage clothing and accessories as an art collection with value far beyond money.", archive)

# ---------------------------------------------------------------- STYLIST
stylist = head("Services", "Stylist", "Fluent in the houses, the seasons, and the stitching. Bring a closet, an occasion, or a grail you can't find, and we'll build from there.") + """
<section><div class="wrap">
<div data-mount="services"></div>
<div class="grid g2" style="margin-top:44px">
<div class="panel"><span class="mono mute">Fluent in</span><h3 class="disp h3">The houses</h3><p>Chanel, Gucci, Christian Dior, Rick Owens, and the wider world of designer and archive fashion. Ask about a label, a season, a stitch.</p></div>
<div class="panel"><span class="mono mute">How it works</span><h3 class="disp h3">Request, confirm, meet</h3><p>Choose a service and a time on the booking page. It gets confirmed by message, then you meet at the showroom or online.</p><a class="btn sm" href="book.html">Book now</a></div>
</div></div></section>"""
page("stylist.html", "Stylist | Very Wear Apparel", "Personal styling, closet edits and sourcing from a stylist fluent in Chanel, Gucci, Dior and Rick Owens.", stylist)

# ---------------------------------------------------------------- SIP & THRIFT
sip = head("By invitation", "Sip &amp; Thrift", "An evening in the showroom. Tea, drinks, music, and racks of rare pieces, with a room of people who care what they wear.") + """
<section><div class="wrap"><div class="grid g2" style="align-items:start">
<div><img class="flyer" src="images/sip-and-thrift-flyer.png" alt="Sip and Thrift event flyer, Very Wear Apparel" loading="lazy" width="800">
<p class="hint">Flyer preview. Date and address go to invited guests.</p></div>
<div>
<span class="mono mute" data-sip-date></span>
<h2 class="disp h2" style="margin:10px 0 14px">Selected, then invited</h2>
<p>Sip &amp; Thrift is small on purpose. Guests are chosen, then invited to the showroom to shop, sip, and stay awhile. Tea and beverages are on, with non-alcoholic options always.</p>
<ul class="list" style="margin:18px 0 26px">
<li><span>First pour on arrival</span><span class="mono mute">Tea &middot; spritzes &middot; sangria</span></li>
<li><span>Racks by era and mood</span><span class="mono mute">Not by size</span></li>
<li><span>Find of the night</span><span class="mono mute">One piece, revealed</span></li>
<li><span>Guests-only pricing</span><span class="mono mute">That night</span></li></ul>
<form class="panel" data-gform="sipThrift" data-request="Sip & Thrift invite request" data-thanks="Thank you. Guests are selected and invited. If you're chosen, you'll hear from us with the date, time and address." novalidate>
<h3 class="disp h3" style="margin-bottom:14px">Request an invite</h3>
<div class="f"><label for="s-name">Name</label><input id="s-name" name="Name" type="text" required data-label="name"></div>
<div class="two"><div class="f"><label for="s-ig">Instagram</label><input id="s-ig" name="Instagram" type="text" placeholder="@" required data-label="Instagram"></div>
<div class="f"><label for="s-email">Email</label><input id="s-email" name="Email" type="email"></div></div>
<div class="two"><div class="f"><label for="s-plus">Plus one?</label><select id="s-plus" name="Plus one"><option>No</option><option>Yes</option></select></div>
<div class="f"><label for="s-drink">Drink</label><select id="s-drink" name="Drink"><option>Cocktail</option><option>Mocktail</option><option>Tea</option><option>Surprise me</option></select></div></div>
<div class="f"><label for="s-note">Anything we should know?</label><textarea id="s-note" name="Notes" placeholder="Labels you love, sizes, dietary notes..."></textarea></div>
<input class="hp" type="text" name="company" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="err" hidden></p><button class="btn" type="submit">Request invite</button></form>
</div></div></div></section>"""
page("sip-thrift.html", "Sip & Thrift | Very Wear Apparel", "An invitation-only evening of tea, drinks and rare vintage in the Very Wear Apparel showroom.", sip)

# ---------------------------------------------------------------- BOOK
book = head("Appointment only", "Book the showroom", "The showroom opens by appointment. Choose what you'd like, pick a day and time, and it will be confirmed. South Carolina based.") + """
<section><div class="wrap" style="max-width:820px"><div data-mount="booking"></div></div></section>"""
page("book.html", "Book an appointment | Very Wear Apparel", "Request a private showroom visit, styling session, closet edit or sourcing consult with Very Wear Apparel.", book)

# ---------------------------------------------------------------- ABOUT
about = head("About", "The Holy Haberdashery", "Very Wear Apparel is a South Carolina based vintage curation practice built on one belief: what we wear is art, and the best of it is worth far more than its price tag.") + f"""
<section><div class="wrap"><div class="grid g2" style="align-items:start">
<div><p>Vintage is not a trend here. It is an archive. Every piece is sourced, studied, and chosen for what it is: the hand that made it, the decade it's from, and the way it carries itself.</p>
<p>The knowledge here runs deep, especially in high fashion and designer garments from houses like Chanel, Gucci, Christian Dior and Rick Owens. That knowledge shapes what comes into the collection, how it's presented, and how the people who wear it are styled.</p>
<p>Beyond selling, there's styling, closet edits, and Sip &amp; Thrift evenings in the showroom, because clothes are better when people get to love them in the same room.</p></div>
<div class="panel"><span class="mono mute">Find Us</span>
<ul class="list" style="margin-top:12px">
<li><span>Instagram</span><a href="https://instagram.com/{IG}" target="_blank" rel="noopener">@{IG}</a></li>
<li><span>Personal</span><a href="https://instagram.com/{SAGE}" target="_blank" rel="noopener">@{SAGE}</a></li>
<li><span>Depop</span><a href="https://www.depop.com/{DEPOP}" target="_blank" rel="noopener">depop.com/{DEPOP}</a></li>
<li><span>Venmo</span><a href="https://venmo.com/u/{VENMO}" target="_blank" rel="noopener">@{VENMO}</a></li></ul>
<a class="btn sm" href="book.html">Book an appointment</a></div>
</div></div></section>"""
page("about.html", "About | Very Wear Apparel", "About Very Wear Apparel, a vintage curation practice treating clothing as art.", about)

# ---------------------------------------------------------------- LINKS (landing page for the one QR card)
LINKS = [
    ("Pay with Venmo", f"@{VENMO}", f"https://venmo.com/u/{VENMO}", True),
    ("Follow on Instagram", f"@{IG}", f"https://instagram.com/{IG}", True),
    ("Shop on Depop", f"depop.com/{DEPOP}", f"https://www.depop.com/{DEPOP}", True),
    ("Shop the collection", "One of one pieces", "shop.html", False),
    ("Book an appointment", "Open 7 days, 12 to 9:30", "book.html", False),
    ("Sip &amp; Thrift", "Request an invite", "sip-thrift.html", False),
]
rows = "".join(
    f'<a class="lk" href="{h}"{" target=\"_blank\" rel=\"noopener\"" if ext else ""}><span class="disp">{t}</span><span class="mono mute">{s}</span><span class="arrow" aria-hidden="true">&rarr;</span></a>'
    for t, s, h, ext in LINKS)
links_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Very Wear Apparel | All links</title>
<meta name="description" content="Pay, follow, shop and book with Very Wear Apparel.">
<meta name="theme-color" content="#faf8f3">
<link rel="icon" href="{FAV}">
<link rel="stylesheet" href="styles.css?v=20261129b">
<script src="config.js"></script>
<script src="gate.js"></script>
<style>
.lp {{ max-width: 520px; margin: 0 auto; padding: 28px 18px 44px; text-align: center; }}
.lp .logo {{ font-size: clamp(60px, 18vw, 96px); line-height: .9; margin: 6px 0 6px; }}
.lp .tag {{ margin-bottom: 22px; }}
.lks {{ display: grid; gap: 12px; margin-top: 8px; text-align: left; }}
.lk {{ display: grid; grid-template-columns: 1fr auto; gap: 2px 12px; align-items: center; border: 1px solid var(--ink); padding: 16px 18px; text-decoration: none; background: var(--paper); position: relative; }}
.lk::after {{ content: ""; position: absolute; inset: 4px; border: 1px solid var(--ink); opacity: .35; pointer-events: none; }}
.lk .disp {{ font-size: 28px; grid-column: 1; }}
.lk .mono {{ grid-column: 1; }}
.lk .arrow {{ grid-column: 2; grid-row: 1 / span 2; font-size: 24px; }}
.lk:hover, .lk:focus-visible {{ background: var(--ink); color: var(--paper); }}
.lk:hover .mute {{ color: #cfcabd; }}
</style>
</head>
<body>
<main class="lp">
<span class="mono mute">Vintage curation &middot; Appointment only</span>
<h1 class="logo shoulders">Very Wear Apparel</h1>
<div class="tag mono mute">The Holy Haberdashery</div>
<hr class="rule2" style="margin-bottom:20px">
<div class="lks">{rows}</div>
<p class="mono mute" style="margin-top:28px">Every piece is one of one</p>
</main>
</body>
</html>
"""
open(os.path.join(ROOT, "links.html"), "w", encoding="utf-8").write(links_html)
print("built pages")

# ---------------------------------------------------------------- PIECE PAGES, SITEMAP, ROBOTS
try:
    raw = subprocess.check_output(["node", "-e", "var window={};" + open(os.path.join(ROOT, "products.js"), encoding="utf-8").read() + ";console.log(JSON.stringify(window.WR_PRODUCTS))"])
    PRODUCTS = json.loads(raw)
except Exception as e:
    print("skipped piece pages (node needed):", e); PRODUCTS = []

def pimg(f): return f if f.startswith("http") else (f if f.startswith("images/") else "images/pieces/" + f)
def money(n): return "$" + (str(int(n)) if float(n) == int(n) else f"{n:.2f}")

# clear old generated piece pages
for fn in os.listdir(ROOT):
    if fn.startswith("piece-") and fn.endswith(".html"): os.remove(os.path.join(ROOT, fn))

urls = ["", "shop.html", "faq.html", "international.html", "archive.html", "stylist.html", "sip-thrift.html", "book.html", "about.html"]
for p in PRODUCTS:
    if p.get("status") == "archive" or p.get("category") == "Archive" or not p.get("images"): continue
    pid, name = p["id"], p["name"]
    fname = f"piece-{pid.lower()}.html"
    imgs = [pimg(i) for i in p["images"]]
    bits = [b for b in [p.get("label"), p.get("era"), ("Size " + p["size"]) if p.get("size") else None] if b]
    status = p.get("status", "available")
    avail = {"available": "https://schema.org/InStock", "sold": "https://schema.org/SoldOut", "hold": "https://schema.org/LimitedAvailability"}.get(status)
    meas = ", ".join(x for x in [f"pit to pit {p['pit']} in" if p.get("pit") else "", f"length {p['length']} in" if p.get("length") else ""] if x)
    desc = f"{name}: vintage {p.get('category','tee').rstrip('s').lower()}" + (f", {p['era']}" if p.get("era") else "") + (f", {p['label']}" if p.get("label") else "") + (f", size {p['size']}" if p.get("size") else "") + (f", {p['condition'].lower()}" if p.get("condition") else "") + (f". {meas[0].upper() + meas[1:]}" if meas else "") + (f". {money(p['price'])}" if isinstance(p.get("price"), (int, float)) else "") + ". One of one, from Very Wear Apparel in South Carolina."
    title = f"{name} | Vintage {p.get('era','')} {p.get('category','Tee').rstrip('s')} | Very Wear Apparel".replace("  ", " ")
    ld = {"@context": "https://schema.org", "@type": "Product", "name": name, "sku": pid, "image": [SITE + i if not i.startswith("http") else i for i in imgs[:6]],
          "description": desc, "category": p.get("category", "Tees")}
    if p.get("label"): ld["brand"] = {"@type": "Brand", "name": p["label"]}
    if isinstance(p.get("price"), (int, float)) and avail:
        ld["offers"] = {"@type": "Offer", "url": SITE + fname, "priceCurrency": "USD", "price": p["price"], "availability": avail,
                        "itemCondition": "https://schema.org/UsedCondition", "seller": {"@type": "Organization", "name": "Very Wear Apparel"}}
    rows = [("Label", p.get("label")), ("Era", p.get("era")), ("Size", p.get("size")), ("Condition", p.get("condition")), ("Pit to pit", f"{p['pit']} in" if p.get("pit") else None), ("Length", f"{p['length']} in" if p.get("length") else None), ("Shoulder", f"{p['shoulder']} in" if p.get("shoulder") else None), ("Sleeve", f"{p['sleeve']} in" if p.get("sleeve") else None)]
    spec = "".join(f"<dt>{k}</dt><dd>{html.escape(str(v))}</dd>" for k, v in rows if v)
    photos = "".join(f'<img src="{i}" alt="{html.escape(name)} photo {n+1}" loading="{"eager" if n == 0 else "lazy"}" style="width:100%;border:1px solid var(--ink);margin:0 0 14px">' for n, i in enumerate(imgs))
    price_html = f'<p style="font-size:24px;margin:10px 0 0">{money(p["price"])}</p>' if isinstance(p.get("price"), (int, float)) and status == "available" else f'<p class="mono mute">{ {"sold": "Sold", "hold": "On hold", "coming": "Coming soon"}.get(status, "") }</p>'
    body = f"""<section><div class="wrap"><p class="mono mute"><a href="shop.html">Shop</a> / No. {pid}</p>
<div class="piece" style="margin-top:14px"><div>{photos}</div>
<div><h1 class="disp h2">{html.escape(name)}</h1>{price_html}
<dl class="spec">{spec}</dl>
<p><a class="btn" href="shop.html#{pid}">{'Add to bag in the shop' if status == 'available' else 'Back to the shop'}</a></p>
<p class="hint">Every piece is one of one and sold as shown. US shipping is $10 for one piece, $15 for 2+, free shipping on orders $200+. International shipping is $35. Ships within 2 to 3 business days of payment. All sales are final. Details are on the <a href="faq.html">FAQ</a>.</p></div></div></div></section>"""
    page(fname, title, desc, body, og=imgs[0], ld=ld, og_type="product", logo_tag="div")
    urls.append(fname)

sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sm)
open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
print("built", len(urls), "urls in sitemap")
