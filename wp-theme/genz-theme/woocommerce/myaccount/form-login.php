<?php
/**
 * Log in / create account.
 *
 * Overrides WooCommerce's myaccount/form-login.php (template version 9.9.0).
 *
 * @package GenZ
 */

defined( 'ABSPATH' ) || exit;

$genz_eye = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
$genz_pw  = function ( $id, $name, $ac ) use ( $genz_eye ) {
	printf(
		'<div class="pw-wrap"><input id="%1$s" name="%2$s" type="password" autocomplete="%3$s" required minlength="6"><button class="pw-eye" type="button" data-pw-toggle="%1$s" aria-label="%4$s" aria-pressed="false">%5$s</button></div>',
		esc_attr( $id ),
		esc_attr( $name ),
		esc_attr( $ac ),
		esc_attr__( 'Show password', 'genz' ),
		$genz_eye // phpcs:ignore WordPress.Security.EscapeOutput -- static SVG.
	);
};
$genz_reg  = 'yes' === get_option( 'woocommerce_enable_myaccount_registration' );
$genz_tab  = ( $genz_reg && isset( $_POST['register'] ) ) ? 'register' : 'login'; // phpcs:ignore WordPress.Security.NonceVerification.Missing -- only picks the open tab.
$genz_tick = genz_icon( 'check' );

