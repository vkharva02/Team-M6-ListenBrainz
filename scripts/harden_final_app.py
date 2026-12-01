"""Exercise real-data Streamlit sessions without claiming native/hosted browser QA."""
from datetime import date,datetime
from zoneinfo import ZoneInfo
import csv,io,json,time
from pathlib import Path
from unittest.mock import patch
from streamlit.testing.v1 import AppTest
import streamlit as st

ROOT=Path(__file__).resolve().parents[1]

def run():
    checks=[];exports={};original=st.download_button;start=time.perf_counter()
    def capture(*args,**kw):
        data=kw.get('data',args[1] if len(args)>1 else None)
        if data is not None:exports[kw.get('file_name','unnamed')]=data.decode('utf-8') if isinstance(data,bytes) else data
        return original(*args,**kw)
    def ok(name,kind,detail):
        if app.exception or app.error:raise AssertionError(f'{name}: exception={app.exception} errors={[e.value for e in app.error]}')
        checks.append({'check':name,'kind':kind,'passed':True,'detail':detail})
    with patch('streamlit.download_button',side_effect=capture):
        app=AppTest.from_file(str(ROOT/'dashboard.py'),default_timeout=45).run()
        next(b for b in app.button if b.label=='Compare concentration').click().run()
        ok('Opening example reaches real data','heavy everyday use','Taylor Swift/BTS; no viewer login exercised by this in-process check.')
        for cycle in range(3):
            for view in ['Overview','Remaining listeners','Daily activity','Audience patterns','Exclusion sensitivity','Compare periods','Credit groups']:
                app.radio(key='workspace').set_value(view).run()
                ok(f'Workspace cycle {cycle+1}: {view}','heavy everyday use','No exception/error after real-data rerun.')
        app.radio(key='workspace').set_value('Overview').run()
        app.button(key='open_detail').click().run()
        app.selectbox(key='detail_selector').set_value('BTS').run()
        assert app.session_state['detail_artist']=='BTS'
        ok('Listener selection and open detail agree','consistency','Open table follows the selector without another button press.')
        app.toggle(key='exclusion').set_value(True).run()
        csvrows=list(csv.DictReader(io.StringIO(exports['audience_comparison.csv'])))
        t=next(r for r in csvrows if r['artist_key']=='Taylor Swift')
        assert (int(t['remaining_plays']),int(t['remaining_accounts']))==(1840,560)
        assert t['top_ten_exclusion_applied']=='True'
        ok('Overview CSV includes displayed retained values','consistency','Taylor Swift CSV1840plays/560accounts; explicit exclusion flag.')
        app.text_input(key='artist_search').set_value('[no such artist 576]').run()
        assert app.multiselect(key='artist_keys').value==['Taylor Swift','BTS']
        ok('Unknown literal search preserves selection','unusual selections','No matches message, current selection retained.')
        app.date_input(key='dates').set_value((date(2026,9,20),)).run()
        assert any('complete, ordered' in w.value for w in app.warning)
        ok('Incomplete date range explained','unusual selections','No misleading results are calculated.')
        app.date_input(key='dates').set_value((date(2026,9,20),date(2026,10,19))).run()
        app.multiselect(key='artist_keys').set_value([]).run()
        assert not app.dataframe
        ok('No artists selected','unusual selections','Instruction shown instead of a result.')
        app.text_input(key='artist_search').set_value('The Arcade Fire').run()
        app.multiselect(key='artist_keys').set_value(['The Arcade Fire']).run()
        app.radio(key='workspace').set_value('Overview').run()
        assert any('10 or fewer accounts' in c.value for c in app.caption)
        ok('Tiny top-ten share explained','tiny groups','One-account exact credit100% has explicit arithmetic context.')
        app.radio(key='workspace').set_value('Audience patterns').run()
        assert any('not a random audience sample' in c.value for c in app.caption)
        ok('Tiny single-song share contextualized','tiny groups','Conditional range and missing-coverage limitation shown.')
        app.date_input(key='dates').set_value((date(2005,2,13),date(2005,2,13))).run()
        for view in ['Overview','Remaining listeners','Daily activity','Audience patterns','Exclusion sensitivity','Compare periods','Credit groups']:
            app.radio(key='workspace').set_value(view).run()
            ok('Empty date selection: '+view,'unusual selections','2005-02-13 selected; no raw errors.')
    report={'checked_on':str(datetime.now(ZoneInfo('America/Los_Angeles')).date()),'method':'Streamlit AppTest over actual committed data; download bytes captured at the real export function. No native/hosted browser claim.','elapsed_seconds':round(time.perf_counter()-start,3),'checks':checks,'data_problems':{'automated_tests':'tests/test_prepare.py and tests/test_loader.py exercise missing, malformed and repeated identities; source data remains unverified.','version_bridge':'evidence/data-version-change.json checks encoding normalization against prior prepared data, not original publisher bytes.'},'limitations':['Native browser control and screenshots unavailable in this run.','No concurrent hosted-user load test.','Original dump missing: R7 remains unexecuted.','Selection-control frontend Select all requires final native-browser confirmation.']}
    (ROOT/'evidence/hardening-checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(f"{len(checks)} real-data AppTest hardening checks passed in {report['elapsed_seconds']}s; not hosted-browser verification")

if __name__=='__main__':run()
