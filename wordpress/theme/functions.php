<?php
defined('ABSPATH') || exit;
add_action('after_setup_theme', function () {
    add_theme_support('title-tag');
    add_theme_support('post-thumbnails');
    add_theme_support('editor-styles');
    add_theme_support('responsive-embeds');
    add_editor_style('assets/style.css');
    register_nav_menus(['primary' => 'Main navigation']);
});
add_action('wp_enqueue_scripts', function () {
    wp_enqueue_style('myexit', get_template_directory_uri() . '/assets/style.css', [], '0.1.0');
    wp_enqueue_style('myexit-stores', get_template_directory_uri() . '/assets/store-buttons.css', ['myexit'], '0.1.0');
    wp_enqueue_style('myexit-theme', get_stylesheet_uri(), ['myexit'], wp_get_theme()->get('Version'));
    wp_enqueue_script('myexit', get_template_directory_uri() . '/assets/site.js', [], '0.1.0', ['strategy' => 'defer']);
});

// Unverified store listings intentionally remain visible but cannot navigate.
// Render native disabled buttons, never placeholder links or click handlers.
function myexit_store_buttons($placement = 'home') {
    $placement = $placement === 'footer' ? 'footer' : 'home';
    $status_id = 'myexit-store-status-' . $placement;
    $anchor = $placement === 'home' ? ' id="get-app"' : '';
    return '<div class="store-downloads"' . $anchor . '>'
        . '<h3>Get the MyExit mobile app</h3>'
        . '<p class="store-status" id="' . esc_attr($status_id) . '">Not available yet. Downloads are currently disabled.</p>'
        . '<div class="store-buttons" role="group" aria-label="Mobile app downloads">'
        . '<button class="button" type="button" disabled aria-describedby="' . esc_attr($status_id) . '">Download on the App Store</button>'
        . '<button class="button" type="button" disabled aria-describedby="' . esc_attr($status_id) . '">Get it on Google Play</button>'
        . '</div></div>';
}
add_shortcode('myexit_store_buttons', function () { return myexit_store_buttons(); });
add_action('init', function () {
    register_post_meta('page', '_myexit_description', ['type'=>'string', 'single'=>true, 'show_in_rest'=>true, 'sanitize_callback'=>'sanitize_text_field', 'auth_callback'=>function(){return current_user_can('edit_pages');}]);
    register_post_meta('post', '_myexit_description', ['type'=>'string', 'single'=>true, 'show_in_rest'=>true, 'sanitize_callback'=>'sanitize_text_field', 'auth_callback'=>function(){return current_user_can('edit_posts');}]);
});
add_action('add_meta_boxes', function () {
    foreach (['page', 'post'] as $type) {
        add_meta_box('myexit-seo', 'Search description', function ($post) {
            wp_nonce_field('myexit_seo', 'myexit_seo_nonce');
            echo '<label for="myexit-description">Describe this page for search previews.</label><textarea id="myexit-description" name="myexit_description" rows="3" style="width:100%">' . esc_textarea(get_post_meta($post->ID, '_myexit_description', true)) . '</textarea>';
        }, $type);
    }
});
add_action('save_post', function ($id) {
    if (!isset($_POST['myexit_seo_nonce']) || !wp_verify_nonce(sanitize_text_field(wp_unslash($_POST['myexit_seo_nonce'])), 'myexit_seo') || !current_user_can('edit_post', $id) || wp_is_post_revision($id)) return;
    if (isset($_POST['myexit_description'])) update_post_meta($id, '_myexit_description', sanitize_text_field(wp_unslash($_POST['myexit_description'])));
});
add_filter('document_title_parts', function ($parts) {
    if (is_front_page()) $parts['title'] = 'MyExit | Business valuation and exit planning guides';
    return $parts;
});
remove_action('wp_head', 'rel_canonical');
add_action('wp_head', function () {
    $assets = get_template_directory_uri() . '/assets/';
    foreach ([16, 32, 192, 512] as $size) {
        printf('<link rel="icon" type="image/png" sizes="%1$dx%1$d" href="%2$s">', $size, esc_url($assets . "icon-$size.png"));
    }
    echo '<link rel="apple-touch-icon" sizes="180x180" href="' . esc_url($assets . 'apple-touch-icon.png') . '">';
    echo '<link rel="icon" type="image/svg+xml" sizes="any" href="' . esc_url($assets . 'mark.svg') . '">';
    if (is_404()) {
        echo '<meta name="description" content="Page not found. Return to MyExit to explore the business planning guides.">';
        return;
    }
    $description = get_post_meta(get_queried_object_id(), '_myexit_description', true) ?: 'Understand your business and plan your next chapter with MyExit.';
    $path = is_front_page() ? '/' : wp_parse_url(get_permalink(), PHP_URL_PATH);
    $canonical = 'https://www.myexit.com' . ($path ?: '/');
    echo '<meta name="description" content="' . esc_attr($description) . '">';
    echo '<link rel="canonical" href="' . esc_url($canonical) . '">';
    echo '<meta property="og:title" content="' . esc_attr(wp_get_document_title()) . '">';
    echo '<meta property="og:description" content="' . esc_attr($description) . '">';
    echo '<meta property="og:type" content="website"><meta property="og:url" content="' . esc_url($canonical) . '">';
});
// Keep exports free of WordPress runtime endpoints, admin toolbar and emoji calls.
add_filter('show_admin_bar', '__return_false');
remove_action('wp_head', 'rsd_link');
remove_action('wp_head', 'wp_generator');
remove_action('wp_head', 'rest_output_link_wp_head');
remove_action('wp_head', 'wp_oembed_add_discovery_links');
remove_action('wp_head', 'wp_oembed_add_host_js');
remove_action('wp_head', 'print_emoji_detection_script', 7);
remove_action('wp_print_styles', 'print_emoji_styles');
add_filter('wp_speculation_rules_configuration', '__return_null');
