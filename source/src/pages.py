# Content for the reading pages. Each entry: (filename, title, eyebrow, h1, toc, article_html)
# Comparison pages append a seventh meta dict. See compare.py.
from guides import COMPARE_PAGES, COMPARE_LINKS, GUIDE_DATES, SITE_UPDATED  # noqa: E402,F401

UPDATED = "19 November 2026"
PRIVACY_UPDATED = "19 November 2026"
CONTACT = "hello@thinkersandbuilders.co.uk"

PRIVACY = f"""
<p class="updated">Last updated {PRIVACY_UPDATED}</p>
<div class="summary">
  <p><strong>The short version.</strong> The Lumavu app doesn't collect anything about you, on Apple devices or on Android. There are no accounts, no ads and no analytics. It connects to Apple or Google for purchases and to whatever your playlists point to, and nothing comes to us. If you sync with iCloud on Apple devices, your playlists and lists are kept in your own iCloud account, which we can't see. On Android, everything stays on the device. This website doesn't collect anything either. The waitlist it used to have is closed: if you joined it, we keep your email address only until we've told you Lumavu is out.</p>
</div>

<h2 id="who">Who we are</h2>
<p>Lumavu is made by Thinkers &amp; Builders ("we", "us"). If you have a question about this policy or your data, email <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>

<h2 id="app">The Lumavu app</h2>
<p>This covers Lumavu on iPhone, iPad, Mac and Apple TV, and on Android phones, tablets and TVs.</p>
<h3>Playlists, accounts and servers you add</h3>
<p>When you add an Xtream Codes account, an M3U playlist, a Jellyfin or Emby server, or a guide, Lumavu stores its details on your device. On Apple devices, passwords are kept in your device's Keychain. On Android, they're sealed with a key held in the device's own secure key store. When you sign in to a Jellyfin or Emby server, the server gives Lumavu a sign-in key, which is kept the same way, and removing the playlist signs Lumavu out of the server. Lumavu connects straight from your device to those servers to fetch playlists, guides, artwork and video. We never receive these details, and we never see what you watch. The companies that run those servers have their own privacy policies, and they will see the connections your device makes to them, as with any app or website.</p>
<h3>Sample movies and series</h3>
<p>If you choose to try the sample movies and series, Lumavu plays them straight from the organisations that publish them, such as the Blender Foundation, Apple and broadcasters that stream for free. Those services see an ordinary web request from your device. Nothing else is sent.</p>
<h3>Live subtitles and translation</h3>
<p>On Apple devices, live subtitles use Apple's speech recognition and translation, running on your device. The audio and the text it produces stay on your device. The first time you use a language, its language files are downloaded from Apple.</p>
<h3>iCloud sync on Apple devices</h3>
<p>Lumavu can keep your playlists (with their logins), favourites, lists, watch progress, hidden and locked categories, extra guides and settings the same on every iPhone, iPad, Mac and Apple TV signed in to your iCloud account. Sync is part of Lumavu Pro. Once you have Pro, it's on unless you turn it off in Lumavu's settings, under iCloud. This uses Apple's iCloud storage in your own account. Apple stores it under your Apple Account, and we can't see it or get at it. Downloads, recordings and playlists imported from a file aren't synced.</p>
<p>Lumavu on Android doesn't sync, so everything stays on the device. Android and Apple devices don't share playlists, lists or purchases with each other.</p>
<h3>Parental controls</h3>
<p>If you set a PIN, Lumavu keeps only a scrambled form of it (a salted hash), never the PIN itself, along with which categories you've locked. On Apple devices these go with your other settings through iCloud if sync is on. On Android they stay on the device.</p>
<h3>Reminders, notifications and alarms</h3>
<p>Reminders for programmes are notifications scheduled on your device. On Android phones and tablets, Lumavu also shows a notification while a download or recording is saving, and sets an alarm so that a recording or reminder you've scheduled starts on time. None of this sends anything anywhere.</p>
<h3>Google TV's Continue watching row</h3>
<p>On Android TVs with Google TV, Lumavu adds films and episodes you're part way through to the TV's own Continue watching row, so you can carry on from the home screen. It takes them off when you finish them or remove the playlist. The row is part of your TV's software, and Google's own privacy policy covers how Google handles it.</p>
<h3>What stays on your device</h3>
<ul>
  <li>Recordings, and downloaded films and episodes.</li>
  <li>Playlists imported from a file.</li>
  <li>On Apple devices, everything else listed under iCloud sync, if you don't have Pro or you've turned sync off. On Android, everything.</li>
  <li>The app's logs. They stay on your device unless you choose to share them with us.</li>
  <li>Backups, which are saved as files wherever you choose. A backup includes your playlists' logins, so keep it somewhere private.</li>
</ul>
<h3>Purchases</h3>
<p>On Apple devices, Lumavu Pro is sold by Apple through the App Store. Apple handles payment and never shares your payment details with us, and the app only checks with Apple whether Pro is active on your device. Apple gives developers sales reports that don't identify you.</p>
<p>On Android, Lumavu Pro is sold by Google through Google Play. Google handles payment and doesn't share your payment details with us, and the app only checks with Google Play whether Pro is active. Google gives developers reports of orders, which we use only for our accounts and to help with refunds or problems you raise with us.</p>
<h3>Crash reports</h3>
<p>If you've chosen to share analytics with app developers in your device's settings, Apple may send us crash reports and usage figures that don't identify you. You can turn this off in Settings, under Privacy &amp; Security, Analytics &amp; Improvements.</p>
<p>On Android, if you've allowed your device to share usage and diagnostics, Google may give us crash reports and performance figures that don't identify you. Lumavu adds nothing of its own.</p>

<h2 id="site">This website</h2>
<h3>The waitlist</h3>
<p>The waitlist is closed, so the site no longer asks for an email address. If you joined it while it was open, we store your email address and the date you joined. We use it for one thing: to email you when Lumavu is available on the App Store. We don't share it with anyone or use it for marketing. Once we've sent that email, we delete the list. We rely on your consent to keep it. You can withdraw it at any time: email us and we'll take you off.</p>
<h3>Hosting</h3>
<p>The site is hosted by Cloudflare, which processes technical information such as your IP address to deliver the pages and protect them from abuse. The waitlist sign-ups are stored with Cloudflare too. The site sets no cookies, runs no analytics and loads no third-party trackers. Its fonts are served from the site itself.</p>

<h2 id="rights">Your rights</h2>
<p>Under UK data protection law you can ask us for a copy of the personal data we hold about you, ask us to correct it, or ask us to delete it. For the waitlist that's your email address and nothing more. If you email us, we keep your message and address only as long as we need them to help you. Email <a href="mailto:{CONTACT}">{CONTACT}</a> and we'll reply within a month. If you're unhappy with how we've handled your data, you can complain to the Information Commissioner's Office at <a href="https://ico.org.uk" target="_blank" rel="noopener">ico.org.uk</a>.</p>

<h2 id="children">Children</h2>
<p>Lumavu doesn't collect personal data from anyone, including children. Parents can lock categories behind a PIN in the app's settings.</p>

<h2 id="changes">Changes to this policy</h2>
<p>If we change how Lumavu or this site handles data, we'll update this page and the date at the top before the change takes effect.</p>
"""

