# Comparison and alternative pages. Facts about other apps come only from their
# official sites or App Store listings, cited in the copy.

STORE = "https://apps.apple.com/app/lumavu-iptv-player/id6829302513"
PLAY = "https://play.google.com/store/apps/details?id=uk.co.thinkersandbuilders.lumavu"

CTA = f'''<p class="cta-row"><a class="cta" href="{STORE}" target="_blank" rel="noopener">Download on the App Store</a><a class="cta" href="{PLAY}" target="_blank" rel="noopener">Get it on Google Play</a></p>'''

TRY_APPLE = f'<a href="{STORE}" target="_blank" rel="noopener">Try Lumavu on the App Store</a>'
TRY = f'<a href="{STORE}" target="_blank" rel="noopener">Try Lumavu on the App Store</a> or <a href="{PLAY}" target="_blank" rel="noopener">on Google Play</a>'

ALSO = """
<h2 id="also">Other comparisons</h2>
<ul class="also-list">
  <li><a href="lumavu-vs-tivimate.html">Lumavu vs TiviMate</a> — a player for iPhone, iPhone Duo, iPad, Apple TV and Android, if you use TiviMate on Android TV</li>
  <li><a href="best-jellyfin-player-apple-tv.html">Jellyfin players for Apple TV</a> — Swiftfin, Infuse and Lumavu</li>
  <li><a href="iptv-smarters-alternative.html">An IPTV Smarters alternative</a> — for iPhone, iPhone Duo and Apple TV</li>
  <li><a href="best-iptv-player-iphone-duo.html">Best IPTV player for iPhone Duo</a> — watching on the inner and outer screens</li>
</ul>
"""

