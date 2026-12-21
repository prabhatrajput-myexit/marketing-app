<?php
/** Plugin Name: MyExit DEV publishing
 * Description: Free Simply Static export, immutable handoff and owner-facing status.
 */
defined('ABSPATH') || exit;

function myexit_release_root() { return getenv('MYEXIT_RELEASE_ROOT') ?: '/var/lib/myexit/releases'; }
function myexit_release_state() { return get_option('myexit_release_state', []); }
function myexit_content_changed() { update_option('myexit_content_revision', wp_generate_uuid4(), false); }
add_action('save_post', 'myexit_content_changed');
add_action('deleted_post', 'myexit_content_changed');
add_action('wp_update_nav_menu', 'myexit_content_changed');
add_action('updated_post_meta', function($meta_id,$post_id,$key){if(in_array($key,['_myexit_description','_wp_attachment_metadata'],true))myexit_content_changed();},10,3);
add_action('updated_option',function($key){if(in_array($key,['blogname','blogdescription','theme_mods_myexit','stylesheet','template','permalink_structure'],true))myexit_content_changed();});
add_filter('xmlrpc_enabled','__return_false');
add_filter('ss_allow_relative_root','__return_true');
// /go/ is an edge route, never a WordPress page or an application export.
add_filter('ss_excluded_by_default',function($excluded){$excluded[]='/go';return $excluded;});
add_action('template_redirect',function(){
    $path=wp_parse_url($_SERVER['REQUEST_URI'] ?? '/',PHP_URL_PATH);
    if (!in_array($path,['/go/app','/go/app/'],true)) return;
    if (!in_array($_SERVER['REQUEST_METHOD'] ?? 'GET',['GET','HEAD'],true)) { status_header(405);exit; }
    nocache_headers();
    header('Referrer-Policy: no-referrer');
    // Editor previews use the same authenticated DEV route as the exported site.
    wp_redirect('https://dev.myexit.com/go/app',302,'MyExit DEV');exit;
},0);
add_filter('robots_txt',function(){return "User-agent: *\nDisallow: /\n";});
add_filter('wp_sitemaps_enabled','__return_false');
add_filter('ss_theme_asset_crawler_directories',function(){return [['basedir'=>get_template_directory().'/assets','baseurl'=>get_template_directory_uri().'/assets','slug'=>'myexit']];});

// Access the same CMS over loopback when its public name is protected by identity.
// This changes outbound requests only; it does not create a public authentication bypass.
add_filter('pre_http_request', function($pre,$args,$url) {
    if ($pre !== false || defined('MYEXIT_LOOPBACK_FETCH')) return $pre;
    $home=untrailingslashit(home_url());
    if (strpos($url,$home.'/') !== 0 || $home==='http://localhost:8087') return $pre;
    $args['headers']['Host']=wp_parse_url($home,PHP_URL_HOST);
    $args['headers']['X-Forwarded-Proto']=wp_parse_url($home,PHP_URL_SCHEME);
    return wp_remote_request('http://127.0.0.1:8087'.substr($url,strlen($home)),$args);
},10,3);

// Canonical addresses are production metadata; DEV indexing is blocked separately.
add_action('init',function(){add_rewrite_rule('^sitemap\.xml$','index.php?myexit_sitemap=1','top');});
add_filter('query_vars',function($vars){$vars[]='myexit_sitemap';return $vars;});
add_action('template_redirect',function(){
    if (!get_query_var('myexit_sitemap')) return;
    header('Content-Type: application/xml; charset=utf-8');
    echo '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">';
    foreach(get_posts(['post_type'=>['page','post'],'post_status'=>'publish','numberposts'=>-1]) as $post){
        $path=wp_parse_url(get_permalink($post),PHP_URL_PATH);
        echo '<url><loc>'.esc_html('https://www.myexit.com'.$path).'</loc></url>';
    }
    echo '</urlset>';exit;
});

