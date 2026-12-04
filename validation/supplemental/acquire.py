"""Acquire exactly one verified official daily listens archive; retain raw outside Git.
Python3.14+ uses standard-library compression.zstd. No project imports.
"""
import argparse,datetime,hashlib,json,re,tarfile,urllib.request,urllib.error
from pathlib import Path
from compression.zstd import ZstdFile
BASE='https://data.metabrainz.org/pub/musicbrainz/listenbrainz/incremental/'
HEADERS={'User-Agent':'Team-M6-ListenBrainz-academic-validation/1.0'}
HERE=Path(__file__).resolve().parent

def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers=HEADERS),timeout=45) as r:return r.read()
def digest(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--store',type=Path,required=True);p.add_argument('--folder',help='Pin exact publisher folder; no fallback if unavailable');a=p.parse_args();a.store.mkdir(parents=True,exist_ok=True)
 attempts=[];wanted=a.folder or 'listenbrainz-dump-2796-20261119-000002-incremental'
 candidates=[wanted]
 # Only enumerate a fallback after the specifically requested dump has been tried.
 selected=None
 for passnum in range(1 if a.folder else 2):
  if passnum:
   listing=get(BASE).decode();candidates=sorted(set(re.findall(r'href="(listenbrainz-dump-\d+-(\d{8})-\d+-incremental)/"',listing)),key=lambda x:(x[1],x[0]),reverse=True)
   candidates=[x[0] for x in candidates if x[1]>='20261119' and x[0]!=wanted]
  for folder in candidates:
   url=BASE+folder+'/'
   try:
    listing=get(url).decode()
    names=re.findall(r'href="([^"/]+\.tar\.zst)"',listing)
    name=next(n for n in names if n.startswith('listenbrainz-listens-dump-'))
    with urllib.request.urlopen(urllib.request.Request(url+name,method='HEAD',headers=HEADERS),timeout=30) as response:
     length=response.headers.get('Content-Length')
    if length and int(length)<10000:raise ValueError('Metadata-sized archive; no useful daily listens payload')
    checksum_url=url+name+'.sha256';sidecar=get(checksum_url)
    matches=re.findall(r'\b[a-fA-F0-9]{64}\b',sidecar.decode());assert len(matches)==1,'Ambiguous publisher SHA256'
    selected=(folder,url,name,checksum_url,sidecar,matches[0].lower());attempts.append({'folder_url':url,'status':'official listing andSHA256 obtained'});break
   except (urllib.error.HTTPError,StopIteration,AssertionError,ValueError) as e:
    attempts.append({'folder_url':url,'status':str(e) or 'No listens archive'});print('UNAVAILABLE',url,str(e),flush=True)
  if selected:break
 if not selected:
  (HERE/'acquisition.json').write_text(json.dumps({'status':'blocked_no_verified_dump','attempts':attempts},indent=2)+'\n');raise SystemExit('No official daily listens dump with publisher SHA256 available; stopped.')
 folder,url,name,checksum_url,sidecar,expected=selected;archive=a.store/name;archive_url=url+name
 if not archive.exists():
  partial=archive.with_suffix(archive.suffix+'.partial');done=0;report=0
  with urllib.request.urlopen(urllib.request.Request(archive_url,headers=HEADERS),timeout=90) as response,partial.open('wb') as out:
   while chunk:=response.read(1024*1024):
    out.write(chunk);done+=len(chunk)
    if done-report>=25*1024*1024:print('DOWNLOADED_MB',round(done/1e6,1),flush=True);report=done
  partial.rename(archive)
 actual=digest(archive)
 record={'status':'verified' if actual==expected else 'FAILED_CHECKSUM','downloaded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'dump_id':int(re.search(r'dump-(\d+)-',folder)[1]),'folder_url':url,'filename':name,'archive_url':archive_url,'checksum_url':checksum_url,'publisher_checksum_text':sidecar.decode().strip(),'publisher_sha256':expected,'actual_sha256':actual,'archive_bytes':archive.stat().st_size,'archive_path':str(archive.resolve()),'raw_storage_outside_git':str(a.store.resolve()),'attempts':attempts,'original_2731_R7_complete':False}
 (a.store/(name+'.sha256')).write_bytes(sidecar);(HERE/'acquisition.json').write_text(json.dumps(record,indent=2)+'\n')
 assert actual==expected,'Publisher archive checksum mismatch; stopped before extraction or use'
 print('SHA256_VERIFIED',actual,flush=True)
 destination=a.store/'extracted';destination.mkdir(exist_ok=True)
 # Retain every original regular file and safe directory; forbid links and traversal.
 with ZstdFile(archive,'rb') as stream,tarfile.open(fileobj=stream,mode='r|') as tar:
  for member in tar:
   target=destination/member.name
   assert target.resolve().is_relative_to(destination.resolve()),member.name
   assert member.isdir() or member.isfile(),'Unexpected link/special member'
   tar.extract(member,destination,filter='data')
 files=sorted(destination.rglob('*.listens'));assert files,'No publisher JSONL listens member'
 roots={next(parent for parent in p.parents if parent.name.startswith('listenbrainz-listens-dump-')) for p in files};assert len(roots)==1,roots
 root=roots.pop();record['source_root']=str(root.resolve());record['raw_files']=[{'file':str(f.relative_to(root)),'bytes':f.stat().st_size,'sha256':digest(f)} for f in files]
 record['submission_timestamps']={n:next(root.rglob(n)).read_text().strip() for n in ['START_TIMESTAMP','END_TIMESTAMP']}
 (HERE/'acquisition.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2),flush=True)
if __name__=='__main__':main()
