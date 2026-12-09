import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import crypto from 'node:crypto';
import vm from 'node:vm';
import test from 'node:test';

const release = '20261207000000-0123456789abcdef';
const auth = 'Basic test-owner-credential';
const source = readFileSync(new URL('../infra/dev/viewer-request.js.tftpl', import.meta.url), 'utf8')
  .replace('${auth_digest}', crypto.createHash('sha256').update(auth).digest('hex'))
  .replace('${release_id}', release);
const context = vm.createContext({ require: (name) => { assert.equal(name, 'crypto'); return crypto; } });
vm.runInContext(source, context);
const request = (uri = '/', overrides = {}) => context.handler({ request: {
  uri, method: 'GET', headers: { authorization: { value: auth }, host: { value: 'dev.myexit.com' } }, ...overrides,
} });

test('unauthenticated and multi-value credentials fail before routing', () => {
  assert.equal(request('/', { headers: {} }).statusCode, 401);
  assert.equal(request('/', { headers: { authorization: { value: 'wrong' } } }).statusCode, 401);
  assert.equal(request('/', { headers: { authorization: { value: auth, multiValue: [] } } }).statusCode, 401);
});
test('owner pages route to one release and credentials never reach the origin', () => {
  const response = request('/guides/');
  assert.equal(response.uri, `/releases/${release}/guides/index.html`);
  assert.equal(response.headers.authorization, undefined);
  assert.equal(request('/').uri, `/releases/${release}/index.html`);
});
test('direct distribution, writes and traversal are rejected', () => {
  assert.equal(request('/', { headers: { authorization: { value: auth }, host: { value: 'example.cloudfront.net' } } }).statusCode, 403);
  assert.equal(request('/', { method: 'POST' }).statusCode, 405);
  for (const uri of ['/../private', '/%2e%2e/private', '//private', '/x/./y']) assert.equal(request(uri).statusCode, 400);
});
test('old versioned assets survive activation but old HTML cannot bypass active routing', () => {
  const asset = `/releases/${release}/wp-content/themes/myexit/assets/site.css`;
  assert.equal(request(asset).uri, asset);
  assert.equal(request(`/releases/${release}/index.html`).statusCode, 404);
  assert.equal(request(`/releases/${release}/wp-config.php`).statusCode, 404);
});
test('app entry redirects GET and HEAD only to DEV without carrying query parameters', () => {
  for (const method of ['GET', 'HEAD']) for (const uri of ['/go/app', '/go/app/']) {
    const response = request(uri, { method, querystring: { next: { value: 'https://example.org/' }, token: { value: 'private' } } });
    assert.equal(response.statusCode, 302);
    assert.equal(response.headers.location.value, 'https://app.dev.myexit.com/valuation/step/1');
    assert.equal(response.headers['cache-control'].value, 'no-store');
    assert.equal(response.headers['referrer-policy'].value, 'no-referrer');
    assert.equal(response.headers['x-robots-tag'].value, 'noindex, nofollow, noarchive');
    assert.equal(response.body, '');
  }
});
test('app entry preserves auth, host and method restrictions and rejects unknown routes', () => {
  assert.equal(request('/go/app', { headers: {} }).statusCode, 401);
  assert.equal(request('/go/app', { headers: { authorization: { value: 'wrong' } } }).statusCode, 401);
  for (const host of ['example.cloudfront.net', 'myexit.com', 'cms.myexit.com']) {
    const response = request('/go/app', { headers: { authorization: { value: auth }, host: { value: host } } });
    assert.equal(response.statusCode, 403);
    assert.equal(response.headers.location, undefined);
  }
  assert.equal(request('/go/app', { method: 'POST' }).statusCode, 405);
  for (const uri of ['/go', '/go/', '/go/app/other', '/go/unknown']) assert.equal(request(uri).statusCode, 404);
  assert.equal(request('/go/%61pp').statusCode, 400);
});
