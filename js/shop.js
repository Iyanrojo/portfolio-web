/* PRINTS SHOP SETTINGS — the only file to edit to open the shop.
   Payment: Stripe Payment Links (no server, no monthly fee; Stripe keeps a small fee per sale).
   1. In Stripe, create one Payment Link per size, with "Collect customers' addresses" (shipping) turned on.
   2. Paste each link below in "link" and set the price shown on the page.
   The photo reference (IR-05…) travels with the order as client_reference_id and appears in the Stripe payment.
   A size with no link shows "Coming soon" instead of the buy button. */
window.SHOP = {
  currency: "€",
  // Shipping shown in the shop; Stripe charges it. Each size has two links: "link" (Stripe accepts addresses in Spain only)
  // and "link_intl" (every other country). To change an amount, change the shipping rate in Stripe too.
  shipping: 5,
  shipping_intl: 12,
  sizes: [
    { id: "small",  en: "Small",  es: "Pequeña", dims: "18 × 18 cm or 21 × 14 cm", dims_es: "18 × 18 cm o 21 × 14 cm", price: 35, link: "https://buy.stripe.com/aFa3coaTm2Gm68x7WpdQQ02", link_intl: "https://buy.stripe.com/5kQ00c5z24OucwVfoRdQQ05",
      // Sale sizes, square and rectangular photos (long side first); the lab paper, trimmed, is about 18.6 × 18.6 and 21.3 × 14.3. The shop shows the one of each photo.
      square: [18, 18], rect: [21, 14] },
    { id: "medium", en: "Medium", es: "Mediana", dims: "21 × 29.7 cm (A4)", dims_es: "21 × 29,7 cm (A4)", price: 65, link: "https://buy.stripe.com/aFa3co9Pi94K9kJccFdQQ03", link_intl: "https://buy.stripe.com/14A5kw1iM6WC7cB7WpdQQ04" }
  ],
  // Leave empty to offer every photo in the gallery; or list the references on sale, e.g. ["02","19","53"].
  only: [],
  // Gallery photos NOT offered as prints.
  exclude: ["03", "08", "09", "11", "14", "17", "18", "19", "20", "23", "26", "28", "34", "40", "43", "44", "45", "46", "47", "48", "49", "50", "51", "53", "54", "57", "62", "63", "67", "68", "69", "70", "71", "72", "75"]
};
