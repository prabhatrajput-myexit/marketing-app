<?php
// WP-CLI migration for the reviewed December 21 website policy and new pages.
// Do not replace edited pages, drafts or existing paths. Preflight before apply.
if (!defined('WP_CLI') || !WP_CLI) exit(1);
$seed = json_decode(file_get_contents('/opt/myexit/seed/content.json'), true, 512, JSON_THROW_ON_ERROR);
$pages = array_column($seed, null, 'path');
$previous_privacy = 'b661aa4846d8851048e23663b9457a81cbe02920518a862293d3d70ef5ae114f';
$read = static function ($post) {
    return [$post->post_title, $post->post_content, get_post_meta($post->ID, '_myexit_description', true)];
};
$changes = [];
foreach (['privacy', 'terms', 'cookies', 'disclaimer', 'contact'] as $slug) {
    if (empty($pages[$slug]['content'])) WP_CLI::error("Missing seed for $slug");
    $item = $pages[$slug];
    $target = [$item['title'], $item['content'], $item['description']];
    $existing = get_page_by_path($slug);
    if ($existing) {
        if ($existing->post_type !== 'page' || $existing->post_status !== 'publish') WP_CLI::error("Reserved slug: $slug");
        $before = $read($existing);
        if ($before === $target) continue;
        if ($slug !== 'privacy' || hash('sha256', implode("\n", $before)) !== $previous_privacy) {
            WP_CLI::error("Existing edits on $slug. Review before applying.");
        }
    } elseif ($slug === 'privacy' || url_to_postid(home_url("/$slug/"))) {
        WP_CLI::error("Unexpected routing for $slug");
    }
    $changes[$slug] = [$existing->ID ?? 0, $target];
}
if (($args[0] ?? '') !== 'apply') {
    WP_CLI::success('Dry run. Pages to change: ' . count($changes));
    return;
}
$author = get_page_by_path('privacy')->post_author;
foreach ($changes as $slug => [$id, $target]) {
    $existing = get_page_by_path($slug);
    if (($existing->ID ?? 0) !== $id || ($id && ($existing->post_status !== 'publish'
        || hash('sha256', implode("\n", $read($existing))) !== $previous_privacy))) {
        WP_CLI::error("Concurrent change on $slug. Check earlier updates.");
    }
    $fields = ['post_title' => $target[0], 'post_content' => $target[1],
               'meta_input' => ['_myexit_description' => $target[2]]];
    if ($id) {
        wp_save_post_revision($id);
        $result = wp_update_post(wp_slash($fields + ['ID' => $id]), true);
    } else {
        $result = wp_insert_post(wp_slash($fields + ['post_type' => 'page', 'post_name' => $slug,
            'post_author' => $author, 'post_status' => 'publish', 'comment_status' => 'closed',
            'ping_status' => 'closed']), true);
    }
    if (is_wp_error($result)) WP_CLI::error("Write failed for $slug");
    $saved = get_post($result);
    if ($saved->post_name !== $slug || $saved->post_status !== 'publish' || $read($saved) !== $target) {
        WP_CLI::error("Readback failed for $slug. Check earlier updates before retrying.");
    }
    WP_CLI::log("Verified $slug");
}
WP_CLI::success('Pages changed: ' . count($changes) . '. Export separately.');
