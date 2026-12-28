# Awesome Stash Plugins [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of plugins for [Stash](https://stashapp.cc), the self-hosted organizer for adult media, grouped by what they do. Abandoned and unavailable plugins are left out.

[<img src="assets/open-list.svg" alt="Search, filter and sort the list" width="400" height="56">](https://dirtyground3.github.io/awesome-stash-plugins/)

Linked pages contain adult content.

## Install a plugin

1. In Stash, open **Settings > Plugins > Available Plugins**.
2. Select **Add Source** and paste the plugin's source URL. To get it, copy the **Source** link in the tables below.
3. Open the new source, tick the plugin and select **Install**.

Plugins from `stashapp.github.io/CommunityScripts` are in the **Community (stable)** source, which Stash includes by default.

Plugins can read and change your whole library, and nobody reviews every release. Back up your database in **Settings > Tasks** before you install one that edits metadata or files.

## Contents

<!-- toc:start -->
- [Interface](#interface)
  - [Full redesigns](#full-redesigns)
  - [Themes](#themes)
  - [Cards and pages](#cards-and-pages)
  - [Navigation and settings](#navigation-and-settings)
- [Watching](#watching)
  - [Feeds](#feeds)
  - [Several videos at once](#several-videos-at-once)
  - [Scene player](#scene-player)
  - [Images, galleries and manga](#images-galleries-and-manga)
  - [Interactive toys](#interactive-toys)
  - [Subtitles and translation](#subtitles-and-translation)
- [Finding something to watch](#finding-something-to-watch)
  - [Recommendations from your library](#recommendations-from-your-library)
  - [Downloading and importing](#downloading-and-importing)
- [Ratings and stats](#ratings-and-stats)
  - [Ranking and rating](#ranking-and-rating)
  - [Statistics](#statistics)
  - [Achievements and challenges](#achievements-and-challenges)
- [Metadata](#metadata)
  - [AI tagging and face recognition](#ai-tagging-and-face-recognition)
  - [Tags](#tags)
  - [Performers](#performers)
  - [Scene details](#scene-details)
  - [Markers](#markers)
  - [Studios, groups and galleries](#studios-groups-and-galleries)
- [Files and maintenance](#files-and-maintenance)
  - [Renaming and moving](#renaming-and-moving)
  - [Duplicates and cleanup](#duplicates-and-cleanup)
  - [Scheduling and monitoring](#scheduling-and-monitoring)
- [More plugins](#more-plugins)
  - [Making clips and compilations](#making-clips-and-compilations)
  - [Plex, Jellyfin and Emby](#plex-jellyfin-and-emby)
  - [Privacy](#privacy)
- [Apps and userscripts](#apps-and-userscripts)
  - [Phone, tablet and TV apps](#phone-tablet-and-tv-apps)
  - [VR](#vr)
  - [Web apps, servers and integrations](#web-apps-servers-and-integrations)
  - [Userscripts](#userscripts)
<!-- toc:end -->
- [How plugins are chosen](#how-plugins-are-chosen)
- [Contributing](#contributing)

Each table is sorted by GitHub stars. Many plugins share a repository, and stars count for the whole repository, so those plugins show the same number. A dash means there are no stars because the code isn't on GitHub.

<!-- list:start -->
## Interface

### Full redesigns

These replace or restyle the whole interface, so pick one.

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Stash UI](https://discourse.stashapp.cc/t/stash-ui/17496) | Replaces the whole web interface with a faster one: hover previews, a new player and bulk editing. Classic Stash stays one click away.<br>[Source](https://anonym88312.github.io/stash-pmv-plugins/index.yml) · [Code](https://github.com/anonym88312/stash-pmv-plugins/tree/main/plugins/stashui) | [anonym88312/stash-pmv-plugins](https://github.com/anonym88312/stash-pmv-plugins) | 15 | Dec&nbsp;2026 |
| [Valkyr UI](https://discourse.stashapp.cc/t/valkyr-ui/6453) | Modular redesign with a detailed settings menu, so you can turn on only the parts you want.<br>[Source](https://valkyr-js.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/Valkyr-JS/stash-plugins/tree/main/plugins/valkyr-ui) | [Valkyr-JS/stash-plugins](https://github.com/Valkyr-JS/stash-plugins) | 10 | Mar&nbsp;2026 |
| [Modern UI](https://discourse.stashapp.cc/t/modern-ui/20865) | Gives the standard interface a cleaner, app-like look that works well on phones.<br>[Source](https://opensourceluffy.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/OpenSourceLuffy/stash-plugins/tree/main/plugins/ModernUI) | [OpenSourceLuffy/stash-plugins](https://github.com/OpenSourceLuffy/stash-plugins) | 7 | Dec&nbsp;2026 |

### Themes

Themes change colors and layout but keep Stash's own pages. Use one at a time.

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Minimal](https://discourse.stashapp.cc/t/theme-minimal/1421) | Pared-back community theme.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/themes/Theme-Minimal) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Oct&nbsp;2026 |
| [ModernDark](https://discourse.stashapp.cc/t/theme-moderndark/1423) | Classic community dark theme.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/themes/Theme-ModernDark) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [Plex](https://discourse.stashapp.cc/t/theme-plex/1426) | Makes Stash look like Plex.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/themes/Theme-Plex) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Oct&nbsp;2026 |
| [Pornhub](https://discourse.stashapp.cc/t/theme-pornhub/1428) | Black and orange theme modeled on the site.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/themes/Theme-PornHub) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Oct&nbsp;2026 |
| [Glassy](https://discourse.stashapp.cc/t/glassy-a-window-to-your-collection/118) | Theme with translucent, glass-like panels.<br>[Source](https://serechops.github.io/Serechops-Stash/index.yml) · [Code](https://github.com/Serechops/Serechops-Stash/tree/main/themes/Glassy/Glassy%20-%20A%20Window%20to%20Your%20Collection) | [Serechops/Serechops-Stash](https://github.com/Serechops/Serechops-Stash) | 102 | Oct&nbsp;2025 |
| [Onyx](https://discourse.stashapp.cc/t/onyx/4122) | Material Design 3 dark theme with animated cards and a built-in theme switcher.<br>[Source](https://serechops.github.io/Serechops-Stash/index.yml) · [Code](https://github.com/Serechops/Serechops-Stash/tree/main/themes/ONYX) | [Serechops/Serechops-Stash](https://github.com/Serechops/Serechops-Stash) | 102 | Oct&nbsp;2025 |
| [Dope Theme](https://discourse.stashapp.cc/t/dope-theme/4442) | Simple dark theme.<br>[Source](https://dopeniko.github.io/stash-scripts/main/index.yml) · [Code](https://github.com/dopeniko/stash-scripts/tree/main/plugins/themeDope) | [dopeniko/stash-scripts](https://github.com/dopeniko/stash-scripts) | 5 | Dec&nbsp;2025 |
| [Refract Theme](https://discourse.stashapp.cc/t/refract-theme/7183) | Liquid-glass look with frosted panels, a floating navbar and a configurable accent color.<br>[Source](https://ordureconnoisseur.github.io/plugins/main/index.yml) · [Code](https://github.com/ordureconnoisseur/stash-refract) | [ordureconnoisseur/stash-refract](https://github.com/ordureconnoisseur/stash-refract) | 5 | Dec&nbsp;2026 |
| [Senpai Theme](https://discourse.stashapp.cc/t/senpai-theme/6037) | Modular theme that restyles several popular plugins to match.<br>[Source](https://raw.githubusercontent.com/Servbot91/Sakotos-Stash-Repo/main/plugins/manifest.yml) · [Code](https://github.com/Servbot91/Sakotos-Stash-Repo/tree/main/plugins/Senpai%20Stash%20Theme/plugins/SenpaiV1) | [Servbot91/Sakotos-Stash-Repo](https://github.com/Servbot91/Sakotos-Stash-Repo) | 4 | Jun&nbsp;2026 |
| [Dracula](https://discourse.stashapp.cc/t/dracula/1788) | The well-known Dracula color scheme for Stash.<br>[Source](https://uncertainmongoose.github.io/dracula-for-stash/index.yml) · [Code](https://github.com/UncertainMongoose/dracula-for-stash/tree/main/themes/dracula) | [UncertainMongoose/dracula-for-stash](https://github.com/UncertainMongoose/dracula-for-stash) | 3 | Oct&nbsp;2025 |
| [Sticky](https://discourse.stashapp.cc/t/sticky/18938) | Dark streaming-app look with a phone-friendly layout, clearer tags and easier navigation.<br>[Source](https://stickystash.github.io/Sticky/index.yml) · [Code](https://github.com/StickyStash/Sticky) | [StickyStash/Sticky](https://github.com/StickyStash/Sticky) | 2 | Nov&nbsp;2026 |
| [Flexoki Theme](https://discourse.stashapp.cc/t/flexoki-theme/18469) | Warm ink-and-paper dark theme based on the Flexoki palette.<br>[Source](https://allisless0.gitlab.io/stash-plugins/main/index.yml) · [Code](https://gitlab.com/allisless0/stash-plugins/-/tree/main/plugins/Flexoki) | [allisless0/stash-plugins](https://gitlab.com/allisless0/stash-plugins) | – | Dec&nbsp;2026 |
| [Juicy](https://discourse.stashapp.cc/t/theme-juicy/18565) | Pink, playful theme with sticker-style icons and heart ratings.<br>[Source](https://stash.candyboudoir.com/index.yml) · [Code](https://git.candyboudoir.com/CandyBoudoir/candyboudoir/src/branch/main/plugins/juicy/src) | [CandyBoudoir/candyboudoir](https://git.candyboudoir.com/CandyBoudoir/candyboudoir) | – | Nov&nbsp;2026 |
| [Overclock](https://discourse.stashapp.cc/t/theme-overclock/18934) | Acid-yellow and cyan heads-up-display theme.<br>[Source](https://stash.candyboudoir.com/index.yml) · [Code](https://git.candyboudoir.com/CandyBoudoir/candyboudoir/src/branch/main/plugins/overclock/src) | [CandyBoudoir/candyboudoir](https://git.candyboudoir.com/CandyBoudoir/candyboudoir) | – | Nov&nbsp;2026 |

### Cards and pages

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Hot Cards](https://discourse.stashapp.cc/t/hot-cards/1380) | Highlights cards that have a chosen tag or pass a rating threshold.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/hotCards) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [Thumbnail Previews](https://discourse.stashapp.cc/t/thumbnail-previews/1947) | Shows preview videos, images and gallery covers on cards.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/ThumbPreviews) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Aug&nbsp;2026 |
| [Video Banner](https://discourse.stashapp.cc/t/video-banner/1927) | Plays random preview clips in detail page banners.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/VideoBanner) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [Overlay-info](https://discourse.stashapp.cc/t/overlay-info/1602) | Shows more details on the scene card overlay.<br>[Source](https://feederbox826.github.io/plugins/main/index.yml) · [Code](https://github.com/feederbox826/plugins/tree/main/plugins/overlay-info) | [feederbox826/plugins](https://github.com/feederbox826/plugins) | 41 | Apr&nbsp;2026 |
| [Card Eye Candy](https://discourse.stashapp.cc/t/card-eye-candy/4023) | Adds a 3D tilt effect to cards.<br>[Source](https://codddarrr.github.io/stashapp-plugins-repo/main/index.yml) · [Code](https://github.com/codddarrr/stashapp-plugins-repo/tree/main/plugins/card-eye-candy) | [codddarrr/stashapp-plugins-repo](https://github.com/codddarrr/stashapp-plugins-repo) | 14 | Oct&nbsp;2025 |
| [Valkyr Scene Cards](https://discourse.stashapp.cc/t/valkyr-scene-cards/106) | Customizable redesign of the scene cards.<br>[Source](https://valkyr-js.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/Valkyr-JS/stash-plugins/tree/main/plugins/ValkyrSceneCards) | [Valkyr-JS/stash-plugins](https://github.com/Valkyr-JS/stash-plugins) | 10 | Dec&nbsp;2025 |
| [O Stickers](https://discourse.stashapp.cc/t/o-stickers/7287) | Puts stickers on cards based on O count.<br>[Source](https://rollainkraus.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/RollainKraus/stash-plugins/tree/main/plugins/OStickers) | [RollainKraus/stash-plugins](https://github.com/RollainKraus/stash-plugins) | 9 | Jul&nbsp;2026 |
| [Scene Thumbnails](https://discourse.stashapp.cc/t/scene-thumbnails/13756) | Adds a thumbnail drawer to scene and gallery cards.<br>[Source](https://706f726e6163636f756e74.github.io/stashapp-plugins/main/index.yml) · [Code](https://github.com/706f726e6163636f756e74/stashapp-plugins/tree/main/plugins/SceneThumbnails) | [706f726e6163636f756e74/stashapp-plugins](https://github.com/706f726e6163636f756e74/stashapp-plugins) | 0 | Aug&nbsp;2026 |
| [Tag Candy](https://discourse.stashapp.cc/t/tag-candy/18984) | Adds glossy sticker icons to tags that don't have an image.<br>[Source](https://stash.candyboudoir.com/index.yml) · [Code](https://git.candyboudoir.com/CandyBoudoir/candyboudoir/src/branch/main/plugins/tagcandy/src) | [CandyBoudoir/candyboudoir](https://git.candyboudoir.com/CandyBoudoir/candyboudoir) | – | Nov&nbsp;2026 |

### Navigation and settings

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [External Links Enhanced](https://discourse.stashapp.cc/t/external-links-enhanced/584) | Adds icons for more sites to external links.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/externalLinksEnhanced) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [RandomButton](https://discourse.stashapp.cc/t/randombutton/1809) | Jumps to a random scene, image, performer, studio, group, tag or gallery.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/StashRandomButton) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [StashNotifications](https://discourse.stashapp.cc/t/stashnotifications/870) | Shows a badge when plugins or scrapers have updates, and updates them from there.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/stashNotifications) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [Rebrand](https://discourse.stashapp.cc/t/rebrand/1603) | Shows a name of your choice in place of "Stash".<br>[Source](https://feederbox826.github.io/plugins/main/index.yml) · [Code](https://github.com/feederbox826/plugins/tree/main/plugins/rebrand) | [feederbox826/plugins](https://github.com/feederbox826/plugins) | 41 | Mar&nbsp;2026 |
| [DiceR](https://discourse.stashapp.cc/t/dicer/5721) | Randomizer that doesn't repeat an item until it has shown them all.<br>[Source](https://raw.githubusercontent.com/Servbot91/Sakotos-Stash-Repo/main/plugins/manifest.yml) · [Code](https://github.com/Servbot91/Sakotos-Stash-Repo/tree/main/plugins/DiceR/plugins/DiceR) | [Servbot91/Sakotos-Stash-Repo](https://github.com/Servbot91/Sakotos-Stash-Repo) | 4 | Aug&nbsp;2026 |
| [Collapsable Plugin Settings](https://discourse.stashapp.cc/t/collapsable-plugin-settings/18298) | Tidies the plugin settings page with collapsible sections and clearer switches.<br>[Source](https://jacksyy420.github.io/Stash-Plugins/index.yml) · [Code](https://github.com/Jacksyy420/Stash-Plugins/tree/main/Plugins/collapsible-plugin-settings) | [Jacksyy420/Stash-Plugins](https://github.com/Jacksyy420/Stash-Plugins) | 2 | Dec&nbsp;2026 |

## Watching

### Feeds

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [scrollFeed](https://discourse.stashapp.cc/t/scrollfeed/6160) | Scrolling feed of clips from your favorite markers.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/mobileWallLayout) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2026 |
| [Stash TV](https://discourse.stashapp.cc/t/stash-tv/3627) | Swipe through scenes and markers in a vertical, TikTok-style feed using your saved filters. Based on Stash Reels, with more features.<br>[Source](https://stashplugins.lewd.toys/stable/index.yml) · [Code](https://github.com/secondfolder/stash-tv) | [secondfolder/stash-tv](https://github.com/secondfolder/stash-tv) | 19 | Dec&nbsp;2026 |
| [RedTok](https://discourse.stashapp.cc/t/redtok/18516) | Brings RedGifs into Stash as a swipeable feed and saves clips to your library.<br>[Source](https://anonym88312.github.io/stash-pmv-plugins/index.yml) · [Code](https://github.com/anonym88312/stash-pmv-plugins/tree/main/plugins/redtok) | [anonym88312/stash-pmv-plugins](https://github.com/anonym88312/stash-pmv-plugins) | 15 | Dec&nbsp;2026 |
| [Stash Reels](https://discourse.stashapp.cc/t/stash-reels/1555) | Vertical, TikTok-style feed based on your saved filters. Stash TV grew out of it.<br>[Source](https://valkyr-js.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/Valkyr-JS/stash-plugins/tree/main/plugins/StashReels) | [Valkyr-JS/stash-plugins](https://github.com/Valkyr-JS/stash-plugins) | 10 | Feb&nbsp;2026 |
| [Binge](https://discourse.stashapp.cc/t/binge/14283) | Turns your library into a social app, with reels, stories, performer profiles and suggestions for new scenes.<br>[Source](https://ordureconnoisseur.github.io/plugins/main/index.yml) · [Code](https://github.com/ordureconnoisseur/binge) | [ordureconnoisseur/binge](https://github.com/ordureconnoisseur/binge) | 6 | Dec&nbsp;2026 |
| [StashGifs](https://discourse.stashapp.cc/t/stashgifs/4259) | Endless looping feed of your markers and scenes, built for phones.<br>[Source](https://surging9143.codeberg.page/index.yml) · [Code](https://github.com/evolite/stashgifs/tree/master/stashgifs) | [evolite/stashgifs](https://github.com/evolite/stashgifs) | 4 | Dec&nbsp;2026 |
| [TV Guide](https://discourse.stashapp.cc/t/tv-guide/17858) | Turns your library into always-on TV channels, with a program guide.<br>[Source](https://hippochapel.github.io/hippo-stash-plugins/main/index.yml) · [Code](https://github.com/hippochapel/hippo-stash-plugins/tree/main/plugins/TVGuide) | [hippochapel/hippo-stash-plugins](https://github.com/hippochapel/hippo-stash-plugins) | 1 | Oct&nbsp;2026 |

### Several videos at once

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Media Storm](https://discourse.stashapp.cc/t/media-storm/17497) | Live collage of random images and videos that can follow the beat of a song.<br>[Source](https://anonym88312.github.io/stash-pmv-plugins/index.yml) · [Code](https://github.com/anonym88312/stash-pmv-plugins/tree/main/plugins/mediaStorm) | [anonym88312/stash-pmv-plugins](https://github.com/anonym88312/stash-pmv-plugins) | 15 | Dec&nbsp;2026 |
| [DirtyMultiscreen](https://discourse.stashapp.cc/t/dirtymultiscreen/20573)&nbsp;† | Plays any list of scenes or markers in a custom grid, with drag and drop, per-screen queues and a hands-free TV mode.<br>[Source](https://dirtyground3.github.io/dirty-plugins/main/index.yml) · [Code](https://github.com/dirtyground3/dirty-plugins/tree/main/plugins/DirtyMultiscreen) | [dirtyground3/dirty-plugins](https://github.com/dirtyground3/dirty-plugins) | 0 | Dec&nbsp;2026 |
| [Stash Multiview](https://discourse.stashapp.cc/t/stash-multiview/6943) | Queue scenes from any page and play up to 16 in a minimal grid.<br>[Source](https://ordureconnoisseur.github.io/plugins/main/index.yml) · [Code](https://github.com/ordureconnoisseur/plugins/tree/main/plugins/multiView) | [ordureconnoisseur/plugins](https://github.com/ordureconnoisseur/plugins) | 0 | Dec&nbsp;2026 |

### Scene player

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [VideoScrollWheel](https://discourse.stashapp.cc/t/videoscrollwheel/1336) | Changes volume or seeks with the mouse wheel.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/VideoScrollWheel) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [Skip-intro](https://discourse.stashapp.cc/t/skip-intro/128) | Skips known studio and network intros.<br>[Source](https://feederbox826.github.io/plugins/main/index.yml) · [Code](https://github.com/feederbox826/plugins/tree/main/plugins/skip-intro) | [feederbox826/plugins](https://github.com/feederbox826/plugins) | 41 | Mar&nbsp;2026 |
| [Floating Scene Player](https://discourse.stashapp.cc/t/floating-scene-player/3786) | Keeps the video in a floating window while you browse.<br>[Source](https://codddarrr.github.io/stashapp-plugins-repo/main/index.yml) · [Code](https://github.com/codddarrr/stashapp-plugins-repo/tree/main/plugins/floating-scene-player) | [codddarrr/stashapp-plugins-repo](https://github.com/codddarrr/stashapp-plugins-repo) | 14 | Oct&nbsp;2025 |
| [Stream Queue](https://discourse.stashapp.cc/t/stream-queue/4295) | Builds playlists for external players such as VLC.<br>[Source](https://codddarrr.github.io/stashapp-plugins-repo/main/index.yml) · [Code](https://github.com/codddarrr/stashapp-plugins-repo/tree/main/plugins/stream-queue) | [codddarrr/stashapp-plugins-repo](https://github.com/codddarrr/stashapp-plugins-repo) | 14 | Nov&nbsp;2025 |
| [Stash Open Media Player (fork)](https://discourse.stashapp.cc/t/stash-open-media-player-fork/5053) | Opens scenes in an external player, with support for network shares.<br>[Source](https://dogmadragon.github.io/7dJx1qP-stash-plugins/main/index.yml) · [Code](https://github.com/DogmaDragon/7dJx1qP-stash-plugins/tree/main/plugins/stashOpenMediaPlayer) | [DogmaDragon/7dJx1qP-stash-plugins](https://github.com/DogmaDragon/7dJx1qP-stash-plugins) | 11 | Jul&nbsp;2026 |
| [Sprite Tab](https://discourse.stashapp.cc/t/sprite-tab/5587) | Adds a tab with the scene's full sprite sheet.<br>[Source](https://hippochapel.github.io/hippo-stash-plugins/main/index.yml) · [Code](https://github.com/hippochapel/hippo-stash-plugins/tree/main/plugins/SpriteTab) | [hippochapel/hippo-stash-plugins](https://github.com/hippochapel/hippo-stash-plugins) | 1 | Aug&nbsp;2026 |
| [Theater Mode](https://discourse.stashapp.cc/t/theater-mode/5921) | Adds a full-width button like YouTube's theater mode.<br>[Source](https://hippochapel.github.io/hippo-stash-plugins/main/index.yml) · [Code](https://github.com/hippochapel/hippo-stash-plugins/tree/main/plugins/TheaterMode) | [hippochapel/hippo-stash-plugins](https://github.com/hippochapel/hippo-stash-plugins) | 1 | Mar&nbsp;2026 |
| [Auto Seek](https://discourse.stashapp.cc/t/auto-seek/20813) | Uses a small local AI model to find where the action starts and skip the intro.<br>[Source](https://mrx-31415.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/mrx-31415/stash-auto-seek/tree/main/auto-seek) | [mrx-31415/stash-auto-seek](https://github.com/mrx-31415/stash-auto-seek) | 0 | Dec&nbsp;2026 |
| [External Player Launcher](https://discourse.stashapp.cc/t/external-player-launcher/12206) | Launches external players from scene cards and scene pages.<br>[Source](https://esumaka.github.io/stash-plugin-repo/main/index.yml) · [Code](https://github.com/esumaka/stash-plugin-repo/tree/main/plugins/external-player-launcher) | [esumaka/stash-plugin-repo](https://github.com/esumaka/stash-plugin-repo) | 0 | Dec&nbsp;2026 |
| [Quick Tools](https://discourse.stashapp.cc/t/quick-tools/16573) | Keyboard and mouse shortcuts for ratings, markers, tags and queue navigation.<br>[Source](https://allisless0.gitlab.io/stash-plugins/main/index.yml) · [Code](https://gitlab.com/allisless0/stash-plugins/-/tree/main/plugins/QuickTools) | [allisless0/stash-plugins](https://gitlab.com/allisless0/stash-plugins) | – | Dec&nbsp;2026 |

### Images, galleries and manga

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [imageGalleryNavigation](https://discourse.stashapp.cc/t/imagegallerynavigation/1857) | Moves between a gallery's images from the image page.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/imageGalleryNavigation) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Jan&nbsp;2026 |
| [Deck Viewer](https://discourse.stashapp.cc/t/deck-viewer/6333) | One-handed viewer that replaces the built-in image viewer. Continues the abandoned Image Deck.<br>[Source](https://raw.githubusercontent.com/Servbot91/Sakotos-Stash-Repo/main/plugins/manifest.yml) · [Code](https://github.com/Servbot91/Sakotos-Stash-Repo/tree/main/plugins/Deck%20Viewer/plugins/Deck%20Viewer) | [Servbot91/Sakotos-Stash-Repo](https://github.com/Servbot91/Sakotos-Stash-Repo) | 4 | Oct&nbsp;2026 |
| [Manga Tools](https://discourse.stashapp.cc/t/manga-tools/24138) | Adds manga fields and a configurable reader to galleries.<br>[Source](https://ravenddddd.github.io/stash-plugin-repo/index.yml) · [Code](https://github.com/ravenddddd/mangaTools) | [ravenddddd/mangaTools](https://github.com/ravenddddd/mangaTools) | 0 | Dec&nbsp;2026 |

### Interactive toys

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Adulttime Interactive Downloader](https://discourse.stashapp.cc/t/adulttime-interactive-downloader/1327) | Downloads the interactive files for Adult Time scenes.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/AdulttimeInteractiveDL) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Mar&nbsp;2026 |
| [Funscript Haven](https://discourse.stashapp.cc/t/funscript-haven/5124) | Generates funscripts from video by analyzing motion.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/FunscriptHaven) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Jan&nbsp;2026 |
| [Stash Interactive Tools](https://discourse.stashapp.cc/t/stash-interactive-tools-main/4108) | Adds sync offset, stroke length and multiple-script support.<br>[Source](https://raw.githubusercontent.com/xtc1337/StashInteractiveTools/refs/heads/next/stash.yml) · [Code](https://github.com/xtc1337/StashInteractiveTools) | [xtc1337/StashInteractiveTools](https://github.com/xtc1337/StashInteractiveTools) | 28 | Jan&nbsp;2026 |
| [Funscript Toolkit](https://discourse.stashapp.cc/t/funscript-toolkit/16574) | Plays funscripts on vibrators and strokers through Intiface Central, or on a Handy over Wi-Fi.<br>[Source](https://allisless0.gitlab.io/stash-plugins/main/index.yml) · [Code](https://gitlab.com/allisless0/stash-plugins/-/tree/main/plugins/IntifaceSync) | [allisless0/stash-plugins](https://gitlab.com/allisless0/stash-plugins) | – | Dec&nbsp;2026 |

### Subtitles and translation

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Scene Translate](https://discourse.stashapp.cc/t/scene-translate/13855) | Adds translate buttons to scene and image edit pages, with a choice of six engines.<br>[Source](https://k6cc.github.io/stash-plugins/plugins/main/index.yml) · [Code](https://github.com/k6cc/stash-jav-tools/tree/main/sceneTranslate) | [k6cc/stash-jav-tools](https://github.com/k6cc/stash-jav-tools) | 7 | Dec&nbsp;2026 |
| [Whisper Transcribe](https://discourse.stashapp.cc/t/whisper-transcribe/5271) | Creates SRT subtitles from scene audio. Needs a whisper.cpp server.<br>[Source](https://jay4242.github.io/whisper_transcribe/main/index.yml) · [Code](https://github.com/Jay4242/whisper_transcribe/tree/main/plugins/whisper_transcribe) | [Jay4242/whisper_transcribe](https://github.com/Jay4242/whisper_transcribe) | 5 | Jan&nbsp;2026 |
| [ASS Subtitles](https://discourse.stashapp.cc/t/ass-subtitles/6247) | Shows embedded ASS and SSA subtitles during playback.<br>[Source](https://hisoka343.github.io/stashapp-subtitle-plugin-support/main/index.yml) · [Code](https://github.com/hisoka343/stashapp-subtitle-plugin-support/tree/main/plugins) | [hisoka343/stashapp-subtitle-plugin-support](https://github.com/hisoka343/stashapp-subtitle-plugin-support) | 0 | Jun&nbsp;2026 |

## Finding something to watch

### Recommendations from your library

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Stash Similar Scenes](https://discourse.stashapp.cc/t/stash-similar-scenes/4771) | Lists scenes that share performers and tags with the current one.<br>[Source](https://serechops.github.io/Serechops-Stash/index.yml) · [Code](https://github.com/Serechops/Serechops-Stash/tree/main/plugins/stashSimilarScenes) | [Serechops/Serechops-Stash](https://github.com/Serechops/Serechops-Stash) | 102 | Dec&nbsp;2025 |
| [Stash Suggestions](https://discourse.stashapp.cc/t/stash-suggestions/20897) | Adds rows of similar scenes, images and performers to the bottom of pages.<br>[Source](https://opensourceluffy.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/OpenSourceLuffy/stash-plugins/tree/main/plugins/StashSuggestions) | [OpenSourceLuffy/stash-plugins](https://github.com/OpenSourceLuffy/stash-plugins) | 7 | Dec&nbsp;2026 |
| [Stash Curator](https://discourse.stashapp.cc/t/stash-curator/17689) | Learns from your history and feedback, then groups suggestions into lanes such as Best Bets and Revisit.<br>[Source](https://mrx-31415.github.io/stash-curator/index.yml) · [Code](https://github.com/mrx-31415/stash-curator/tree/main/plugin) | [mrx-31415/stash-curator](https://github.com/mrx-31415/stash-curator) | 5 | Dec&nbsp;2026 |
| [Restash](https://discourse.stashapp.cc/t/restash/9008) | Scores how "fresh" scenes and performers are, so neglected ones resurface.<br>[Source](https://espionage9248.github.io/Restash/index.yml) · [Code](https://github.com/Espionage9248/Restash/tree/main/restash) | [Espionage9248/Restash](https://github.com/Espionage9248/Restash) | 1 | Dec&nbsp;2026 |
| [Stash Hybrid Recommendations](https://discourse.stashapp.cc/t/stash-hybrid-recommendations/7173) | Adds a recommendations tab to scene pages. Runs its own local engine.<br>[Source](https://raw.githubusercontent.com/gomeng-dev/stash-recommendation-server/main/index.yml) · [Code](https://github.com/gomeng-dev/stash-recommendation-server/tree/main/plugins/StashHybridRecommendations) | [gomeng-dev/stash-recommendation-server](https://github.com/gomeng-dev/stash-recommendation-server) | 0 | May&nbsp;2026 |
| [Cherry Pick](https://discourse.stashapp.cc/t/cherry-pick/18889) | Fills your front page with scenes you're likely to enjoy and says why. Includes a knockout game for missing ratings.<br>[Source](https://stash.candyboudoir.com/index.yml) · [Code](https://git.candyboudoir.com/CandyBoudoir/candyboudoir/src/branch/main/plugins/cherrypick/src) | [CandyBoudoir/candyboudoir](https://git.candyboudoir.com/CandyBoudoir/candyboudoir) | – | Nov&nbsp;2026 |

### Downloading and importing

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Stash Browser](https://discourse.stashapp.cc/t/stash-browser/4969) | Browses booru sites and queues finds in Stash Downloader.<br>[Source](https://codename-11.github.io/Stash-Downloader/index.yml) · [Code](https://github.com/Codename-11/Stash-Downloader/tree/main/plugins/stash-browser) | [Codename-11/Stash-Downloader](https://github.com/Codename-11/Stash-Downloader) | 20 | Jan&nbsp;2026 |
| [Stash Downloader](https://discourse.stashapp.cc/t/stash-downloader/4913) | Downloads videos and images from a URL with yt-dlp and fills in the metadata.<br>[Source](https://codename-11.github.io/Stash-Downloader/index.yml) · [Code](https://github.com/Codename-11/Stash-Downloader/tree/main/plugins/stash-downloader) | [Codename-11/Stash-Downloader](https://github.com/Codename-11/Stash-Downloader) | 20 | Feb&nbsp;2026 |
| [SMASH](https://discourse.stashapp.cc/t/smash-subscription-manager-and-stream-handler/23421) | Lists scenes from your streaming subscriptions and opens them on the studio's site. Stores metadata only.<br>[Source](https://goodtimes2.github.io/SMASH/main/index.yml) · [Code](https://github.com/goodtimes2/SMASH/tree/main/plugins/smash) | [goodtimes2/SMASH](https://github.com/goodtimes2/SMASH) | 2 | Dec&nbsp;2026 |
| [PornPics Importer](https://discourse.stashapp.cc/t/pornpics-importer/13625) | Lets you browse, review and import full-size PornPics galleries.<br>[Source](https://bprpisync.github.io/stash/main/index.yml) · [Code](https://github.com/bprpisync/stash/tree/main/plugins/stash-ppics) | [bprpisync/stash](https://github.com/bprpisync/stash) | 0 | Dec&nbsp;2026 |

## Ratings and stats

### Ranking and rating

Head-to-head plugins write to Stash's rating field, some only if you ask them to. Back up your ratings before you try one.

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Stash Battle](https://discourse.stashapp.cc/t/stash-battle/5180) | Ranks scenes through head-to-head votes, with Elo scores, tiers, stats and records.<br>[Source](https://dtt-git.github.io/stash-battle/main/index.yml) · [Code](https://github.com/dtt-git/stash-battle/tree/main/plugins/stash-battle) | [dtt-git/stash-battle](https://github.com/dtt-git/stash-battle) | 6 | Oct&nbsp;2026 |
| [HotOrNot](https://discourse.stashapp.cc/t/hotornot/5265) | Ranks performers and images with Elo in Swiss, Gauntlet or Champion mode.<br>[Source](https://lowgrade12.github.io/hot-or-not/main/index.yml) · [Code](https://github.com/lowgrade12/hot-or-not/tree/main/plugins/hotornot) | [lowgrade12/hot-or-not](https://github.com/lowgrade12/hot-or-not) | 5 | Mar&nbsp;2026 |
| [Ascension](https://discourse.stashapp.cc/t/ascension/6714) | Tier-based ranking with live matchmaking and leaderboards. A heavily extended HotOrNot fork.<br>[Source](https://raw.githubusercontent.com/Servbot91/Sakotos-Stash-Repo/main/plugins/manifest.yml) · [Code](https://github.com/Servbot91/Sakotos-Stash-Repo/tree/main/plugins/Ascension/plugins/Ascension/Release) | [Servbot91/Sakotos-Stash-Repo](https://github.com/Servbot91/Sakotos-Stash-Repo) | 4 | Oct&nbsp;2026 |
| [Advanced Rating](https://discourse.stashapp.cc/t/advanced-rating/7607) | Rates scenes and performers on weighted criteria and works out the overall score.<br>[Source](https://ordureconnoisseur.github.io/plugins/main/index.yml) · [Code](https://github.com/ordureconnoisseur/plugins/tree/main/plugins/advancedRating) | [ordureconnoisseur/plugins](https://github.com/ordureconnoisseur/plugins) | 0 | Dec&nbsp;2026 |
| [Xenith](https://discourse.stashapp.cc/t/xenith/15172) | Head-to-head Elo ranking that sorts performers or scenes into six tiers.<br>[Source](https://gq1869.github.io/stashapp-xenith/stable/index.yml) · [Code](https://github.com/gq1869/stashapp-xenith) | [gq1869/stashapp-xenith](https://github.com/gq1869/stashapp-xenith) | 0 | Oct&nbsp;2026 |
| [Stash Auto Rater](https://discourse.stashapp.cc/t/stash-auto-rater/7212) | Rates performers, studios, groups and galleries from your scene and image ratings.<br>[Source](https://surging9143.codeberg.page/index.yml) · [Code](https://codeberg.org/surging9143/stashAutoRater) | [surging9143/stashAutoRater](https://codeberg.org/surging9143/stashAutoRater) | – | Oct&nbsp;2026 |

### Statistics

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Extended Stats](https://discourse.stashapp.cc/t/extended-stats/1412) | Adds a few more numbers to the Stats page.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/stats) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [Stash Dashboard](https://discourse.stashapp.cc/t/stash-dashboard/7163) | Adds a dashboard with performer highlights, top tags and release timelines.<br>[Source](https://rollainkraus.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/RollainKraus/stash-plugins/tree/main/plugins/StashDashboard) | [RollainKraus/stash-plugins](https://github.com/RollainKraus/stash-plugins) | 9 | Sep&nbsp;2026 |
| [O Stats](https://discourse.stashapp.cc/t/o-stats/4766) | Turns the Stats page into a dashboard of O's, watch time, streaks and trends.<br>[Source](https://sanjiswe.github.io/plugins/main/index.yml) · [Code](https://github.com/sanjiswe/plugins/tree/main/plugins/ostats) | [sanjiswe/plugins](https://github.com/sanjiswe/plugins) | 4 | Dec&nbsp;2026 |
| [Stats Enhancer](https://discourse.stashapp.cc/t/stats-enhancer/3861) | Adds country, age and timeline charts with interactive filters.<br>[Source](https://dmanitoba.github.io/stash_plugins/main/index.yml) · [Code](https://github.com/dmanitoba/stash_plugins/tree/main/plugins/stats_enhancer) | [dmanitoba/stash_plugins](https://github.com/dmanitoba/stash_plugins) | 2 | Oct&nbsp;2025 |
| [Performer Network](https://discourse.stashapp.cc/t/performer-network/17893) | Draws a graph of who has worked with whom.<br>[Source](https://max-dev42.github.io/stash-plugins/index.yml) · [Code](https://github.com/max-dev42/stash-performer-network/tree/main/plugin) | [max-dev42/stash-performer-network](https://github.com/max-dev42/stash-performer-network) | 1 | Oct&nbsp;2026 |
| [Climax Bridge](https://discourse.stashapp.cc/t/climax-bridge/14249) | Tracks whole sessions, trends and records. Needs the separate Climax app.<br>[Source](https://pineapplestorm.github.io/pineapplestorm-stash-plugins/main/index.yml) · [Code](https://github.com/pineapplestorm/pineapplestorm-stash-plugins/tree/main/plugins/climax-bridge) | [pineapplestorm/pineapplestorm-stash-plugins](https://github.com/pineapplestorm/pineapplestorm-stash-plugins) | 0 | Oct&nbsp;2026 |
| [DirtyStats](https://discourse.stashapp.cc/t/dirtystats/19844)&nbsp;† | Customizable dashboard with your own widgets, plus a page for every statistic.<br>[Source](https://dirtyground3.github.io/dirty-plugins/main/index.yml) · [Code](https://github.com/dirtyground3/dirty-plugins/tree/main/plugins/DirtyStats) | [dirtyground3/dirty-plugins](https://github.com/dirtyground3/dirty-plugins) | 0 | Dec&nbsp;2026 |
| [Individual O](https://discourse.stashapp.cc/t/individual-o/21221) | Tracks O's per performer instead of per scene.<br>[Source](https://xwanda23x.github.io/stash-individual-o/main/index.yml) · [Code](https://github.com/xwanda23x/stash-individual-o/tree/main/plugins/IndividualO) | [xwanda23x/stash-individual-o](https://github.com/xwanda23x/stash-individual-o) | 0 | Dec&nbsp;2026 |
| [Insights](https://discourse.stashapp.cc/t/insights/18523) | Shows your habits, what works for you and library health, with a duplicate cleaner.<br>[Source](https://allisless0.gitlab.io/stash-plugins/main/index.yml) · [Code](https://gitlab.com/allisless0/stash-plugins/-/tree/main/plugins/Insights) | [allisless0/stash-plugins](https://gitlab.com/allisless0/stash-plugins) | – | Dec&nbsp;2026 |
| [Stash Unwrapped](https://discourse.stashapp.cc/t/stash-unwrapped/17195) | Year in review as a deck of posters, worked out in your browser.<br>[Source](https://heman.codeberg.page/stash-plugins/index.yml) · [Code](https://codeberg.org/HeMan/stash-unwrapped) | [HeMan/stash-unwrapped](https://codeberg.org/HeMan/stash-unwrapped) | – | Dec&nbsp;2026 |

### Achievements and challenges

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [O Cheevs](https://discourse.stashapp.cc/t/o-cheevs/19027) | Adds achievements to Stash.<br>[Source](https://sanjiswe.github.io/plugins/main/index.yml) · [Code](https://github.com/sanjiswe/plugins/tree/main/plugins/ocheevs) | [sanjiswe/plugins](https://github.com/sanjiswe/plugins) | 4 | Oct&nbsp;2026 |
| [Stash+](https://discourse.stashapp.cc/t/stash/21804) | Adds achievements, yearly rankings and recommendations.<br>[Source](https://stashplus.github.io/stashplus/index.yml) · [Code](https://github.com/stashplus/stashplus) | [stashplus/stashplus](https://github.com/stashplus/stashplus) | 0 | Dec&nbsp;2026 |
| [Lockdown](https://discourse.stashapp.cc/t/lockdown/18351) | Locks Stash to one performer, studio or tag until you finish the run.<br>[Source](https://allisless0.gitlab.io/stash-plugins/main/index.yml) · [Code](https://gitlab.com/allisless0/stash-plugins/-/tree/main/plugins/Lockdown) | [allisless0/stash-plugins](https://gitlab.com/allisless0/stash-plugins) | – | Dec&nbsp;2026 |

## Metadata

### AI tagging and face recognition

Check where each one runs. Some send images to a hosted service unless you set up your own server.

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [AIOverhaul](https://discourse.stashapp.cc/t/aioverhaul/4847) | Framework for running AI tagging and other plugins. Needs the separate AI server.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/AIOverhaul) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Mar&nbsp;2026 |
| [Haven VLM Connector](https://discourse.stashapp.cc/t/haven-vlm-connector/5464) | Tags videos with a vision-language model, through any OpenAI-compatible endpoint, local or hosted.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/AHavenVLMConnector) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Oct&nbsp;2026 |
| [Stash AI](https://discourse.stashapp.cc/t/stash-ai/1392) | Suggests tags and markers from a scene's images. Uses a hosted Hugging Face Space by default.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/stashAI) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Jul&nbsp;2026 |
| [Visage](https://discourse.stashapp.cc/t/visage/11785) | Matches a face to known performers. Runs in the cloud, or on your own server if you set one up.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/visage) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Nov&nbsp;2026 |
| [Stash Sense](https://discourse.stashapp.cc/t/stash-sense/5845) | Identifies performers by face and finds duplicates on your own hardware. Early beta. Needs a Docker container.<br>[Source](https://carrotwaxr.github.io/stash-sense/plugin/index.yml) · [Code](https://github.com/carrotwaxr/stash-sense) | [carrotwaxr/stash-sense](https://github.com/carrotwaxr/stash-sense) | 12 | Dec&nbsp;2026 |
| [Better Organizing AI Add-on](https://discourse.stashapp.cc/t/better-organizing-ai-add-on-local-ai/21161) | Tags scenes and images, writes titles, and recognizes faces and studios. Runs on your own machine with Ollama.<br>[Source](https://opensourceluffy.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/OpenSourceLuffy/stash-plugins/tree/main/plugins/BetterTaggingAI) | [OpenSourceLuffy/stash-plugins](https://github.com/OpenSourceLuffy/stash-plugins) | 7 | Dec&nbsp;2026 |
| [StashNet](https://discourse.stashapp.cc/t/stashnet/23089) | Local machine-learning features for Stash, shared with other plugins through an API.<br>[Source](https://surging9143.codeberg.page/index.yml) · [Code](https://github.com/evolite/stashnet/tree/main/stashnet) | [evolite/stashnet](https://github.com/evolite/stashnet) | 3 | Dec&nbsp;2026 |

### Tags

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Tag Scenes From Performer Tags](https://discourse.stashapp.cc/t/tag-scenes-from-performer-tags/1413) | Copies performer tags to their scenes.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/tagScenesWithPerfTags) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Aug&nbsp;2026 |
| [tagCopyPaste](https://discourse.stashapp.cc/t/tagcopypaste/1858) | Adds copy and paste buttons to tag fields.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/tagCopyPaste) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Feb&nbsp;2026 |
| [StashDB Tag Import](https://discourse.stashapp.cc/t/stashdb-tag-import/126) | Imports over 2,000 curated tags with descriptions from StashDB.<br>[Source](https://serechops.github.io/Serechops-Stash/index.yml) · [Code](https://github.com/Serechops/Serechops-Stash/tree/main/plugins/stashDBTagImport) | [Serechops/Serechops-Stash](https://github.com/Serechops/Serechops-Stash) | 102 | Jan&nbsp;2026 |
| [Tag-import](https://discourse.stashapp.cc/t/tag-import/1612) | Imports an opinionated set of tag images and videos.<br>[Source](https://feederbox826.github.io/plugins/main/index.yml) · [Code](https://github.com/feederbox826/plugins/tree/main/plugins/tag-import) | [feederbox826/plugins](https://github.com/feederbox826/plugins) | 41 | Apr&nbsp;2026 |
| [Tag-video](https://discourse.stashapp.cc/t/tag-video/1613) | Lets tags use videos as their image.<br>[Source](https://feederbox826.github.io/plugins/main/index.yml) · [Code](https://github.com/feederbox826/plugins/tree/main/plugins/tag-video) | [feederbox826/plugins](https://github.com/feederbox826/plugins) | 41 | Apr&nbsp;2026 |
| [Tag Manager](https://discourse.stashapp.cc/t/tag-manager/4801) | Matches local tags with a stash-box and cleans them up in bulk.<br>[Source](https://carrotwaxr.github.io/stash-plugins/stable/index.yml) · [Code](https://github.com/carrotwaxr/stash-plugins/tree/main/plugins/tagManager) | [carrotwaxr/stash-plugins](https://github.com/carrotwaxr/stash-plugins) | 36 | Nov&nbsp;2026 |
| [EasyTag](https://discourse.stashapp.cc/t/easytag/1778) | Adds shortcuts for the tags you use most.<br>[Source](https://s3l3ct3dloves.github.io/stashPlugins/stable/index.yml) · [Code](https://github.com/S3L3CT3DLoves/stashPlugins/tree/main/plugins/QuickEdit) | [S3L3CT3DLoves/stashPlugins](https://github.com/S3L3CT3DLoves/stashPlugins) | 14 | Dec&nbsp;2025 |
| [Custom Tags Manager](https://discourse.stashapp.cc/t/custom-tags-manager/6530) | Adds a page to preview and edit your whole tag hierarchy.<br>[Source](https://rollainkraus.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/RollainKraus/stash-plugins/tree/main/plugins/CustomTagsManager) | [RollainKraus/stash-plugins](https://github.com/RollainKraus/stash-plugins) | 9 | Jun&nbsp;2026 |
| [Performer Tags Overhaul](https://discourse.stashapp.cc/t/performer-tags-overhaul/6407) | Hierarchical, toggle-based tagging for performers.<br>[Source](https://rollainkraus.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/RollainKraus/stash-plugins/tree/main/plugins/PerformerTagsOverhaul) | [RollainKraus/stash-plugins](https://github.com/RollainKraus/stash-plugins) | 9 | Oct&nbsp;2026 |
| [Fast Tagger](https://discourse.stashapp.cc/t/fast-tagger/3737) | Adds a quick tag editor, so you don't have to search for tags.<br>[Source](https://spaceyuck.github.io/stash-plugins/index.yml) · [Code](https://github.com/spaceyuck/stash-plugins/tree/master/plugins/FastTagger) | [spaceyuck/stash-plugins](https://github.com/spaceyuck/stash-plugins) | 2 | Dec&nbsp;2026 |
| [FastTag](https://discourse.stashapp.cc/t/fasttag/14957) | Edits tags, performers, studios and galleries from scene cards, with smart suggestions.<br>[Source](https://kmarsh2311.github.io/my-stash-plugins/index.yml) · [Code](https://github.com/kmarsh2311/my-stash-plugins) | [kmarsh2311/my-stash-plugins](https://github.com/kmarsh2311/my-stash-plugins) | 2 | Nov&nbsp;2026 |
| [Role Tagger](https://discourse.stashapp.cc/t/role-tagger/10964) | Tags each performer's role in a scene or image, and scrapes roles from IAFD and GEVI.<br>[Source](https://heman.codeberg.page/stash-plugins/index.yml) · [Code](https://codeberg.org/HeMan/role-tagger) | [HeMan/role-tagger](https://codeberg.org/HeMan/role-tagger) | – | Oct&nbsp;2026 |

### Performers

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Add secondary performer image](https://discourse.stashapp.cc/t/add-secondary-performer-image/3996) | Adds a second image to the performer page.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/SecondaryPerformerImage) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [Extra Performer Info](https://discourse.stashapp.cc/t/extra-performer-info/1332) | Adds award details from Wikidata.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/ExtraPerformerInfo) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Apr&nbsp;2026 |
| [Stashdb performer gallery](https://discourse.stashapp.cc/t/stashdb-performer-gallery/1411) | Downloads performer images from StashDB or another stash-box into a gallery.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/blob/main/plugins/stashdb-performer-gallery) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Sep&nbsp;2026 |
| [Performer-age](https://discourse.stashapp.cc/t/performer-age/3308) | Tags performers with their age.<br>[Source](https://feederbox826.github.io/plugins/main/index.yml) · [Code](https://github.com/feederbox826/plugins/tree/main/plugins/performer-age) | [feederbox826/plugins](https://github.com/feederbox826/plugins) | 41 | Aug&nbsp;2025 |
| [Performer Image Search](https://discourse.stashapp.cc/t/performer-image-search/4581) | Searches several sites for performer images and sets them from the performer page.<br>[Source](https://carrotwaxr.github.io/stash-plugins/stable/index.yml) · [Code](https://github.com/carrotwaxr/stash-plugins/tree/main/plugins/performerImageSearch) | [carrotwaxr/stash-plugins](https://github.com/carrotwaxr/stash-plugins) | 36 | Nov&nbsp;2026 |
| [Performer Body Calculator](https://discourse.stashapp.cc/t/performer-body-calculator/1633) | Tags performers by body type using their measurements.<br>[Source](https://stg-annon.github.io/StashScripts/stable/index.yml) · [Code](https://github.com/stg-annon/StashScripts/tree/main/plugins/performerBodyCalculator) | [stg-annon/StashScripts](https://github.com/stg-annon/StashScripts) | 20 | May&nbsp;2026 |
| [Stash Mergers](https://discourse.stashapp.cc/t/stash-mergers/241) | Merges duplicate performers and lets you choose what to keep.<br>[Source](https://valkyr-js.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/Valkyr-JS/stash-plugins/tree/main/plugins/StashMergers) | [Valkyr-JS/stash-plugins](https://github.com/Valkyr-JS/stash-plugins) | 10 | Dec&nbsp;2025 |
| [skExtra - Multiple-Performer-Images](https://discourse.stashapp.cc/t/skextra-multiple-performer-images/5923) | Stores several images per performer and manages them on the performer page.<br>[Source](https://shinekokunoichi.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/shinekokunoichi/stash-plugins/tree/main/plugins/Extra/Multiple-Performer-Images) | [shinekokunoichi/stash-plugins](https://github.com/shinekokunoichi/stash-plugins) | 4 | Jun&nbsp;2026 |
| [Performers Toolkit](https://discourse.stashapp.cc/t/performers-toolkit/18939) | Adds a stats tab and picture editor to performer pages, and finds performers to link to a stash-box.<br>[Source](https://allisless0.gitlab.io/stash-plugins/main/index.yml) · [Code](https://gitlab.com/allisless0/stash-plugins/-/tree/main/plugins/PerformersToolkit) | [allisless0/stash-plugins](https://gitlab.com/allisless0/stash-plugins) | – | Dec&nbsp;2026 |
| [StashDB Sync](https://discourse.stashapp.cc/t/stashdb-sync/8759) | Keeps favorite performers and studios in sync with stash-boxes, in both directions.<br>[Source](https://surging9143.codeberg.page/index.yml) · [Code](https://codeberg.org/surging9143/StashDBSync) | [surging9143/StashDBSync](https://codeberg.org/surging9143/StashDBSync) | – | Oct&nbsp;2026 |

### Scene details

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Bulk Image Scrape](https://discourse.stashapp.cc/t/bulk-image-scrape/1339) | Runs an image scraper across all your images.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/bulkImageScrape) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Aug&nbsp;2026 |
| [Filename parser](https://discourse.stashapp.cc/t/filename-parser/1378) | Reads studio, date, performers and title from the filename.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/filenameParser) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [nfoSceneParser](https://discourse.stashapp.cc/t/nfosceneparser/1385) | Fills in scene details from NFO files or filename patterns.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/nfoSceneParser) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [Flexible Date Input](https://discourse.stashapp.cc/t/flexible-date-input/1819) | Offers to fix the format when you type a date Stash doesn't accept.<br>[Source](https://qxxxgit.github.io/stash-plugins/index.yml) · [Code](https://github.com/QxxxGit/stash-plugins/tree/main/plugins/flexibleDateInput) | [QxxxGit/stash-plugins](https://github.com/QxxxGit/stash-plugins) | 19 | Apr&nbsp;2026 |
| [Stash Batch Save (fork)](https://discourse.stashapp.cc/t/stash-batch-save-fork/5048) | Adds a batch save button to the built-in Tagger.<br>[Source](https://dogmadragon.github.io/7dJx1qP-stash-plugins/main/index.yml) · [Code](https://github.com/DogmaDragon/7dJx1qP-stash-plugins/tree/main/plugins/stashBatchSave) | [DogmaDragon/7dJx1qP-stash-plugins](https://github.com/DogmaDragon/7dJx1qP-stash-plugins) | 11 | Jun&nbsp;2026 |
| [Scene Tagger](https://discourse.stashapp.cc/t/scene-tagger/16414) | Scrapes many scenes in a row, falls back across several scrapers, and lets you review each result.<br>[Source](https://raw.githubusercontent.com/jojo-topo/stash-plugins/master/index.yml) · [Code](https://github.com/jojo-topo/stash-plugins/tree/master/sceneTagger) | [jojo-topo/stash-plugins](https://github.com/jojo-topo/stash-plugins) | 1 | Nov&nbsp;2026 |
| [ScrapeLens](https://discourse.stashapp.cc/t/scrapelens/7329) | Highlights word-by-word changes when you compare scraped descriptions.<br>[Source](https://rchrdcho.github.io/StashPlugins/main/index.yml) · [Code](https://github.com/rchrdcho/StashPlugins/tree/master/plugins/ScrapeLens) | [rchrdcho/StashPlugins](https://github.com/rchrdcho/StashPlugins) | 0 | Nov&nbsp;2026 |
| [Scenes Toolkit](https://discourse.stashapp.cc/t/scenes-toolkit/18896) | Finds details for scenes StashDB can't match, by fingerprint and then by filename.<br>[Source](https://allisless0.gitlab.io/stash-plugins/main/index.yml) · [Code](https://gitlab.com/allisless0/stash-plugins/-/tree/main/plugins/SceneToolkit) | [allisless0/stash-plugins](https://gitlab.com/allisless0/stash-plugins) | – | Dec&nbsp;2026 |

### Markers

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Scene Marker Tags to Scene](https://discourse.stashapp.cc/t/scene-marker-tags-to-scene/1382) | Adds a marker's main tag to its scene.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/markerTagToScene) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [The Porn DB Markers](https://discourse.stashapp.cc/t/the-porn-db-markers/1335) | Syncs markers from ThePornDB.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/TPDBMarkers) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Nov&nbsp;2026 |
| [Timestamp Trade](https://discourse.stashapp.cc/t/timestamp-trade/1415) | Syncs markers with the shared timestamp.trade database.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/timestampTrade) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [Quick Marker](https://discourse.stashapp.cc/t/quick-marker/7347) | Creates markers from presets with keyboard shortcuts.<br>[Source](https://pepegasan.github.io/Stash-Folder-Sidebar-Plugin/main/index.yml) · [Code](https://github.com/PepegaSan/Stash-Folder-Sidebar-Plugin/tree/main/plugins/quickMarkers) | [PepegaSan/Stash-Folder-Sidebar-Plugin](https://github.com/PepegaSan/Stash-Folder-Sidebar-Plugin) | 2 | Nov&nbsp;2026 |

### Studios, groups and galleries

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Gallery Date Parser](https://discourse.stashapp.cc/t/gallery-date-parser/1330) | Finds dates in gallery paths and filenames.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/DateParser) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | May&nbsp;2026 |
| [Studio Tools](https://discourse.stashapp.cc/t/studio-tools/13862) | Merges duplicate studios and updates them from StashDB, ThePornDB or JAVStash.<br>[Source](https://k6cc.github.io/stash-plugins/plugins/main/index.yml) · [Code](https://github.com/k6cc/stash-jav-tools/tree/main/studioTools) | [k6cc/stash-jav-tools](https://github.com/k6cc/stash-jav-tools) | 7 | Oct&nbsp;2026 |
| [Group Management](https://discourse.stashapp.cc/t/group-management/4332) | Makes groups from selected scenes and copies details between them.<br>[Source](https://misofist.github.io/misofist-stash-plugins/index.yml) · [Code](https://github.com/Misofist/misofist-stash-plugins/tree/main/plugins/groupManagement) | [Misofist/misofist-stash-plugins](https://github.com/Misofist/misofist-stash-plugins) | 4 | Nov&nbsp;2025 |
| [Tag Images from Galleries](https://discourse.stashapp.cc/t/tag-images-from-galleries/6024) | Copies gallery tags to the images inside.<br>[Source](https://raw.githubusercontent.com/Servbot91/Sakotos-Stash-Repo/main/plugins/manifest.yml) · [Code](https://github.com/Servbot91/Sakotos-Stash-Repo/tree/main/plugins/TagImagesFromGalleries/plugins/tagImagesFromGalleries) | [Servbot91/Sakotos-Stash-Repo](https://github.com/Servbot91/Sakotos-Stash-Repo) | 4 | Jun&nbsp;2026 |
| [Gallery Linker](https://discourse.stashapp.cc/t/gallery-linker/3738) | Links galleries to matching scenes and performers.<br>[Source](https://voidimproper.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/Voidimproper/stash-plugins/tree/main/plugins/GalleryLinker) | [Voidimproper/stash-plugins](https://github.com/Voidimproper/stash-plugins) | 1 | Oct&nbsp;2025 |
| [Movies Toolkit](https://discourse.stashapp.cc/t/movies-toolkit/18679) | Finds the movie each scene belongs to, then adds covers, details and scene numbers.<br>[Source](https://allisless0.gitlab.io/stash-plugins/main/index.yml) · [Code](https://gitlab.com/allisless0/stash-plugins/-/tree/main/plugins/Movies) | [allisless0/stash-plugins](https://gitlab.com/allisless0/stash-plugins) | – | Dec&nbsp;2026 |

## Files and maintenance

### Renaming and moving

These change files on disk. Use only one automatic renamer at a time, and test it on a few files first.

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [RenameFile](https://discourse.stashapp.cc/t/renamefile/1334) | Renames one file at a time when you edit its title.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/RenameFile) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Oct&nbsp;2026 |
| [renamerOnUpdate](https://discourse.stashapp.cc/t/renameronupdate/1754) | Template-based renaming and moving with many options. Set up in a Python config file.<br>[Source](https://f4bio.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/f4bio/stash-plugins/tree/main/plugins/renamerOnUpdate) | [f4bio/stash-plugins](https://github.com/f4bio/stash-plugins) | 12 | Apr&nbsp;2026 |
| [Librarian](https://discourse.stashapp.cc/t/librarian/13453) | Renames scene, gallery and image files from rules you set up inside Stash. No config files.<br>[Source](https://maista6969.github.io/plugins/main/index.yml) · [Code](https://github.com/Maista6969/plugins/tree/main/librarian) | [Maista6969/plugins](https://github.com/Maista6969/plugins) | 2 | Nov&nbsp;2026 |
| [Rename File on Update](https://discourse.stashapp.cc/t/rename-file-on-update/2563) | Simple renamer that runs when a scene is updated and uses Stash's own rename feature.<br>[Source](https://stash-of-awesomeness.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/stash-of-awesomeness/stash-plugins/tree/main/plugins/rename-file-on-update) | [stash-of-awesomeness/stash-plugins](https://github.com/stash-of-awesomeness/stash-plugins) | 2 | Nov&nbsp;2025 |

### Duplicates and cleanup

These can delete files. Check what they select before you confirm.

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Additional Files Deleter](https://discourse.stashapp.cc/t/addtional-files-deleter/1337) | Deletes the extra files attached to a scene or image.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/additionalFilesDeleter) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Sep&nbsp;2026 |
| [DupFileManager](https://discourse.stashapp.cc/t/dupfilemanager/1331) | Reports, tags, merges or deletes duplicate files, with many options.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/blob/main/plugins/DupFileManager) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Oct&nbsp;2026 |
| [DupeFinder](https://discourse.stashapp.cc/t/dupefinder/6182) | Finds scenes with the same title, date and studio, suggests which to keep, and merges the rest.<br>[Source](https://zzzinscode.github.io/stashapp-plugins/main/index.yml) · [Code](https://github.com/zzzinsCode/stashapp-plugins/tree/main/plugins/DupeFinder) | [zzzinsCode/stashapp-plugins](https://github.com/zzzinsCode/stashapp-plugins) | 4 | Mar&nbsp;2026 |
| [DupeFinder Revamp](https://discourse.stashapp.cc/t/dupefinder-revamp/16990) | DupeFinder fork that can delete single files from a scene without removing the scene.<br>[Source](https://lucasnegrao.github.io/stashapp-plugins/main/index.yml) · [Code](https://github.com/lucasnegrao/stashapp-plugin-dupefinder-revamp) | [lucasnegrao/stashapp-plugin-dupefinder-revamp](https://github.com/lucasnegrao/stashapp-plugin-dupefinder-revamp) | 1 | Sep&nbsp;2026 |

### Scheduling and monitoring

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [FileMonitor](https://discourse.stashapp.cc/t/filemonitor/1333) | Watches your library folders for changes and runs scheduled tasks.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/blob/main/plugins/FileMonitor) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Oct&nbsp;2026 |
| [PythonDepManager](https://discourse.stashapp.cc/t/pythondepmanager/1801) | Installs the Python packages that other plugins need.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/PythonDepManager) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [Stash Scheduler](https://discourse.stashapp.cc/t/stash-scheduler/7059) | Runs scheduled scans, with an optional identify step after each one.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/stash-scheduler) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Sep&nbsp;2026 |
| [WatchTower](https://discourse.stashapp.cc/t/watchtower/16357) | Watches and imports from several download folders, tracks moved files and renames them.<br>[Source](https://kmarsh2311.github.io/my-stash-plugins/index.yml) · [Code](https://github.com/kmarsh2311/watchtower) | [kmarsh2311/watchtower](https://github.com/kmarsh2311/watchtower) | 3 | Nov&nbsp;2026 |

## More plugins

### Making clips and compilations

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [PMV Generator](https://discourse.stashapp.cc/t/pmv-generator/17502) | Cuts clips from your library to the beat of a song and saves the result as a scene.<br>[Source](https://anonym88312.github.io/stash-pmv-plugins/index.yml) · [Code](https://github.com/anonym88312/stash-pmv-plugins/tree/main/plugins/pmvGenerator) | [anonym88312/stash-pmv-plugins](https://github.com/anonym88312/stash-pmv-plugins) | 15 | Dec&nbsp;2026 |
| [PMV Creator](https://discourse.stashapp.cc/t/pmv-creator/19200) | Beat-grid editor for arranging scenes and markers by hand.<br>[Source](https://pepegasan.github.io/Stash-Folder-Sidebar-Plugin/main/index.yml) · [Code](https://github.com/PepegaSan/Stash-Folder-Sidebar-Plugin/tree/main/plugins/pmv-creator) | [PepegaSan/Stash-Folder-Sidebar-Plugin](https://github.com/PepegaSan/Stash-Folder-Sidebar-Plugin) | 2 | Nov&nbsp;2026 |
| [markerClipper](https://discourse.stashapp.cc/t/markerclipper/9231) | Exports a marker as a video clip in one click.<br>[Source](https://fishnetfetish.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/fishnetfetish/stash-plugins/tree/main/plugins/markerClipper) | [fishnetfetish/stash-plugins](https://github.com/fishnetfetish/stash-plugins) | 1 | Aug&nbsp;2026 |

### Plex, Jellyfin and Emby

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Plex Sync](https://discourse.stashapp.cc/t/plex-sync/1926) | Refreshes Plex when a scene changes. Needs the Stash Plex agent.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/PlexSync) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | Dec&nbsp;2025 |
| [mcMetadata](https://discourse.stashapp.cc/t/mcmetadata/1751) | Writes metadata for Jellyfin and Emby, and can organize files too.<br>[Source](https://carrotwaxr.github.io/stash-plugins/stable/index.yml) · [Code](https://github.com/carrotwaxr/stash-plugins/tree/main/plugins/mcMetadata) | [carrotwaxr/stash-plugins](https://github.com/carrotwaxr/stash-plugins) | 36 | Dec&nbsp;2026 |
| [Stash2Plex](https://discourse.stashapp.cc/t/stash2plex/5597) | Queues scene changes in Stash and syncs them to Plex.<br>[Source](https://raw.githubusercontent.com/trek-e/Stash2Plex/main/index.yml) · [Code](https://github.com/trek-e/Stash2Plex) | [trek-e/Stash2Plex](https://github.com/trek-e/Stash2Plex) | 11 | Dec&nbsp;2026 |

### Privacy

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [SFW Switch](https://discourse.stashapp.cc/t/sfw-switch/4658) | Blurs images and text from a menu button, and can mute audio.<br>[Source](https://stashapp.github.io/CommunityScripts/stable/index.yml) · [Code](https://github.com/stashapp/CommunityScripts/tree/main/plugins/SFWSwitch) | [stashapp/CommunityScripts](https://github.com/stashapp/CommunityScripts) | 302 | May&nbsp;2026 |
| [Peekaboo](https://discourse.stashapp.cc/t/peekaboo/21027) | Replaces images with generated art, and can hide titles and names.<br>[Source](https://k6cc.github.io/stash-plugins/plugins/main/index.yml) · [Code](https://github.com/k6cc/stash-jav-tools/tree/main/peekaboo) | [k6cc/stash-jav-tools](https://github.com/k6cc/stash-jav-tools) | 7 | Dec&nbsp;2026 |
| [Privacy Blur](https://discourse.stashapp.cc/t/privacy-blur/20871) | One switch that blurs every cover, photo and video.<br>[Source](https://opensourceluffy.github.io/stash-plugins/main/index.yml) · [Code](https://github.com/OpenSourceLuffy/stash-plugins/tree/main/plugins/PrivacyBlur) | [OpenSourceLuffy/stash-plugins](https://github.com/OpenSourceLuffy/stash-plugins) | 7 | Dec&nbsp;2026 |

## Apps and userscripts

### Phone, tablet and TV apps

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [StashAppAndroidTV](https://discourse.stashapp.cc/t/android-fire-tv-client-for-stash/199) | Full client for Android TV and Fire TV that also runs on phones and tablets.<br>[Code](https://github.com/damontecres/StashAppAndroidTV) | [damontecres/StashAppAndroidTV](https://github.com/damontecres/StashAppAndroidTV) | 309 | Dec&nbsp;2026 |
| [StashFlow](https://discourse.stashapp.cc/t/stashflow-a-flutter-based-android-client-for-stash/6276) | Client for Android, desktop and web.<br>[Code](https://github.com/Alchemist-Aloha/StashFlow) | [Alchemist-Aloha/StashFlow](https://github.com/Alchemist-Aloha/StashFlow) | 98 | Dec&nbsp;2026 |
| [Stashy](https://discourse.stashapp.cc/t/stashy-ios-tvos-player-app-for-stash/4222) | iPhone, iPad, Apple TV and Android app. Free, with paid extras.<br>[Code](https://github.com/1letzgo/stashy) | [1letzgo/stashy](https://github.com/1letzgo/stashy) | 72 | Dec&nbsp;2026 |
| [Stash Android Player](https://discourse.stashapp.cc/t/stash-android-player/7174) | Android app with search, queues and a shorts feed.<br>[Code](https://github.com/gomeng-dev/stash-player-android) | [gomeng-dev/stash-player-android](https://github.com/gomeng-dev/stash-player-android) | 54 | Dec&nbsp;2026 |
| [Sash](https://discourse.stashapp.cc/t/sash-android-client/2620) | Android app. Connecting it to Stash needs a paid subscription.<br>[Code](https://github.com/sashapp/sash) | [sashapp/sash](https://github.com/sashapp/sash) | 18 | Feb&nbsp;2026 |
| [Mirage Player](https://discourse.stashapp.cc/t/mirage-player-a-tvos-ios-stash-app/6393) | Paid Apple TV, iPhone and iPad app. | – | – | – |

### VR

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Stash-VR](https://discourse.stashapp.cc/t/stash-vr/1894) | Connects your library to VR players such as HereSphere and DeoVR.<br>[Code](https://github.com/o-fl0w/stash-vr) | [o-fl0w/stash-vr](https://github.com/o-fl0w/stash-vr) | 150 | Aug&nbsp;2026 |
| [stash-vr-companion](https://discourse.stashapp.cc/t/stash-vr-companion/3261) | Web app that connects Stash to DeoVR and HereSphere.<br>[Code](https://github.com/Tweeticoats/stash-vr-companion) | [Tweeticoats/stash-vr-companion](https://github.com/Tweeticoats/stash-vr-companion) | 55 | Sep&nbsp;2025 |
| [StashXR](https://discourse.stashapp.cc/t/stashxr-native-stash-vr-app/6801) | Paid native VR app for Quest, Pico, Steam Frame and PC VR. | – | – | – |

### Web apps, servers and integrations

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [stash-s6](https://discourse.stashapp.cc/t/stash-s6-container/138) | Docker image with hardware acceleration and Python set up for plugins.<br>[Code](https://github.com/feederbox826/stash-s6) | [feederbox826/stash-s6](https://github.com/feederbox826/stash-s6) | 111 | Nov&nbsp;2026 |
| [StashPlexAgent.bundle](https://discourse.stashapp.cc/t/stashplexagent-bundle/1479) | Plex agent that pulls metadata from Stash.<br>[Code](https://github.com/Darklyter/StashPlexAgent.bundle) | [Darklyter/StashPlexAgent.bundle](https://github.com/Darklyter/StashPlexAgent.bundle) | 105 | Dec&nbsp;2026 |
| [Jellyfin.Plugin.Stash](https://discourse.stashapp.cc/t/jellyfin-plugin-stash/1480) | Jellyfin plugin that pulls metadata from Stash.<br>[Code](https://github.com/DirtyRacer1337/Jellyfin.Plugin.Stash) | [DirtyRacer1337/Jellyfin.Plugin.Stash](https://github.com/DirtyRacer1337/Jellyfin.Plugin.Stash) | 86 | Sep&nbsp;2026 |
| [Peek](https://discourse.stashapp.cc/t/peek-stash-browser/4018) | Web browser for Stash with multiple users, playlists and per-user settings.<br>[Code](https://github.com/carrotwaxr/peek-stash-browser) | [carrotwaxr/peek-stash-browser](https://github.com/carrotwaxr/peek-stash-browser) | 47 | Dec&nbsp;2026 |
| [Stash-Jellyfin Proxy](https://discourse.stashapp.cc/t/stash-jellyfin-proxy/4660) | Lets Jellyfin apps such as Infuse connect to Stash.<br>[Code](https://github.com/feldorn/Stash-Jellyfin-Proxy) | [feldorn/Stash-Jellyfin-Proxy](https://github.com/feldorn/Stash-Jellyfin-Proxy) | 39 | Dec&nbsp;2026 |
| [Stash Marker Studio](https://discourse.stashapp.cc/t/stash-marker-studio/2606) | Web app for reviewing and editing markers quickly, including AI-made ones.<br>[Code](https://github.com/MinasukiHikimuna/stash-marker-studio) | [MinasukiHikimuna/stash-marker-studio](https://github.com/MinasukiHikimuna/stash-marker-studio) | 33 | Oct&nbsp;2025 |
| [Stash MCP Server](https://discourse.stashapp.cc/t/stash-mcp-server/3638) | Lets AI assistants query your library.<br>[Code](https://github.com/donlothario/stash_mcp_server) | [donlothario/stash_mcp_server](https://github.com/donlothario/stash_mcp_server) | 21 | Oct&nbsp;2026 |
| [Climax](https://discourse.stashapp.cc/t/climax-stats-tracker/14335) | Desktop or Docker app that tracks viewing sessions. Pairs with Climax Bridge.<br>[Code](https://github.com/pineapplestorm/climax) | [pineapplestorm/climax](https://github.com/pineapplestorm/climax) | 7 | Oct&nbsp;2026 |
| [VidVana](https://discourse.stashapp.cc/t/vidvana-encrypted-desktop-grid-player-with-stash-integration/6442) | Windows and macOS grid player. The Stash connection needs the paid version.<br>[Code](https://github.com/thefly666/vidvana-releases) | [thefly666/vidvana-releases](https://github.com/thefly666/vidvana-releases) | 2 | Mar&nbsp;2026 |

### Userscripts

These run in your browser and need a userscript manager such as Violentmonkey.

| Name | What it does | Repository | Stars | Updated |
| --- | --- | --- | ---: | --- |
| [Stash Checker](https://discourse.stashapp.cc/t/stash-checker/3171) | Marks scenes and performers you already have while you browse other sites.<br>[Code](https://github.com/timo95/stash-checker) | [timo95/stash-checker](https://github.com/timo95/stash-checker) | 38 | Dec&nbsp;2026 |
<!-- list:end -->

## How plugins are chosen

Plugins come from the [plugin topics on the Stash forum](https://discourse.stashapp.cc/c/plugins/18), where most authors announce their work. To be listed, a plugin needs:

- an update since July 2025
- a working source URL that includes the plugin
- no deprecated, broken or unmaintained tag on the forum

Standalone apps and userscripts are listed separately, because you don't install them from inside Stash. Scrapers aren't covered, because Stash has its own [scraper list](https://stashapp.github.io/CommunityScrapers/). Plugins made mainly to find or download scenes through Whisparr, Prowlarr, torrents or Usenet aren't covered either.

**Stars** come from GitHub. **Updated** is the date of the last commit to the plugin's own folder there, or to the whole repository when the **Code** link points to it. For plugins hosted elsewhere, it's the release date in the plugin's source.

Being listed means a plugin is available and maintained. It doesn't mean its code has been reviewed or tested here.

† Made by the maintainer of this list. These plugins meet the same rules and are sorted the same way.

<!-- date:start -->
Stars and dates last refreshed on 28 December 2026.
<!-- date:end -->

## Contributing

Suggestions and corrections are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

This list isn't affiliated with the Stash project. Each plugin has its own license. The list itself is released under [CC0 1.0](LICENSE).
