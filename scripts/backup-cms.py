#!/usr/bin/env python3
"""Consistent private CMS backup, distinct from static website artifacts."""
import datetime,json,os,subprocess,tarfile,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CONFIG=dict(line.split('=',1) for line in (ROOT/'wordpress/.env.local').read_text().splitlines() if '=' in line and not line.startswith('#'))

def main():
    os.umask(0o077)
    stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    with tempfile.TemporaryDirectory(prefix='myexit-backup-') as tmp:
        tmp=Path(tmp)
        # The option file avoids placing the database password in process arguments.
        dump_command='set -eu; umask 077; cfg=$(mktemp); trap \'rm -f "$cfg"\' EXIT; printf "[client]\\nuser=wordpress\\npassword=%s\\n" "$MARIADB_PASSWORD" > "$cfg"; mariadb-dump --defaults-extra-file="$cfg" --single-transaction --quick --no-tablespaces wordpress'
        with (tmp/'database.sql').open('wb') as output:subprocess.run(['bash','scripts/cms.sh','exec','-T','db','sh','-c',dump_command],cwd=ROOT,stdout=output,check=True)
        with (tmp/'uploads.tar.gz').open('wb') as output:subprocess.run(['bash','scripts/cms.sh','exec','-T','wordpress','sh','-c','mkdir -p wp-content/uploads; tar -czf - wp-content/uploads wp-config.php'],cwd=ROOT,stdout=output,check=True)
        archive=tmp/'backup.tar.gz'
        with tarfile.open(archive,'w:gz') as tar:
            tar.add(tmp/'database.sql',arcname='database.sql');tar.add(tmp/'uploads.tar.gz',arcname='uploads.tar.gz');tar.add(ROOT/'wordpress/.env.local',arcname='cms.env')
            for name in ['theme','mu-plugins']:
                tar.add(ROOT/'wordpress'/name,arcname=name)
        key='backups/'+stamp+'/backup.tar.gz'
        subprocess.run(['aws','--no-cli-pager','--region',CONFIG.get('AWS_REGION','us-east-1'),'s3api','put-object','--bucket',CONFIG['ARTIFACT_BUCKET'],'--key',key,'--body',str(archive),'--if-none-match','*'],stdout=subprocess.DEVNULL,check=True)
        print(json.dumps({'backup':key,'bytes':archive.stat().st_size}))
if __name__=='__main__':main()