TERMS = f"""
<p class="updated">Last updated {UPDATED}</p>
<div class="summary">
  <p><strong>The short version.</strong> Lumavu is a video player. It doesn't come with any content, so only add playlists and servers you have the right to watch. Lumavu Pro is a subscription or a one-off purchase through Apple or Google Play, and you manage it in your Apple Account or in Google Play.</p>
</div>

<h2 id="agreement">These terms</h2>
<p>These terms cover your use of the Lumavu app on iPhone, iPad, Mac and Apple TV, on Android phones, tablets and TVs, and of this website. Lumavu is made by Thinkers &amp; Builders ("we", "us"). On Apple devices they sit alongside Apple's <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" target="_blank" rel="noopener">Licensed Application End User License Agreement</a>, which also applies to apps from the App Store, and on Android alongside the <a href="https://play.google.com/about/play-terms/" target="_blank" rel="noopener">Google Play Terms of Service</a>. If they disagree, these terms apply to the extent the law, Apple and Google allow.</p>

<h2 id="content">What Lumavu is, and isn't</h2>
<ul>
  <li><strong>Lumavu is a player.</strong> It plays playlists, accounts, servers and guides that you add yourself.</li>
  <li><strong>We don't provide content.</strong> We don't sell, host, list or recommend content or playlists, and we have no connection with the people who do.</li>
  <li><strong>You're responsible for what you add.</strong> Only add sources you're allowed to watch, and follow the terms of your source. Some sources don't allow recording or downloading, for example.</li>
  <li><strong>We can't vouch for third-party streams.</strong> Their quality, availability and content are up to whoever runs them.</li>
</ul>

<h2 id="pro">Lumavu Pro</h2>
<p>Lumavu is free to use with one playlist on each device, one favourites list and the guide from yesterday to tomorrow. Lumavu Pro adds the whole week's guide with reminders and extra guides, Multiview, recordings, downloads, as many playlists and lists as you like, and sync across your Apple devices. Some of these depend on the device: recordings and downloads aren't on TVs, for example, and Lumavu on Android doesn't sync yet. Pro is available as:</p>
<ul>
  <li><strong>A monthly or yearly subscription.</strong> It renews automatically at the end of each period unless you turn off auto-renew at least 24 hours before the period ends. Payment is taken by Apple or Google when you confirm the purchase and at each renewal.</li>
  <li><strong>A free trial.</strong> The yearly plan includes 7 days free for new subscribers. Unless you cancel at least 24 hours before the trial ends, it becomes a paid yearly subscription.</li>
  <li><strong>A lifetime purchase.</strong> One payment, with no renewal.</li>
</ul>
<p>A purchase on Apple devices works on all of them signed in to the same Apple Account, and a purchase on Android works on Android devices signed in to the same Google account. A purchase on one doesn't carry over to the other. Pro isn't shared through Family Sharing or Google Play's family library. You can manage or cancel a subscription in your Apple Account settings, or in Google Play under Payments and subscriptions. Refunds are handled by Apple or Google under their own policies. Prices are shown in the app before you buy and may change. A price change won't affect a period you've already paid for.</p>

<h2 id="use">Using Lumavu fairly</h2>
<p>Please don't use Lumavu to break the law, infringe anyone's rights, try to get around the limits of an account, or take the app apart to make a competing product, except where the law allows it.</p>

<h2 id="software">Open-source software</h2>
<p>Lumavu includes open-source software, used under its own licences. Nothing in these terms limits the rights those licences give you.</p>

<h2 id="liability">If something goes wrong</h2>
<p>We want Lumavu to be reliable, but it's provided as it is, and we can't promise it will work with every source or stream. Nothing in these terms limits your rights as a consumer under the law, or our liability for death or personal injury caused by our negligence, or for fraud. Otherwise, to the extent the law allows, we aren't liable for losses caused by third-party content or services, or for losses we couldn't reasonably have foreseen.</p>

<h2 id="changes">Changes and contact</h2>
<p>We may update these terms when the app changes. We'll update the date at the top and, for significant changes, tell you in the app. These terms are governed by the law of England and Wales. If you have a question about them, email <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
"""

