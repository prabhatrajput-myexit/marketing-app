import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import test from 'node:test';
import vm from 'node:vm';

const source = readFileSync(new URL('../infra/prod/viewer-request.js.tftpl', import.meta.url), 'utf8');
const release = '20261221000000-0123456789abcdef';
function route(uri, host = 'www.myexit.com', options = {}, id = release) {
  const scope = vm.createContext({});
  vm.runInContext(source.replace('${release_id}', id), scope);
  return scope.handler({request: {uri, headers: {host: {value: host}, authorization: {value: 'unused'}},
    method: 'GET', querystring: {}, ...options}});
}
test('production bootstrap stays closed and only approved hosts can ever serve', () => {
  for (const host of ['www.myexit.com']) assert.equal(route('/',host,{},'').statusCode,503);
  for (const host of ['myexit.com','dev.myexit.com','cms.myexit.com','unapproved.cloudfront.net']) {
    assert.equal(route('/',host).statusCode,403);
  }
  assert.equal(route('/',undefined,{method:'POST'}).statusCode,405);
});
test('production reserves app navigation, including on www', () => {
  for (const path of ['/go','/go/','/go/app','/go/app/','/go/other']) {
    for (const host of ['www.myexit.com']) {
      const response = route(path,host,{querystring:{next:{value:'https://example.org'}}});
      assert.equal(response.statusCode,404);
      assert.equal(response.headers.location,undefined);
    }
  }
});
test('www never loops back to GoDaddy forwarding', () => {
  const response = route('/guides/','www.myexit.com',{method:'HEAD',querystring:{next:{value:'https://example.org'}}});
  assert.equal(response.uri,'/releases/'+release+'/guides/index.html');
  assert.equal(response.headers.location,undefined);
  for (const path of ['//invalid','/../other','/%2fother']) assert.equal(route(path,'www.myexit.com').statusCode,400);
});
test('production pages use a single release and allow older pinned assets only', () => {
  const old = '/releases/20261207000000-0123456789abcdef/';
  const asset = old + 'wp-content/themes/myexit/assets/myexit-logo.svg';
  assert.equal(route(asset).uri,asset);
  assert.equal(route(old+'index.html').statusCode,404);
  const request = route('/privacy/',undefined,{querystring:{q:{value:'omit'}},cookies:{test:{value:'omit'}}});
  assert.equal(request.uri,'/releases/'+release+'/privacy/index.html');
  assert.equal(request.headers.authorization,undefined);
  assert.equal(Object.keys(request.cookies).length,0);
  assert.equal(Object.keys(request.querystring).length,0);
});