function myexit_start_export($guides_candidate = false) {
    if ($guides_candidate && !(defined('WP_CLI') && WP_CLI)) {
        return new WP_Error('cli_required', 'Launch candidate preparation requires WP-CLI.');
    }
    if (!class_exists('Simply_Static\\Plugin')) return new WP_Error('missing_exporter','Simply Static Free is not installed.');
    $state=myexit_release_state();
    if (in_array($state['status'] ?? '',['exporting','packaging'],true)) return new WP_Error('busy','An export is already running.');
    $id=gmdate('YmdHis').'-'.bin2hex(random_bytes(8));
    $path=myexit_release_root().'/'.$id;
    $plugin=Simply_Static\Plugin::instance();
    $started=$plugin->run_static_export(0,'export',function()use($id,$path,$guides_candidate){
        if (!wp_mkdir_p($path.'/site')) return false;
        $state=['id'=>$id,'status'=>'exporting','started_at'=>gmdate('c'),'source_revision'=>get_option('myexit_content_revision','initial'),'actor'=>get_current_user_id()];
        if ($guides_candidate) $state['profile']='public-guides';
        update_option('myexit_release_state',$state,false);
        Simply_Static\Options::instance()->set('local_dir',$path.'/site')->set('delivery_method','local')->save();
        return 'export';
    },function(){ $state=myexit_release_state();$state['status']='failed';$state['message']='Export could not start.';update_option('myexit_release_state',$state,false); });
    return $started ? $id : new WP_Error('start_failed','Export could not start. Check the Simply Static activity log.');
}

add_action('ss_completed',function($result,$message=''){
    $state=myexit_release_state();
    if (($state['status'] ?? '')!=='exporting') return;
    $root=myexit_release_root().'/'.$state['id'];
    if ($result!=='success' || ($state['source_revision'] ?? '')!==get_option('myexit_content_revision','initial')) {
        $state['status']='failed';
        $state['message']=$result==='success' ? 'Content changed during export. Publish again to capture one complete version.' : 'The export failed. Review Simply Static, then retry.';
    } else {
        $state['status']='exported';$state['completed_at']=gmdate('c');$state['message']='Export complete. Awaiting release validation and DEV deployment.';
        // A worker consumes this terminal-success marker, never a partially copied folder.
        $json=wp_json_encode($state,JSON_PRETTY_PRINT|JSON_UNESCAPED_SLASHES);
        if (file_put_contents($root.'/ready.json.tmp',$json,LOCK_EX)===false || !rename($root.'/ready.json.tmp',$root.'/ready.json')) {
            $state['status']='failed';$state['message']='Unable to hand off the completed export.';
        }
    }
    update_option('myexit_release_state',$state,false);
},10,2);

add_action('admin_menu',function(){add_menu_page('MyExit publishing','Publish to DEV','publish_pages','myexit-publishing','myexit_publishing_page','dashicons-cloud-upload',3);});
function myexit_publishing_page(){
    if(!current_user_can('publish_pages'))return;
    $state=myexit_release_state();
    if(isset($state['id']) && preg_match('/^[0-9]{14}-[a-f0-9]{16}$/',$state['id'])) {
        $file=myexit_release_root().'/'.$state['id'].'/deployment.json';
        if(is_file($file)){$deployed=json_decode(file_get_contents($file),true);if(is_array($deployed) && ($deployed['id']??'')===$state['id'])$state=array_merge($state,$deployed);}
    }
    echo '<div class="wrap"><h1>Publish to DEV</h1><p>Edit pages and navigation in WordPress. Saving content does not deploy the website.</p><p>Publish a complete version for your private review. Production publishing is not enabled.</p>';
    if($state)echo '<p><strong>Status:</strong> '.esc_html($state['status']).'</p><p>'.esc_html($state['message']??'').'</p><p>Release: <code>'.esc_html($state['id']).'</code></p>';
    if(($state['status']??'')==='deployed')echo '<p><a class="button" href="https://dev.myexit.com/" target="_blank" rel="noopener">Open DEV preview</a></p>';
    echo '<form method="post" action="'.esc_url(admin_url('admin-post.php')).'">';
    wp_nonce_field('myexit_publish');echo '<input type="hidden" name="action" value="myexit_publish"><button class="button button-primary" '.(in_array($state['status']??'',['exporting','packaging'],true)?'disabled':'').'>Publish to DEV</button></form><p>Refresh this page to see the latest status. Export failures keep the previous DEV release available.</p></div>';
}
add_action('admin_post_myexit_publish',function(){
    if(!current_user_can('publish_pages'))wp_die('Not authorized.',403);
    check_admin_referer('myexit_publish');
    $result=myexit_start_export();
    if(is_wp_error($result))wp_die(esc_html($result->get_error_message()));
    wp_safe_redirect(admin_url('admin.php?page=myexit-publishing'));exit;
});
