<!doctype html>
<html <?php language_attributes(); ?>>
<head><meta charset="<?php bloginfo('charset'); ?>"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#102846"><?php wp_head(); ?></head>
<body <?php body_class(); ?>><?php wp_body_open(); ?>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="container nav-row">
<a class="brand" href="<?php echo esc_url(home_url('/')); ?>" aria-label="MyExit home"><img src="<?php echo esc_url(get_template_directory_uri().'/assets/mark.svg'); ?>" alt="" width="34" height="34">MyExit<span class="brand-period">.</span></a>
<button class="menu-toggle" aria-label="Open navigation" aria-expanded="false" aria-controls="main-navigation"><span></span><span></span></button>
<nav id="main-navigation" aria-label="Main navigation">
<?php $locations=get_nav_menu_locations(); foreach (wp_get_nav_menu_items($locations['primary'] ?? 0) ?: [] as $item) { echo '<a href="'.esc_url($item->url).'">'.esc_html($item->title).'</a>'; } ?>
<a href="/go/app" rel="noreferrer">Open app</a>
<button class="button button-small" data-open="planner">Find my starting point</button>
</nav></div></header>
