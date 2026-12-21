<?php
// WP-CLI only. Validate all published pages before writing any changes.
if (!defined('WP_CLI') || !WP_CLI) exit(1);
$guides = ($args[0] ?? '') === 'guides-only';
if ($guides) array_shift($args);
$file = $guides ? 'guides-only.json' : 'launch-copy.json';
$patches = json_decode(file_get_contents('/opt/myexit/seed/' . $file), true, 512, JSON_THROW_ON_ERROR);
$updates = [];
foreach ($patches as $path => $changes) {
    $post = get_page_by_path($path);
    if (!$post || $post->post_status !== 'publish') WP_CLI::error("Missing published page: $path");
    $current = [
        'content' => $post->post_content,
        'title' => $post->post_title,
        'description' => get_post_meta($post->ID, '_myexit_description', true),
    ];
    $next = $current;
    foreach ($changes as $change) {
        ['field' => $field, 'before' => $before, 'after' => $after] = $change;
        if (!isset($next[$field]) || $before === '' || $after === '') WP_CLI::error("Invalid patch for $path");
        $old = substr_count($next[$field], $before);
        $new = substr_count($next[$field], $after);
        if (!$old && $new === 1) continue;
        if ($old !== 1 || $new) WP_CLI::error("Review changed or ambiguous $field for $path. No pages updated.");
        $next[$field] = str_replace($before, $after, $next[$field]);
    }
    if ($next !== $current) $updates[$post->ID] = [$path, $current, $next];
}
if (($args[0] ?? '') !== 'apply') {
    WP_CLI::success('Dry run. Pages to update: ' . count($updates));
    return;
}
foreach ($updates as $id => [$path, $current, $next]) {
    $post = get_post($id);
    if ($post->post_status !== 'publish' || $post->post_content !== $current['content']
        || $post->post_title !== $current['title']
        || get_post_meta($id, '_myexit_description', true) !== $current['description']) {
        WP_CLI::error("Concurrent edit on $path. Review earlier updates before retrying.");
    }
    wp_save_post_revision($id);
    $result = wp_update_post(wp_slash([
        'ID' => $id, 'post_title' => $next['title'], 'post_content' => $next['content'],
        'meta_input' => ['_myexit_description' => $next['description']],
    ]), true);
    if (is_wp_error($result)) WP_CLI::error("Update failed for $path");
    $saved = get_post($id);
    if ($saved->post_title !== $next['title'] || $saved->post_content !== $next['content']
        || get_post_meta($id, '_myexit_description', true) !== $next['description']) {
        WP_CLI::error("Readback failed for $path. Check the backup before retrying.");
    }
    WP_CLI::log("Verified $path");
}
WP_CLI::success('Pages updated: ' . count($updates) . '. Export separately.');
