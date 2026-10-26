"""Streamlit controls, per-session state, and bounded cache ownership."""
from datetime import date,timedelta
from pathlib import Path
import tomllib
import streamlit as st
from src.contracts import DisplayContext,LoadRequest
from src.load_data import resolve_source,load_startup,load_rows,load_account_labels
from src.analysis import compare_artists,remaining_activity,listener_detail
from src.views import render_comparison,render_listener_detail,render_coverage


def settings():
    with open(Path(__file__).parent/'settings.toml','rb') as f: config=tomllib.load(f)
    d,c=config['dashboard'],config['cache']
    if type(d['top_n']) is not int or d['top_n']!=10: raise ValueError('settings dashboard.top_n must equal 10')
    if type(d['default_window_days']) is not int or d['default_window_days']<=0: raise ValueError('default_window_days must be positive')
    if not isinstance(d['default_artist_keys'],list) or not all(isinstance(x,str) for x in d['default_artist_keys']): raise ValueError('default_artist_keys must be a string list')
    if type(d['exclude_top_accounts']) is not bool: raise ValueError('exclude_top_accounts must be boolean')
    if not isinstance(d['title'],str) or not d['title'].strip(): raise ValueError('Title must be nonempty')
    if any(type(c[k]) is not int or c[k]<=0 for k in ['max_entries','ttl_seconds']): raise ValueError('Cache bounds must be positive integers')
    if not isinstance(config['data']['prepared_dir'],str): raise ValueError('Missing prepared directory')
    return config


def main():
    st.set_page_config(page_title='Artist audience comparison',layout='wide')
    try: config=settings()
    except Exception as e:
        st.error(f'Cannot read compatible settings: {e}'); return
    d=config['dashboard']; st.title(d['title'])
    st.write('Understand observed reach, account concentration, and catalog exploration.')
    try:
        source=resolve_source(Path(__file__).parent/config['data']['prepared_dir'])
        identity=(source.coverage_path.stat().st_mtime_ns,source.coverage_path.stat().st_size,source.artist_index_path.stat().st_mtime_ns)
        cache=config['cache']
        @st.cache_data(max_entries=cache['max_entries'],ttl=cache['ttl_seconds'],show_spinner=False)
        def startup_cached(source,identity): return load_startup(source)
        @st.cache_data(max_entries=cache['max_entries'],ttl=cache['ttl_seconds'],show_spinner=False)
        def rows_cached(source,keys,first,last): return load_rows(source,LoadRequest(keys,first,last))
        metadata=startup_cached(source,identity)
    except Exception as e:
        st.error(f'Prepared data unavailable: {e}'); st.info('Prepare an explicit dump with src/prepare_data.py; see README.'); return
    artists=dict(zip(metadata.artists.artist_key,metadata.artists.artist_label))
    first=date.fromisoformat(metadata.manifest['first_day_utc']); last=date.fromisoformat(metadata.manifest['last_day_utc'])
    default_dates=(max(first,last-timedelta(days=d['default_window_days']-1)),last)
    state=st.session_state
    if 'data_version' not in state:
        valid=[k for k in d['default_artist_keys'] if k in artists]
        if len(valid)!=len(d['default_artist_keys']): st.warning('Unavailable default artists were discarded.')
        state.update(data_version=source.version,artist_keys=valid,dates=default_dates,exclusion=d['exclude_top_accounts'],detail_artist=None,detail_open=False)
    elif state.data_version!=source.version:
        state.artist_keys=[k for k in state.artist_keys if k in artists]
        dates=state.dates
        state.dates=tuple(max(first,min(last,x)) for x in dates) if len(dates)==2 else default_dates
        state.detail_open=False; state.detail_artist=None; state.data_version=source.version
        st.warning('Prepared version changed. Results were invalidated and selections reconciled with new coverage.')
    with st.sidebar:
        st.header('Compare activity')
        search=st.text_input('Search artists',key='artist_search',placeholder='Type an artist name')
        matches=metadata.artists
        query=search.strip()
        if query:
            matches=matches[matches.artist_label.str.contains(query,case=False,regex=False)|matches.artist_key.str.contains(query,case=False,regex=False)]
        match_count=len(matches)
        matches=matches.sort_values(['total_plays','artist_key'],ascending=[False,True]).head(50)
        # Only bounded matches and existing selections go to the browser widget.
        options=list(dict.fromkeys([*state.artist_keys,*matches.artist_key.tolist()]))
        collisions=metadata.artists.artist_label.value_counts()
        keys=st.multiselect('Artists',options=options,format_func=lambda k:artists[k]+(f' [{k}]' if collisions[artists[k]]>1 else ''),key='artist_keys')
        if match_count>50:
            st.caption('Showing the 50 most-played matches. Refine your search to find more artists. Selected artists stay available.')
        elif not match_count:
            st.caption('No matching artists. Try another search. Selected artists stay available.')
        dates=st.date_input('Playback dates (UTC)',min_value=first,max_value=last,key='dates')
        exclude=st.toggle("Exclude each artist's top 10 accounts",key='exclusion')
        st.caption('Rank accounts separately for each artist before exclusion. Original concentration and listener detail stay visible.')
    context=DisplayContext(dates[0] if dates else default_dates[0],dates[-1] if dates else default_dates[1],metadata.manifest,{k:artists[k] for k in keys},exclude)
    if state.detail_artist not in keys: state.detail_open=False; state.detail_artist=None
    if not keys:
        st.info('Choose at least one artist to compare'); render_coverage(context); return
    if len(dates)!=2 or dates[0]>dates[1] or dates[0]<first or dates[1]>last:
        st.warning('Choose a complete, ordered playback-date range within observed bounds.'); render_coverage(context); return
    try:
        with st.spinner('Loading selected activity and calculating audience measures…'):
            rows=rows_cached(source,tuple(sorted(set(keys))),dates[0],dates[1])
            comparison=compare_artists(rows)
            remaining=remaining_activity(rows) if exclude else None
        render_comparison(comparison,remaining,context)
        st.divider()
        detail=st.selectbox('Listener detail artist',options=keys,key='detail_selector',format_func=lambda k:artists[k])
        if st.button('Top 10 listeners',key='open_detail'):
            state.detail_artist=detail; state.detail_open=True
        if state.detail_open:
            if st.button('Close listener detail',key='close_detail'): state.detail_open=False
            else:
                detail_rows=listener_detail(rows,state.detail_artist)
                context.account_labels=load_account_labels(source,[int(x) for x in detail_rows.user_id.unique()])
                render_listener_detail(detail_rows,context)
    except Exception as e:
        st.error(f'Could not load or analyze selected activity: {e}')

if __name__=='__main__': main()
