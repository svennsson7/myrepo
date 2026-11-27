# Search Console content gaps: changes made to the Shopify store

Applied 26 Nov 2026 to ateliercandela.com through the Shopify Admin API.
Previous values are listed so each change can be reverted in Shopify admin.
Full pre-change copies of the three published blog articles are in `backups/`.

## Collections

| Handle | Change | Previous value |
| --- | --- | --- |
| `all` | SEO title → "The Grand Tour: Luxury Scented Candles \| Atelier Candela"; new English meta description | Title "Colección de Arte Aromático \| Luxury Scented Candles \| Atelier Candela"; description "Shop the Colección de Arte Aromático: seven luxury scented candles composed by master perfumer Bernhard Winkler. Clean ingredients, whole-house fragrance, $58." |
| `frontpage` | Metafield `seo.hidden = 1` (noindex, out of sitemap) | No metafield |
| `citrus` | Published to Online Store; title → "Bergamot & Citrus Candles"; new intro, SEO title and description | Title "Citrus"; description "Mandarin Coriander and Cedar Bergamot. Composed by master perfumer Bernhard Winkler."; no SEO fields; not on Online Store |
| `woody` | Published to Online Store; title → "Santal, Cardamom & Woody Candles"; new intro, SEO title and description | Title "Woody"; description "Cedar Bergamot, Santal Cardamom and Geranium Chamomile. Composed by master perfumer Bernhard Winkler."; no SEO fields; not on Online Store |
| `floral` | Published to Online Store; title → "Moroccan Rose, Gardenia & Floral Candles"; new intro (with gardenia section), SEO title and description | Title "Floral"; description "Moroccan Rose, Royal Gardenia and Mimosa Honeydew. Composed by master perfumer Bernhard Winkler."; no SEO fields; not on Online Store |
| `best-sellers` | Published to Online Store; SEO title and description added | No SEO fields; not on Online Store |

## Products (search title and meta description only)

All seven single candles had no meta description; each now has one.

| Product | SEO title | Previous SEO title |
| --- | --- | --- |
| Geranium Chamomile | Chamomile Candle: Geranium Chamomile, Luxury Soy \| Atelier Candela | Geranium Chamomile Candle – Luxury Soy \| Atelier Candela |
| Mimosa Honeydew | Mimosa Honeydew Candle: Mimosa & Melon Soy Candle \| Atelier Candela | Mimosa Honeydew Candle – Luxury Soy \| Atelier Candela |
| Cedar Bergamot, Santal Cardamom, Moroccan Rose, Royal Gardenia, Mandarin Coriander | unchanged | – |

## Blog

| Item | Change | Previous value |
| --- | --- | --- |
| Blog `news` | Title → "Journal: Luxury Candle Guides & Stories" | "Blogs" |
| Article `a-symphony-of-scent-…` | Rewritten as "What Makes a Handmade Luxury Candle Worth Buying"; new title tag and description; URL unchanged | See `backups/` |
| Article `indulge-in-the-luxurious-scent-of-our-handcrafted-mimosa-honeydew-candle` | Rewritten as "Mimosa Honeydew: A Fruit-Floral Candle Guide"; new title tag and description; URL unchanged | See `backups/` |
| Article `chamomile-and-geranium-candles` | New, published | – |

## Pages and redirects

| Item | Change |
| --- | --- |
| `/pages/faq` | New page "Candle Care, Shipping & Scent FAQs", published. Shipping and returns answers are taken from the store's shipping and refund policies. |
| `/collections/the-grand-tour` | New 301 → `/collections/all` |
| `/products/mothers-map` | New 301 → `/collections/all` |

## Not done

These need theme-file access, which the Shopify connector refused, or sit outside Shopify's API.

- H1 fixes: homepage, About, Contact (no H1); Wholesale and Reviews (H1 "Wholesaler").
- Wholesale page rewrite: the page body is empty in Shopify, so its content lives in the theme.
- Duplicate Product schema and heavy scripts on product pages.
- `www.ateliercandela.com` returning HTTP 402: a domain setting.
- Not linked from the navigation: the four collections and the FAQ page.
