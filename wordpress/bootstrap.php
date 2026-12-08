<?php
// Run once through WP-CLI after installation. Existing content is never overwritten.
if (!defined('WP_CLI') || !WP_CLI) exit(1);
$seed = json_decode(file_get_contents('/opt/myexit/seed/content.json'), true, 512, JSON_THROW_ON_ERROR);
if (!get_option('myexit_bootstrapped')) {
    foreach (['hello-world','sample-page'] as $slug) {
        $sample=get_page_by_path($slug,OBJECT,['post','page']);
        if ($sample && in_array($sample->post_title,['Hello world!','Sample Page'],true)) wp_delete_post($sample->ID,true);
    }
}
$ids = [];
foreach ($seed as $item) {
    $existing = get_page_by_path($item['path']);
    if ($existing) { $ids[$item['path']]=$existing->ID; if(!$existing->post_author) wp_update_post(['ID'=>$existing->ID,'post_author'=>1]); continue; }
    $parent = dirname($item['path']);
    $id=wp_insert_post(['post_type'=>'page','post_status'=>'publish','post_author'=>1,'post_title'=>$item['title'],'post_name'=>basename($item['path']),'post_parent'=>$ids[$parent] ?? 0,'post_content'=>$item['content']], true);
    if (is_wp_error($id)) WP_CLI::error($id->get_error_message());
    update_post_meta($id, '_myexit_description', $item['description']);
    $ids[$item['path']]=$id;
}
update_option('show_on_front','page');
update_option('page_on_front',$ids['home']);
update_option('blog_public',0);
update_option('users_can_register',0);
update_option('timezone_string','America/New_York');
update_option('default_comment_status','closed');
update_option('default_ping_status','closed');
update_option('permalink_structure','/%postname%/');
$menu=wp_get_nav_menu_object('MyExit navigation');
if (!$menu) {
    $menu_id=wp_create_nav_menu('MyExit navigation');
    foreach (['Why MyExit'=>'why-myexit','How it works'=>'how-it-works','Resources'=>'resources','FAQs'=>'questions'] as $label=>$anchor) wp_update_nav_menu_item($menu_id,0,['menu-item-title'=>$label,'menu-item-url'=>home_url('/#'.$anchor),'menu-item-status'=>'publish','menu-item-type'=>'custom']);
    set_theme_mod('nav_menu_locations',['primary'=>$menu_id]);
}
$options=Simply_Static\Options::instance();
$options->set('crawlers',['home','post_type','theme_assets'])->set('post_types',['page','post'])->set('post_types_configured',true);
foreach (['delivery_method'=>'local','destination_url_type'=>'relative','relative_path'=>'/','local_dir'=>'/var/lib/myexit/releases/unassigned','clear_directory_before_export'=>false,'generate_404'=>true,'add_feeds'=>false,'add_sitemap'=>false,'additional_urls'=>home_url('/sitemap.xml')."\n".home_url('/robots.txt')] as $key=>$value) $options->set($key,$value);
$options->save();
update_option('myexit_bootstrapped',true,false);
flush_rewrite_rules();
WP_CLI::success('MyExit content, navigation and free exporter configured. Existing content was preserved.');