TIVIMATE = f"""
<p class="updated">A comparison of two IPTV players. TiviMate facts are taken from <a href="https://tivimate.com/" target="_blank" rel="noopener">tivimate.com</a>. Lumavu facts are taken from the <a href="{STORE}" target="_blank" rel="noopener">App Store listing</a> and this site.</p>
<div class="summary">
  <p><strong>The short version.</strong> TiviMate is an IPTV player for Android TV. It is not available on iPhone, iPhone Duo, iPad or Apple TV. Lumavu is a player for the same kind of playlist — an M3U link or an Xtream Codes login — on iPhone, iPhone Duo, iPad and Apple TV, and on Android (phones, tablets and Android TV). Neither app includes anything to watch. You bring the playlist or account you already have.</p>
</div>

<h2 id="apple">Does TiviMate run on Apple TV or iPhone?</h2>
<p>No. TiviMate's own website says the app is intended for Android TV devices, is not optimised for phones and tablets, and is installed from Google Play or by sideloading an APK. There is no official TiviMate app on the App Store.</p>
<p>If you have arrived from a page offering "TiviMate for iOS", a TiviMate IPA, or TiviMate for Apple TV, that is not TiviMate. Those pages are often misleading.</p>

<h2 id="purpose">What the two players are for</h2>
<p>Both are players for a playlist or account you already have. TiviMate's site is clear that it is a player and doesn't supply anything to watch. Lumavu works the same way: it is a player only, and does not sell or include anything to watch.</p>
<p>TiviMate is built around a television with a remote, on Android TV. Lumavu is built for iPhone, iPhone Duo, iPad, Apple TV and Android (phones, tablets and Android TV), including the Siri Remote on Apple TV.</p>

<h2 id="compare">How they compare</h2>
<div class="cmp-wrap">
<table class="cmp">
  <thead>
    <tr><th scope="col"></th><th scope="col">TiviMate</th><th scope="col">Lumavu</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">Platforms</th><td>Android TV, from Google Play or an APK, according to the official site</td><td>iPhone, iPhone Duo, iPad, Apple TV (iOS, iPadOS and tvOS 18 or later) and Android (phones, tablets and Android TV)</td></tr>
    <tr><th scope="row">What you add</th><td>A playlist from your IPTV service, according to the official site</td><td>An M3U playlist, an Xtream Codes login, or a Jellyfin or Emby server</td></tr>
    <tr><th scope="row">Anything to watch included</th><td>No</td><td>No</td></tr>
    <tr><th scope="row">Catch-up, favourites, search, parental controls, recording, Multiview, several playlists</th><td>All listed on the official site</td><td>Catch-up where the source offers it, favourites, search, and a PIN lock on categories. Recordings, Multiview (up to four at once) and extra playlists are part of Lumavu Pro. Recordings run on iPhone and iPad while the app is open</td></tr>
    <tr><th scope="row">TV guide</th><td>Not spelled out on the homepage we used</td><td>Reads the guide from your playlist or server. The free app shows yesterday to tomorrow; Pro unlocks the whole week, with reminders</td></tr>
    <tr><th scope="row">Account, ads, tracking</th><td>Not stated on the official homepage</td><td>No account, no ads, no tracking. The App Store privacy label says data is not collected</td></tr>
  </tbody>
</table>
</div>
<p>TiviMate also sells a Premium upgrade, including a lifetime option for up to five devices, according to its website. We have not used a Premium price here, because the public homepage does not list one clearly.</p>

<h2 id="fit">When Lumavu is a good fit</h2>
<p>Lumavu is worth a look if you already use TiviMate on Android TV and want a player for the same playlist on an iPhone, iPhone Duo, iPad or Apple TV, or if your screens are Apple to begin with. Lumavu is also on Google Play for Android phones, tablets and Android TV. One Lumavu Pro purchase covers the Apple devices on the same Apple Account; Android purchases are made through Google Play.</p>
<p>It also connects to a Jellyfin or Emby server for films and series. Live TV from those servers is not available in Lumavu yet.</p>
<p>On Android TV, TiviMate is its own app, and Lumavu is on Google Play for Android TV too. The two can sit side by side, each with the same playlist.</p>

<h2 id="price">What Lumavu costs</h2>
<p>Lumavu is free to use with one playlist on each device, one favourites list, and the guide from yesterday to tomorrow. Lumavu Pro adds sync across your devices, the whole week's guide, Multiview, recordings, downloads, and as many playlists as you like. In the UK, Pro is £2.99 a month, £19.99 a year (with seven days free for new subscribers) or £49.99 once. The App Store shows the price in your own currency.</p>
{CTA}

<h2 id="faq">Questions</h2>
<div class="qa">
  <details><summary>Is there an official TiviMate app for Apple TV or iPhone?</summary><div class="a"><p>No. TiviMate's website says the app is intended for Android TV and is installed from Google Play or as an APK. There is no official TiviMate app on the App Store.</p></div></details>
  <details><summary>Will my existing playlist work in Lumavu?</summary><div class="a"><p>If you have an M3U playlist or an Xtream Codes login, add it in Lumavu the same way you would in any other player. Lumavu doesn't include anything to watch, and it doesn't receive your playlist: the details stay on your device.</p></div></details>
  <details><summary>Does Lumavu work on Android TV?</summary><div class="a"><p>Yes. Lumavu is on Google Play for Android (phones, tablets and Android TV), as well as on iPhone, iPhone Duo, iPad and Apple TV. If you already use TiviMate on Android TV, you can keep it there and use Lumavu on your other devices, or try Lumavu on Android TV too.</p></div></details>
  <details><summary>Does Lumavu include anything to watch?</summary><div class="a"><p>No. It is a player for the playlist or server you already have.</p></div></details>
</div>
{ALSO}
<p class="note">TiviMate is a trademark of its owner. Lumavu is not affiliated with, endorsed by or connected to TiviMate. Lumavu is a player only: it does not include or sell anything to watch. Apple, iPhone, iPhone Duo, iPad, Apple TV and App Store are trademarks of Apple Inc. Android, Android TV and Google Play are trademarks of Google LLC.</p>
"""


