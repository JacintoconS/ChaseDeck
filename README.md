# ChaseDeck

Swipe through Pokémon cards to build your chase list, like a dating app for your grails.

**Live app:** https://jacintocons.github.io/ChaseDeck/

## Features

- **Built-in guide.** A quick how-to opens on first visit; tap the **?** button anytime to see it again.
- **Swipe to sort.** Swipe right to chase a card, left to pass, or up to mark it a Grail. Undo is one tap away.
- **Build your deck.** Filter by price range (default $5+), favorite Pokémon, quick groups (Eeveelutions, starters, legendaries…), generation, card type, set, era and rarity, and deal in shuffled or release order.
- **Market signals.** Live badges from each card's recent price trend: 📈 Heating up, 💎 Possible dip, ⚠️ Overheated, 📉 Sliding.
- **Claude's picks.** A weekly list of cards worth targeting, researched by Claude, with the reasoning, sources, the price on the day of each call and a running track record. Picks come in two tiers, **Under $50** and **$50+** (by the price on the day of the call), each with its own hit rate and its own swipe deck.
- **Passed cards come back.** A card you passed returns to the deck if its price drops 20% or more, it becomes a great time to buy, or Claude picks it. Otherwise it returns after 30, 60 or 90 days (your choice, or never), mixed in at most 1 in 5 cards and tagged with the reason.
- **Should I buy / sell?** Each card gets a buy or sell rating with a points breakdown. The rating weighs where the price sits in its 1-year range, momentum, floors forming, likely buyouts, where the set is in its release and print cycle, the season, reprint risk and character demand. The rules were tested against ChaseDeck's price history since 2024, and sell targets can account for your selling fees.
- **Graded prices.** PSA 7–10 prices and population for vintage cards (PSA CardFacts), plus PSA 9/10 eBay sold medians for ~470 modern chase cards, with a grading hint when a PSA 10 is worth several times the raw price.
- **Prices.** The ~3,800 tracked chase and vintage cards use ChaseDeck's own daily TCGplayer market price (from tcgcsv.com, which copies TCGplayer's API), the same number the price charts, ratings and picks use. Other cards fall back to live lookups from TCGdex and pokemontcg.io. A card's details still show the price for each print variant when those services answer.
- **Folders.** Two fixed folders, **PC** (cards to keep) and **To flip** (cards to buy now and sell later), each with its own subfolders, plus your own folders and smart folders that fill themselves by set, Pokémon, price, status or market signal (Buy now, Consider selling). File cards right after a swipe, or select several at once.
- **Find a card.** The 🔍 button searches all ~20,000 English cards by name, set, number or rarity ("Fossil Gengar", "Umbreon VMAX", "Charizard 151", "Lugia rainbow", "Pikachu sir") and opens any card's details, price, chart, PSA prices and buy/sell rating. Cards ChaseDeck tracks daily rank first. The List tab also has a search box that filters your list or the open folder as you type.
- **Swipe defaults.** Priority has four levels (🔥 Grail, High, Medium, Someday). In deck settings you choose what a right swipe adds a card as (Medium out of the box) and, optionally, a folder it goes straight into. An up swipe always adds a Grail. Older lists and backup codes keep their priorities.
- **Folder icons.** 34 original holo-glow card icons drawn for ChaseDeck, grouped by what a folder holds: your goals (PC, flip, grail, sell, watchlist, price drop), rarities (rainbow, gold, holo, reverse holo, full art, illustration rare, shiny, ex, V), collecting (1st Edition, vintage, graded slab, booster pack, sealed, promo, tag team, master set) and card types (trainers, energy, fire, water, grass, lightning, psychic, darkness, dragon, ghost). Most take their folder's color with a foil shine; rainbow, gold and 1st Edition keep their own colors. Folders that used the old emoji switch to the matching icon automatically.
- **Reswipe a folder.** Tap 🔁 Reswipe on any folder you fill yourself to swipe back through its cards: right keeps a card, left takes it out of the folder (it stays on your chase list; in a subfolder it moves up to PC or To flip), up keeps it as a Grail. Undo works as usual.
- **Monthly picks.** Once PC or To flip has 8+ cards with 6 weeks of price history, it shows up to 10 cards that score as good buys this month, each with a max buy price. The list is set on the 1st, can be limited to an optional monthly budget, and can be empty if nothing is a good buy. To flip also shows cards to sell this month with a sell target, what you keep after fees, and a recommended profit goal you can override.
- **Surprise me.** The 🎲 button rolls random filters (an era or random sets, sometimes a generation, Pokémon group or price band) for people who just want to swipe. Your minimum price is kept; tap Reroll for a new mix.
- **Collection tracking.** Mark cards as owned, record what you paid, and see your gain at market price.
- **Chase list.** See the total left to chase, sort by priority, price, set or name, filter by rarity, and mark cards as acquired. Sorting and filtering keep your place in the list.
- **Graded or raw.** Set the version you want for each card (Raw, PSA 10, PSA 9, BGS 9.5, CGC 10).
- **Buy links.** Jump straight to TCGplayer, eBay listings, eBay sold comps and PriceCharting.
- **Export.** Copy your list as text or CSV, download a CSV, or move it between devices with a backup code.
- **Looks good.** Cards tilt in 3D with a holo foil shine, swipes use spring physics, and the theme is dark and phone-first.

