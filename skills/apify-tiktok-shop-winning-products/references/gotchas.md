# Gotchas: TikTok Shop winning products and seller audit

Cost guardrails, error recovery and pitfalls. The agent reads this on demand when building inputs or
when a run fails.

## Cost guardrails

All three Actors are `PAY_PER_EVENT`. Check the live model and prices with
`apify actors info "ACTOR_ID" --json --user-agent apify-awesome-skills/apify-tiktok-shop-winning-products 2>/dev/null`
(look at `pricingInfos`).

| Input | Billed rows, worst case | Free plan cost |
|-------|-------------------------|----------------|
| best sellers, 1 category x 25 | 25 | ~$0.06 |
| best sellers, `["all"]` x 100 | 2,800 | ~$7.00 |
| keyword search, 5 queries x 20 | 100 | ~$0.30 |
| seller audit, 10 stores x 100 | 1,000 | ~$2.50 |

### Confirmation thresholds (suggested)

- Estimated cost **> $5**: warn the user.
- Estimated cost **> $20**: require explicit confirmation before running.
- Always present cost as a rough estimate ("around $X").
- For scheduled or agent-driven runs, set `maxTotalChargeUsd` in the input; the Actor stops cleanly
  before the cap.

## Common errors

| Error | Cause | Fix |
|-------|-------|-----|
| Row with `status: "error"`, `error_code: "INVALID_STORE_URL"` | The store URL or seller ID is malformed or does not exist | Use the numeric `seller_id` from a product row, or a `https://shop.tiktok.com/us/store/<name>/<id>` URL |
| Error row for a category or keyword, zero products | TikTok served a block or empty page for that target | Retry later or with fewer targets; error rows are not billed as products |
| Input rejected for `maxProductsPerCategory` / `maxProductsPerTarget` / `maxProductsPerStore` | Outside 1-100 | Clamp to 1-100; split larger jobs across more categories or runs |
| `Actor not found` | Typo in the Actor ID | Use the exact IDs from `references/actor-index.md` |
| Run status `FAILED` or `TIMED-OUT` | Very large sweep or upstream slowness | Lower the per-target cap, split `["all"]` into batches, or pass `--timeout <seconds>` |

## Actor-specific notes

### `studio001/tiktok-shop-best-sellers-scraper`

- `estimated_gmv_usd` is current price x lifetime `sold_count`. It is a ranking signal, not revenue.
- Sanity-check price outliers before reporting a GMV winner: a misread `price_usd` inflates
  `estimated_gmv_usd` by orders of magnitude. Re-check with the products API in `mode: "product"`.
- `rank_position` is assigned after deduplication across all requested categories, so it is a rank
  within the whole run, not within each category. Filter by `category_id` to rank per category.
- `minSoldCount`, `maxPriceUsd` and `minRating` filter before delivery; filtered products are not billed.

### `studio001/tiktok-shop-products-sellers-api`

- `mode` defaults to `category`. Set it explicitly (`keyword`, `product`, `store`) or use `auto` to route
  by whichever input array you filled.
- Leave `includeProductDetails` off. TikTok answers product pages with a bot check since December 2026, so variant stock, specifications and review text are not available (0 of 24 product URLs on 2026-12-24).
  With it on, a run returns the list row at the list price.

### `studio001/tiktok-shop-seller-store-scraper`

- Shop fields repeat on every product row. Report them once per `shop_id`.
- `store_catalog_stats` (average price, discount, rating, sold-count sum) covers the catalog items the
  run fetched (`catalog_items_extracted`), not the whole catalog. `shop_on_sell_product_count` is the
  seller's full listing count. Its averages inherit any price outlier, so read them with the outlier
  check above.
- `skus[]` and `total_stock` stay empty, also with `includeSkuDetails: true`: product pages are not available right now.