SUPPORT = f"""
<p class="updated">For Lumavu on iPhone, iPhone Duo, iPad, Apple TV and Android (phones, tablets and Android TV).</p>

<h2 id="start">Getting started</h2>
<ol class="steps">
  <li><span><strong>Get Lumavu.</strong> It's free on the <a href="https://apps.apple.com/app/lumavu-iptv-player/id6829302513" target="_blank" rel="noopener">App Store</a> for iPhone, iPhone Duo, iPad and Apple TV, and on <a href="https://play.google.com/store/apps/details?id=uk.co.thinkersandbuilders.lumavu" target="_blank" rel="noopener">Google Play</a> for Android (phones, tablets and Android TV). The Mac version comes next.</span></li>
  <li><span><strong>Add a playlist.</strong> Open Lumavu and choose Add playlist. Pick Xtream Codes, M3U (a link or a file), Jellyfin or Emby, and fill in the details you were given.</span></li>
  <li><span><strong>Give it a name, a colour and an icon.</strong> They show in the sidebar, which helps once you have more than one.</span></li>
  <li><span><strong>Add a guide if you need one.</strong> Xtream accounts usually bring their own. For M3U playlists, add the XMLTV link you were given, in the playlist's settings.</span></li>
  <li><span><strong>No playlist yet?</strong> Choose <em>Try sample movies and series</em> on the first screen to have a look around.</span></li>
</ol>

<h2 id="faq">Common questions</h2>
<div class="qa">
  <details><summary>Does Lumavu come with anything to watch?</summary><div class="a"><p>No. Lumavu is a player for your own playlists and servers. We don't sell or recommend playlists.</p></div></details>
  <details><summary>A stream won't play. What can I try?</summary><div class="a"><p>If the stream has more than one copy in your playlists, Lumavu moves to another copy by itself. You can also open the player's ⋯ menu and switch to the other video player, or choose a different copy. In Settings, under Video player, you can set which player Lumavu uses. If nothing plays at all, check the account is active in the playlist's details, where Lumavu shows its expiry date and how many streams it allows.</p></div></details>
  <details><summary>Why does a Multiview tile say the account is full?</summary><div class="a"><p>Each tile is its own stream, and most IPTV accounts allow only one or two at once. Lumavu plays a stream from another playlist if it has a spare connection, and starts the waiting tile by itself when another tile closes.</p></div></details>
  <details><summary>Live subtitles aren't showing</summary><div class="a"><p>Live subtitles need iOS, iPadOS, macOS or tvOS 26. The first time you pick a language, Lumavu asks to download it, and says on screen while it does. Apple TV writes subtitles but doesn't translate them.</p></div></details>
  <details><summary>Why can't I download this?</summary><div class="a"><p>Live streams can't be downloaded, and nor can links that only come as HLS (.m3u8). Downloads are part of Lumavu Pro, and on iPhone and iPad they wait for Wi‑Fi unless you allow mobile data in Settings, under Downloads. A download steps aside while you watch something from the same account, then carries on.</p></div></details>
  <details><summary>Does recording carry on when I close the app?</summary><div class="a"><p>No. Recordings run while Lumavu is open, on iPhone, iPad and Mac.</p></div></details>
  <details><summary>Can I hide categories I never watch?</summary><div class="a"><p>Yes. On any Live TV, Movies or Series page, open Choose categories. You can hide a whole language across Live TV, films and series in one tap, or a family of categories such as Sport, or single categories. You can also touch and hold a category to hide it.</p></div></details>
  <details><summary>My playlists aren't showing on my other devices</summary><div class="a"><p>Sync is part of Lumavu Pro. Check that iCloud sync is on in Lumavu's settings, under iCloud, on each device, and that they're all signed in to the same iCloud account. Playlists imported from a file stay on the device you imported them on, so if you were given a link, add that instead.</p></div></details>
  <details><summary>How does Lumavu look on iPhone Duo?</summary><div class="a"><p>With the phone closed, the outside screen shows the iPhone layout, with tabs along the bottom. Open it and the inside screen switches to the iPad layout, with your playlists in a sidebar. Anything that's playing carries on as you open or close it. It's the same app and the same purchase as on iPhone.</p></div></details>
  <details><summary>Does it work with Jellyfin and Emby live TV?</summary><div class="a"><p>Not yet. Films and series from Jellyfin and Emby work today.</p></div></details>
  <details><summary>Is there Chromecast?</summary><div class="a"><p>Not at the moment. AirPlay works from iPhone, iPad and Mac, for streams that play in Apple's player.</p></div></details>
</div>

<h2 id="pro">Lumavu Pro and purchases</h2>
<div class="qa">
  <details><summary>How do I restore Pro on a new device?</summary><div class="a"><p>Open Settings in Lumavu, choose Lumavu Pro at the top, then Restore purchases. Make sure you're signed in with the same Apple Account you bought it with.</p></div></details>
  <details><summary>How do I cancel my subscription?</summary><div class="a"><p>Subscriptions are managed by Apple. On iPhone or iPad, open Settings, tap your name, then Subscriptions. On a Mac, open the App Store, click your name, then Account Settings. Cancel at least 24 hours before the renewal date.</p></div></details>
  <details><summary>Can my family use Pro?</summary><div class="a"><p>Pro isn't shared through Family Sharing. It works on every iPhone, iPad, Mac and Apple TV signed in to the Apple Account that bought it.</p></div></details>
  <details><summary>What do I get for free?</summary><div class="a"><p>Live TV, films and series, catch-up, live subtitles, Picture in Picture and AirPlay, with one playlist on each device, one favourites list and the guide from yesterday to tomorrow. Pro adds sync across your devices, the whole week's guide with reminders and extra guides, Multiview, recordings, downloads, and as many playlists and lists as you like.</p></div></details>
  <details><summary>How do I get a refund?</summary><div class="a"><p>Apple handles refunds for App Store purchases. You can ask for one at <a href="https://reportaproblem.apple.com" target="_blank" rel="noopener">reportaproblem.apple.com</a>.</p></div></details>
</div>

<h2 id="contact">Contact us</h2>
<p>If something isn't working, tell us which device you're on and what you tried. The logs screen in Lumavu's settings can help us track it down, and it's up to you whether you share it.</p>
<div class="contact"><code id="addr">{CONTACT}</code><button type="button" id="copy">Copy</button></div>
"""

PAGES = [
    ("privacy.html", "Lumavu Privacy", "Privacy", "Privacy policy",
     [("who", "Who we are"), ("app", "The app"), ("site", "This website"), ("rights", "Your rights"), ("children", "Children"), ("changes", "Changes")], PRIVACY),
    ("terms.html", "Lumavu Terms", "Terms", "Terms of use",
     [("agreement", "These terms"), ("content", "What Lumavu is"), ("pro", "Lumavu Pro"), ("use", "Using it fairly"), ("software", "Open source"), ("liability", "If something goes wrong"), ("changes", "Changes and contact")], TERMS),
    ("support.html", "Support — Lumavu", "Support", "Help with Lumavu",
     [("start", "Getting started"), ("faq", "Common questions"), ("pro", "Pro and purchases"), ("contact", "Contact us")], SUPPORT),
    *COMPARE_PAGES,
]