## How it works

ChaseDeck is a single `index.html` file with no build step, no server and no account.

- Card data comes from the open [Pokémon TCG dataset](https://github.com/PokemonTCG/pokemon-tcg-data).
- Prices are TCGplayer market prices from [TCGdex](https://tcgdex.dev) (free, no key needed), with the [pokemontcg.io](https://pokemontcg.io) API as a backup.
- **Our own price data:** a daily GitHub Action ([`record-prices.yml`](.github/workflows/record-prices.yml)) saves TCGplayer prices for about 3,800 chase-tier and vintage cards from [tcgcsv.com](https://tcgcsv.com) (TCGdex as a fallback) into [`prices/`](prices). A one-time backfill ([`backfill-prices.yml`](.github/workflows/backfill-prices.yml)) loads history back to February 2024 from tcgcsv's daily archives: every day for the last 6 months, one point per week before that.
- **Card search:** the daily price job also rebuilds `prices/_search.json`, a small index of every English card (`scripts/build_search_index.py`), so search works across all sets without downloading them.
- **Graded prices:** a monthly GitHub Action ([`graded-prices.yml`](.github/workflows/graded-prices.yml)) copies [PSA CardFacts](https://www.psacard.com/cardfacts) data (via the public mirror at [ShafFEAR/Pokemon-Card-API](https://github.com/ShafFEAR/Pokemon-Card-API)) and the [Pokémon Card Sold-Price Reference by Grade](https://github.com/rrh1441/pokemon-card-sold-price-reference) (CC BY 4.0) into `prices/_graded.json`, and adds each month's PSA sales to `prices/_graded_hist.json`.
- Weekly picks and the reprint watch list live in [`picks.json`](picks.json) in this repo.
- Your chase list and swipes are stored in your browser's local storage. Nothing is sent to a server.

## Disclaimer

Market signals and Claude's picks are AI analysis of public market data. They can be wrong and are not financial advice.

## Security

- A strict Content Security Policy allows only the page's own script and a short list of data and image hosts.
- All card data and backup codes are validated before they are displayed.
- Links are limited to known marketplaces.
- CSV exports are protected against spreadsheet formula injection.

If you edit the script, update the `sha256-…` hash in the CSP meta tag, or the browser will block the script.

## Run it locally

Open `index.html` in any modern browser.

---

Not affiliated with The Pokémon Company, Nintendo, Creatures or Game Freak. Card images and data belong to their respective owners.