SMARTERS = f"""
<p class="updated">Smarters Player Lite facts are taken from its <a href="https://apps.apple.com/us/app/smarters-player-lite/id1628995509" target="_blank" rel="noopener">US App Store listing</a> by WHMCS SMARTERS. Lumavu facts are taken from the <a href="{STORE}" target="_blank" rel="noopener">App Store listing</a> and this site.</p>
<div class="summary">
  <p><strong>The short version.</strong> IPTV Smarters is a name many people are given when they first set up a player. On the App Store, the official app from WHMCS SMARTERS is called Smarters Player Lite, for iPhone, iPad and Apple TV. Lumavu is a different player for the M3U playlist or Xtream Codes login you already have: no ads, no account, no tracking. Neither app includes anything to watch.</p>
</div>

<h2 id="smarters">What Smarters Player Lite is</h2>
<p>According to its App Store listing, Smarters Player Lite is a media player that supports M3U and JSON playlists, among other formats. It is free to download, with in-app purchases, and is listed for iPhone, iPad and Apple TV. The listing states that it contains advertising, and the privacy label says usage data may be used to track you across apps and websites owned by other companies. It requires iOS 15.6 or later, and tvOS 12 or later.</p>
<p>The listing is also clear that it is a standalone player and does not provide, host or sell any media.</p>
<p>Other apps use a similar name, which can make the App Store search confusing. This page compares Lumavu with the official Smarters Player Lite listing, not with every similarly named app.</p>

<h2 id="why">Why people look for an alternative</h2>
<p>People usually want a player that takes the same kind of playlist, without ads, and that feels comfortable on Apple TV as well as on the phone. Lumavu is built for that: no account, no ads, no tracking, and one app for iPhone, iPhone Duo, iPad and Apple TV.</p>
<p>Lumavu does need a newer system version — iOS 18, iPadOS 18 or tvOS 18 or later. If your device cannot update that far, Smarters Player Lite may still run, because its listing goes back to iOS 15.6 and tvOS 12.</p>

<h2 id="compare">How Lumavu compares</h2>
<div class="cmp-wrap">
<table class="cmp">
  <thead>
    <tr><th scope="col"></th><th scope="col">Smarters Player Lite</th><th scope="col">Lumavu</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">Devices</th><td>iPhone, iPad and Apple TV, according to the listing</td><td>iPhone, iPhone Duo, iPad and Apple TV</td></tr>
    <tr><th scope="row">What you add</th><td>M3U and JSON playlists, as listed</td><td>M3U playlists, Xtream Codes logins, and Jellyfin or Emby servers</td></tr>
    <tr><th scope="row">Anything to watch included</th><td>No</td><td>No</td></tr>
    <tr><th scope="row">Ads and tracking</th><td>The listing says it contains advertising. The privacy label lists usage data that may be used to track you</td><td>No ads, no tracking, no account. The App Store privacy label says data is not collected</td></tr>
    <tr><th scope="row">System version</th><td>iOS 15.6 or later, tvOS 12 or later</td><td>iOS 18, iPadOS 18 or tvOS 18 or later</td></tr>
    <tr><th scope="row">Price</th><td>Free, with a "Buy Premium Version" in-app purchase listed at $1.99 on the US App Store</td><td>Free with one playlist per device. Pro is £2.99 a month, £19.99 a year or £49.99 once in the UK</td></tr>
  </tbody>
</table>
</div>
<p>We have not listed guide or catch-up features for Smarters Player Lite, because the App Store description we used does not spell them out clearly.</p>

<h2 id="move">Moving your playlist</h2>
<p>If you already have an M3U link, paste it into Lumavu. If you have an Xtream Codes server address, username and password, add those instead. Nothing has to be exported from another player. The details stay on your device, in the Keychain where a password is needed, and Lumavu does not receive them.</p>
<p>Lumavu Pro can then keep that playlist, your favourites and where you left off the same on every iPhone, iPhone Duo, iPad and Apple TV signed in to your iCloud account.</p>
{CTA}

<h2 id="price">What Lumavu costs</h2>
<p>The free app includes live TV, films and series, catch-up, live subtitles, Picture in Picture and AirPlay, with one playlist on each device and the guide from yesterday to tomorrow. Pro adds sync, the whole week's guide, Multiview, recordings, downloads, and as many playlists as you like. Subscriptions renew until you cancel them in your Apple Account settings. One purchase covers all your Apple devices on the same Apple Account.</p>

<h2 id="faq">Questions</h2>
<div class="qa">
  <details><summary>Is Lumavu the same as IPTV Smarters?</summary><div class="a"><p>No. Lumavu is a separate app from Thinkers &amp; Builders. It is not affiliated with IPTV Smarters or WHMCS SMARTERS.</p></div></details>
  <details><summary>Will the playlist I used in Smarters work in Lumavu?</summary><div class="a"><p>If you have the M3U link or the Xtream Codes login, add it in Lumavu. Lumavu doesn't include anything to watch, and it doesn't need an export from another player.</p></div></details>
  <details><summary>Does Lumavu have ads?</summary><div class="a"><p>No. There are no ads, no account and no tracking.</p></div></details>
  <details><summary>Does Lumavu include anything to watch?</summary><div class="a"><p>No. It is a player for the playlist or server you already have.</p></div></details>
</div>
{ALSO}
<p class="note">IPTV Smarters and Smarters Player Lite are names used by WHMCS SMARTERS and related products. Lumavu is not affiliated with, endorsed by or connected to them. Lumavu is a player only: it does not include or sell anything to watch. Apple, iPhone, iPhone Duo, iPad, Apple TV and App Store are trademarks of Apple Inc. Android, Android TV and Google Play are trademarks of Google LLC.</p>
"""


