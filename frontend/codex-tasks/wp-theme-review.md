# Task: security and correctness review of the Gen Z WordPress theme (read-only)

Review the custom WooCommerce theme in `wp-theme/genz-theme/` (PHP in inc/, templates, woocommerce/ overrides, assets/js/app.js)
and the setup scripts in `wp-theme/setup/`. Do NOT edit any file. Report findings only.

Focus on real problems, most severe first:
1. Security: unescaped output (XSS), unsanitized input, missing nonce/capability checks (admin-settings.php, pages.php track lookup,
   cart.php wc-ajax endpoint, checkout.php, account.php phone login), open redirects, information leaks (e.g. track lookup revealing
   whether an order exists), anything that lets a visitor change prices or another customer's data.
2. WooCommerce correctness: cart sync (inc/cart.php + app.js "Bag <-> WooCommerce cart"), fees, order meta, checkout posting to
   /?wc-ajax=checkout with WooCommerce field names, thank-you page, account login/registration.
3. PHP 8.4 warnings/notices that would show up in debug.log.

For each finding give: file:line, what is wrong, a concrete scenario, and the fix in one or two lines.
Skip style nits. If something is fine, don't list it. End with a one-paragraph overall verdict.
