#!/usr/bin/env python3
"""Root-owned CMS handoff worker. It never runs files or commands from exports."""
import hashlib,json,os,subprocess,sys
from pathlib import Path
from release import prepare,RELEASE_ID

ROOT=Path(__file__).resolve().parents[1]
CONFIG=dict(line.split('=',1) for line in (ROOT/'wordpress/.env.local').read_text().splitlines() if '=' in line and not line.startswith('#'))
BUCKET=CONFIG['ARTIFACT_BUCKET']
REGION=CONFIG.get('AWS_REGION','us-east-1')
RELEASES=ROOT/'wordpress/data/releases'
PREPARED=Path(os.environ.get('MYEXIT_PREPARED_ROOT','/var/lib/myexit-publisher'))

def aws(*args):
    result=subprocess.run(['aws','--no-cli-pager','--region',REGION,*args,'--output','json'],capture_output=True,text=True)
    if result.returncode:raise RuntimeError(result.stderr.strip())
    return json.loads(result.stdout or '{}')

def upload_once(path,key):
    checksum=hashlib.sha256(path.read_bytes()).hexdigest()
    try:aws('s3api','put-object','--bucket',BUCKET,'--key',key,'--body',str(path),'--if-none-match','*','--metadata',json.dumps({'sha256':checksum}))
    except RuntimeError as e:
        if 'PreconditionFailed' not in str(e) and '(412)' not in str(e):raise
        existing=aws('s3api','head-object','--bucket',BUCKET,'--key',key)
        if existing.get('Metadata',{}).get('sha256')!=checksum:raise RuntimeError('Immutable upload conflict.')

def write_status(folder,status,message):
    data={'id':folder.name,'status':status,'message':message}
    temp=folder/'deployment.json.tmp';temp.write_text(json.dumps(data));temp.chmod(0o644);temp.replace(folder/'deployment.json')

def run():
    PREPARED.mkdir(parents=True,exist_ok=True,mode=0o700)
    for folder in sorted(RELEASES.iterdir()):
        if folder.is_symlink() or not folder.is_dir() or not RELEASE_ID.fullmatch(folder.name) or not (folder/'ready.json').is_file():continue
        submitted=PREPARED/folder.name/'submitted.json'
        if submitted.exists():
            existing=json.loads((folder/'deployment.json').read_text()) if (folder/'deployment.json').exists() else {}
            if existing.get('status') in {'deployed','failed','superseded'}:continue
            status_path=PREPARED/folder.name/'status.json'
            try:
                status_key='status/'+folder.name+'.json'
                if not aws('s3api','list-objects-v2','--bucket',BUCKET,'--prefix',status_key).get('Contents'):continue
                aws('s3api','get-object','--bucket',BUCKET,'--key',status_key,str(status_path))
                result=json.loads(status_path.read_text())
                if result.get('id')!=folder.name or result.get('status') not in {'deployed','failed','superseded'}:raise RuntimeError('Invalid deployment status.')
                write_status(folder,result['status'],{'deployed':'Your release is live on the private DEV preview.','failed':'DEV deployment failed; the previous release remains available.','superseded':'A newer export replaced this queued release.'}[result['status']])
            except RuntimeError as e:
                if 'NoSuchKey' not in str(e) and '(404)' not in str(e):print('Status check failed for '+folder.name,file=sys.stderr)
            continue
        try:
            prepared=PREPARED/folder.name
            if not prepared.exists():prepare(folder,PREPARED)
            raw=(prepared/'manifest.json').read_bytes()
            request={'id':folder.name,'manifest_sha256':hashlib.sha256(raw).hexdigest()}
            (prepared/'request.json').write_text(json.dumps(request))
            for filename in ['site.tar.gz','manifest.json']:upload_once(prepared/filename,'incoming/'+folder.name+'/'+filename)
            upload_once(prepared/'request.json','requests/'+folder.name+'.json')
            submitted.write_text(json.dumps(request))
            write_status(folder,'queued','Export checked and queued for GitHub Actions. Scheduling usually takes several minutes; refresh for status.')
        except (ValueError,OSError,RuntimeError) as e:
            write_status(folder,'failed','Export validation or transfer failed. The previous DEV release is unchanged; review the server publishing log and retry.')
            # Avoid printing content, raw cloud responses, credentials or configuration.
            print('Export handoff failed for '+folder.name+' ('+type(e).__name__+')',file=sys.stderr)

if __name__=='__main__':run()