do_action( 'woocommerce_before_customer_login_form' );
?>
<div class="wrap pg">
	<?php genz_crumbs( array( array( 'My account', '' ) ) ); ?>
	<h1 class="sr-only"><?php esc_html_e( 'My account', 'genz' ); ?></h1>
	<?php wc_print_notices(); ?>

	<section class="acct" id="acct-auth">
		<div class="acct-visual">
			<img src="<?php echo esc_url( GENZ_URI . '/assets/img/generated/col-new.webp' ); ?>" alt="" width="800" height="1000" loading="lazy">
			<div class="acct-visual-text">
				<span class="pg-kicker"><?php esc_html_e( 'Gen Z club', 'genz' ); ?></span>
				<h2 class="pg-title"><?php esc_html_e( 'Your jewellery, your account.', 'genz' ); ?></h2>
				<ul class="ticks light">
					<li><?php echo $genz_tick; // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Track every order in one place', 'genz' ); ?></li>
					<li><?php echo $genz_tick; // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Faster checkout, address saved', 'genz' ); ?></li>
					<li><?php echo $genz_tick; // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'See your order history', 'genz' ); ?></li>
					<li><?php echo $genz_tick; // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'First to know about new drops', 'genz' ); ?></li>
				</ul>
			</div>
		</div>

		<div class="acct-card">
			<?php if ( $genz_reg ) : ?>
				<div class="tabs" role="tablist">
					<button class="tab<?php echo 'login' === $genz_tab ? ' on' : ''; ?>" type="button" role="tab" aria-selected="<?php echo 'login' === $genz_tab ? 'true' : 'false'; ?>" aria-controls="tab-login" id="t-login" data-tab="login"><?php esc_html_e( 'Log in', 'genz' ); ?></button>
					<button class="tab<?php echo 'register' === $genz_tab ? ' on' : ''; ?>" type="button" role="tab" aria-selected="<?php echo 'register' === $genz_tab ? 'true' : 'false'; ?>" aria-controls="tab-register" id="t-register" data-tab="register"><?php esc_html_e( 'Create account', 'genz' ); ?></button>
				</div>
			<?php endif; ?>

			<form class="tab-panel woocommerce-form woocommerce-form-login login" id="tab-login" role="tabpanel" aria-labelledby="t-login" method="post"<?php echo 'login' === $genz_tab ? '' : ' hidden'; ?>>
				<?php do_action( 'woocommerce_login_form_start' ); ?>
				<h2 class="acct-h"><?php esc_html_e( 'Welcome back 👋', 'genz' ); ?></h2>
				<p class="acct-sub"><?php esc_html_e( 'Log in with your mobile number or email.', 'genz' ); ?></p>
				<div class="field"><label for="username"><?php esc_html_e( 'Mobile number or email', 'genz' ); ?></label>
					<input id="username" name="username" type="text" autocomplete="username" placeholder="03XX XXXXXXX" required value="<?php echo ( ! empty( $_POST['username'] ) ) ? esc_attr( wp_unslash( $_POST['username'] ) ) : ''; // phpcs:ignore WordPress.Security.NonceVerification.Missing, WordPress.Security.ValidatedSanitizedInput.InputNotSanitized ?>"></div>
				<div class="field"><label for="password"><?php esc_html_e( 'Password', 'genz' ); ?></label><?php $genz_pw( 'password', 'password', 'current-password' ); ?></div>
				<?php do_action( 'woocommerce_login_form' ); ?>
				<div class="acct-row">
					<label class="chk"><input name="rememberme" type="checkbox" value="forever" checked> <?php esc_html_e( 'Keep me logged in', 'genz' ); ?></label>
					<a class="link-btn" href="<?php echo esc_url( wp_lostpassword_url() ); ?>"><?php esc_html_e( 'Forgot password?', 'genz' ); ?></a>
				</div>
				<?php wp_nonce_field( 'woocommerce-login', 'woocommerce-login-nonce' ); ?>
				<button class="btn btn-dark btn-block" type="submit" name="login" value="<?php esc_attr_e( 'Log in', 'genz' ); ?>"><?php esc_html_e( 'Log in', 'genz' ); ?></button>
				<?php do_action( 'woocommerce_login_form_end' ); ?>
			</form>

			<?php if ( $genz_reg ) : ?>
				<form class="tab-panel woocommerce-form woocommerce-form-register register" id="tab-register" role="tabpanel" aria-labelledby="t-register" method="post"<?php echo 'register' === $genz_tab ? '' : ' hidden'; ?> <?php do_action( 'woocommerce_register_form_tag' ); ?>>
					<?php do_action( 'woocommerce_register_form_start' ); ?>
					<h2 class="acct-h"><?php esc_html_e( 'Join Gen Z ✨', 'genz' ); ?></h2>
					<p class="acct-sub"><?php esc_html_e( 'Takes 20 seconds. No spam, promise.', 'genz' ); ?></p>
					<div class="field"><label for="genz_name"><?php esc_html_e( 'Full name', 'genz' ); ?></label><input id="genz_name" name="genz_name" type="text" autocomplete="name" required></div>
					<div class="field"><label for="genz_phone"><?php esc_html_e( 'Mobile number', 'genz' ); ?></label><input id="genz_phone" name="genz_phone" type="tel" autocomplete="tel" placeholder="03XX XXXXXXX" required></div>
					<div class="field"><label for="reg_email"><?php esc_html_e( 'Email', 'genz' ); ?></label><input id="reg_email" name="email" type="email" autocomplete="email" required></div>
					<?php if ( 'no' === get_option( 'woocommerce_registration_generate_password' ) ) : ?>
						<div class="field"><label for="reg_password"><?php esc_html_e( 'Password', 'genz' ); ?> <span class="opt"><?php esc_html_e( '(6+ characters)', 'genz' ); ?></span></label><?php $genz_pw( 'reg_password', 'password', 'new-password' ); ?></div>
					<?php endif; ?>
					<?php do_action( 'woocommerce_register_form' ); ?>
					<?php wp_nonce_field( 'woocommerce-register', 'woocommerce-register-nonce' ); ?>
					<button class="btn btn-dark btn-block" type="submit" name="register" value="<?php esc_attr_e( 'Create account', 'genz' ); ?>"><?php esc_html_e( 'Create account', 'genz' ); ?></button>
					<?php do_action( 'woocommerce_register_form_end' ); ?>
				</form>
			<?php endif; ?>

			<div class="acct-or"><span><?php esc_html_e( 'or', 'genz' ); ?></span></div>
			<a class="wa-order" href="<?php echo esc_url( genz_wa_url() ); ?>" rel="noopener"><?php echo genz_icon( 'wa' ); // phpcs:ignore WordPress.Security.EscapeOutput ?> <?php esc_html_e( 'Need help? WhatsApp us', 'genz' ); ?></a>
			<p class="acct-guest"><?php esc_html_e( 'Just want to order?', 'genz' ); ?> <a href="<?php echo esc_url( wc_get_page_permalink( 'shop' ) ); ?>"><?php esc_html_e( 'Check out as a guest', 'genz' ); ?></a> — <?php esc_html_e( 'no account needed.', 'genz' ); ?></p>
		</div>
	</section>
</div>
<?php
do_action( 'woocommerce_after_customer_login_form' );
