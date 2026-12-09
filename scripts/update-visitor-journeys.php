<?php
// Mount this file read-only, then `wp eval-file /opt/myexit/update-visitor-journeys.php [apply]`.
// Dry-run by default. Check every replacement before changing any page; never reseed the CMS.
if (!defined('WP_CLI') || !WP_CLI) exit(1);
$patches = json_decode(file_get_contents('/opt/myexit/seed/visitor-journeys.json'), true, 512, JSON_THROW_ON_ERROR);
$updates = [];
foreach ($patches as $path => $changes) {
    $post = get_page_by_path($path);
    if (!$post || $post->post_status !== 'publish') WP_CLI::error('Expected published page missing: ' . $path);
    $content = $post->post_content;
    foreach ($changes as $change) {
        if (substr_count($content, $change['after']) === 1) continue;
        $count = substr_count($content, $change['before']);
        if ($count !== 1) WP_CLI::error('Content changed; review the replacement for ' . $path . ' before applying. No pages updated.');
        $content = str_replace($change['before'], $change['after'], $content);
    }
    if ($content !== $post->post_content) $updates[] = ['ID' => $post->ID, 'post_content' => $content];
}
if (($args[0] ?? '') !== 'apply') {
    WP_CLI::success('Dry run: ' . count($updates) . ' pages ready; existing edits outside the checked text are preserved.');
    return;
}
foreach ($updates as $update) {
    wp_save_post_revision($update['ID']);
    $result = wp_update_post(wp_slash($update), true);
    if (is_wp_error($result)) WP_CLI::error($result->get_error_message());
}
WP_CLI::success('Updated ' . count($updates) . ' pages. Publish to DEV separately.');
