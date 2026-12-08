#!/usr/bin/env python3
"""Trusted Actions runner: validate private artifacts, conditionally upload, activate DEV."""
import datetime,hashlib,json,mimetypes,os,re,subprocess,tempfile,time
from pathlib import Path
from release import unpack,RELEASE_ID

ARTIFACT=os.environ['ARTIFACT_BUCKET'];SITE=os.environ['SITE_BUCKET'];FUNCTION=os.environ['ROUTING_FUNCTION']
REGION='us-east-1'
AUDIT={}
def aws(*args):
    p=subprocess.run(['aws','--no-cli-pager','--region',REGION,*args,'--output','json'],capture_output=True,text=True)
    if p.returncode:raise RuntimeError('AWS operation failed: '+args[0]+' '+args[1])
    return json.loads(p.stdout or '{}')
def get(key,path):return aws('s3api','get-object','--bucket',ARTIFACT,'--key',key,str(path))
def requests():
    values=aws('s3api','list-objects-v2','--bucket',ARTIFACT,'--prefix','requests/').get('Contents',[])
    return sorted(x['Key'][9:-5] for x in values if x['Key'].endswith('.json') and RELEASE_ID.fullmatch(x['Key'][9:-5]))
def result(rid,status,folder):
    record={'id':rid,'status':status,'recorded_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'actor':os.environ.get('GITHUB_ACTOR','owner-local-cli'),'run_id':os.environ.get('GITHUB_RUN_ID'),'source_commit':os.environ.get('GITHUB_SHA')}
    if AUDIT.get('id')==rid:record.update(AUDIT)
    p=folder/'result.json';p.write_text(json.dumps(record))
    aws('s3api','put-object','--bucket',ARTIFACT,'--key','status/'+rid+'.json','--body',str(p),'--content-type','application/json')
def update_function(code,config,etag,folder):
    p=folder/'router.js';p.write_text(code)
    response=aws('cloudfront','update-function','--name',FUNCTION,'--if-match',etag,'--function-code','fileb://'+str(p),'--function-config',json.dumps(config))
    aws('cloudfront','publish-function','--name',FUNCTION,'--if-match',response['ETag'])

def main():
    pending=requests()
    if not pending:print('No WordPress releases queued.');return
    statuses=aws('s3api','list-objects-v2','--bucket',ARTIFACT,'--prefix','status/').get('Contents',[])
    finished={x['Key'][7:-5] for x in statuses if x['Key'].endswith('.json')}
    pending=[x for x in pending if x not in finished]
    if not pending:print('No new WordPress releases queued.');return
    rid=pending[-1]
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        for old in pending[:-1]:result(old,'superseded',folder)
        previous_code=None;activated=False
        try:
            get('requests/'+rid+'.json',folder/'request.json');request=json.loads((folder/'request.json').read_text())
            if request.get('id')!=rid or not re.fullmatch('[a-f0-9]{64}',request.get('manifest_sha256','')):raise ValueError('Invalid release request.')
            AUDIT.update(id=rid,manifest_sha256=request['manifest_sha256'])
            get('incoming/'+rid+'/manifest.json',folder/'manifest.json');get('incoming/'+rid+'/site.tar.gz',folder/'site.tar.gz')
            manifest=unpack(folder/'site.tar.gz',folder/'manifest.json',request['manifest_sha256'],folder/'site')
            if manifest['id']!=rid:raise ValueError('Wrong release artifact.')
            AUDIT['source_revision']=manifest['source_revision']
            for name,record in manifest['files'].items():
                path=folder/'site'/name
                mime=mimetypes.guess_type(name)[0] or 'application/octet-stream'
                if mime.startswith('text/') or mime in ['application/javascript','application/xml']:mime+='; charset=utf-8'
                cache='no-cache, max-age=0, must-revalidate' if name.endswith(('.html','.xml','.txt')) else 'public, max-age=31536000, immutable'
                # A previous failed attempt may have uploaded some immutable objects.
                try:aws('s3api','put-object','--bucket',SITE,'--key','releases/'+rid+'/'+name,'--body',str(path),'--if-none-match','*','--content-type',mime,'--cache-control',cache,'--metadata',json.dumps({'sha256':record['sha256']}))
                except RuntimeError:
                    existing=aws('s3api','head-object','--bucket',SITE,'--key','releases/'+rid+'/'+name)
                    if existing.get('Metadata',{}).get('sha256')!=record['sha256']:raise ValueError('Immutable release conflict.')
            if requests()[-1]!=rid:result(rid,'superseded',folder);return
            info=aws('cloudfront','get-function','--name',FUNCTION,'--stage','DEVELOPMENT',str(folder/'previous.js'))
            previous_code=(folder/'previous.js').read_text()
            if len(re.findall(r"var activeRelease = '[0-9]{14}-[a-f0-9]{16}';",previous_code))!=1:raise ValueError('Unexpected routing function.')
            AUDIT['previous_release']=re.search(r"var activeRelease = '([^']+)';",previous_code).group(1)
            code=re.sub(r"var activeRelease = '[0-9]{14}-[a-f0-9]{16}';","var activeRelease = '"+rid+"';",previous_code)
            config=info['FunctionSummary']['FunctionConfig'] if 'FunctionSummary' in info else aws('cloudfront','describe-function','--name',FUNCTION,'--stage','DEVELOPMENT')['FunctionSummary']['FunctionConfig']
            update_function(code,config,info['ETag'],folder);activated=True
            # Credentials stay in a private curl config and never enter command arguments or logs.
            curl=folder/'curl.conf';curl_config='silent\nshow-error\nfail\nurl = "https://dev.myexit.com/"\nheader = "Authorization: '+os.environ['DEV_AUTHORIZATION']+'"\n'
            connect_to=os.environ.get('DEV_CLOUDFRONT_DOMAIN','')
            if connect_to:
                if not re.fullmatch(r'[a-z0-9]+\.cloudfront\.net',connect_to):raise ValueError('Invalid DEV distribution domain.')
                curl_config+='connect-to = "dev.myexit.com:443:'+connect_to+':443"\n'
            curl.write_text(curl_config);curl.chmod(0o600)
            success=False
            for attempt in range(18):
                response=subprocess.run(['curl','--config',str(curl),'--max-time','15'],capture_output=True)
                if response.returncode==0 and ('/releases/'+rid+'/').encode() in response.stdout:success=True;break
                time.sleep(5)
            if not success:raise ValueError('Live DEV smoke check failed.')
            result(rid,'deployed',folder)
            print('Verified WordPress release '+rid+' deployed to DEV ('+str(len(manifest['files']))+' files).')
        except Exception:
            if activated and previous_code is not None:
                current=aws('cloudfront','describe-function','--name',FUNCTION,'--stage','DEVELOPMENT')
                update_function(previous_code,current['FunctionSummary']['FunctionConfig'],current['ETag'],folder)
            result(rid,'failed',folder)
            raise RuntimeError('DEV release failed validation/deployment; details are intentionally omitted from public logs.') from None

if __name__=='__main__':main()
