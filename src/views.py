"""Formatting and rendering only; metrics arrive from analysis."""
import pandas as pd
import streamlit as st
from src.contracts import DisplayContext


def render_coverage(context):
    m=context.manifest
    st.caption(f"Playback dates (UTC): {context.first_day} through {context.last_day}, inclusive · Data version: {m['version']}")
    st.caption('Playback-date completeness is unknown. No observed activity does not mean no listening.')
    with st.expander('Data source and coverage'):
        st.write(f"Source: {m['source_dump']}")
        st.write(f"Submission window: {m['submission_window']}")
        st.write(f"Observed playback bounds: {m['first_day_utc']} through {m['last_day_utc']}")
        st.write(m['coverage'])
        st.write('This version retains all accepted events in the selected incremental dump as weighted counts. It does not contain a full historical ListenBrainz snapshot.')


def render_comparison(comparison_table,remaining_table_or_none,context):
    st.subheader('Audience comparison')
    st.write('Selected artists: '+', '.join(context.selected_artists.values()))
    st.caption('Top-account exclusion: '+('on' if context.excluded else 'off')+'. Accounts are ranked separately for each artist using original activity.')
    render_coverage(context)
    selected=pd.DataFrame([{'artist_key':k,'selected_label':v} for k,v in context.selected_artists.items()])
    display=selected.merge(comparison_table,on='artist_key',how='left')
    inactive=display.total_plays.isna()
    display['artist_label']=display.artist_label.fillna(display.selected_label)
    for c in ['total_plays','distinct_accounts','top_account_plays','top_account_count']: display[c]=display[c].fillna(0).astype('int64')
    display['Observation']=inactive.map({True:'No observed activity in selected dates.',False:'Observed activity'})
    columns=['artist_label','total_plays','distinct_accounts','top_account_plays','top_account_count','top_10_share','equal_listening_top_10_share']
    if remaining_table_or_none is not None:
        display=display.merge(remaining_table_or_none[['artist_key','remaining_plays','remaining_accounts']],on='artist_key',how='left')
        for c in ['remaining_plays','remaining_accounts']: display[c]=display[c].fillna(0).astype('int64')
        columns+=['remaining_plays','remaining_accounts']
        if ((display.total_plays>0)&(display.remaining_plays==0)).any():
            st.info('For artists with zero remaining activity, original top accounts accounted for all observed activity.')
    columns+=['Observation']
    display['top_10_share']=display.top_10_share.map(lambda x:'N/A' if pd.isna(x) else f'{x:.1%}')
    display['equal_listening_top_10_share']=display.equal_listening_top_10_share.map(lambda x:'N/A' if pd.isna(x) else f'{x:.1%}')
    st.dataframe(display[columns].rename(columns={'artist_label':'Artist','total_plays':'Total plays','distinct_accounts':'Distinct accounts','top_account_plays':'Top-account plays','top_account_count':'Top-account count','top_10_share':'Original top-10 share','equal_listening_top_10_share':'Equal-listening top-10 share','remaining_plays':'Remaining plays','remaining_accounts':'Remaining accounts'}),hide_index=True,width='stretch')
    st.caption('Equal-listening top-10 share: the top-10 share this artist would show if every account played the same amount (10 divided by the accounts, at most 100%). '
               'It is the lowest the top-10 share can be for this audience size. The closer the two shares are, the more the top-10 share is set by the small audience, not by heavy listeners; with 10 or fewer accounts both are always 100%.')
    with st.expander('How concentration is calculated'):
        st.write('Rank accounts by plays, with numeric account ID breaking ties. Take up to 10 accounts. Their plays divided by all original plays is the original top-10 share. Exclusion never changes that denominator or the original ranking.')
        for row in display.itertuples():
            if row.total_plays:
                st.write(f'{row.artist_label}: {row.top_account_plays:,} / {row.total_plays:,} plays = {row.top_10_share}, from {row.top_account_count:,} of {row.distinct_accounts:,} accounts.')
    for name in display.loc[inactive,'artist_label']:
        st.markdown(f'**{name}: No observed activity in selected dates.**')


def render_listener_detail(detail_table,context):
    st.subheader('Original Top 10 listeners')
    render_coverage(context)
    if detail_table.empty:
        st.info('No observed activity in selected dates.'); return
    st.write(str(detail_table.artist_label.iloc[0]))
    if len(detail_table)<10: st.info(f'All {len(detail_table)} available accounts are shown (fewer than 10).')
    labels=context.account_labels or {}
    display=detail_table.copy()
    display['Account']=display.user_id.map(lambda u:f'{labels[int(u)]} ({u})' if int(u) in labels else str(u))
    display['most_played_track_share']=display.most_played_track_share.map(lambda x:f'{x:.1%}')
    st.dataframe(display[['rank','Account','plays','distinct_tracks','most_played_track_label','most_played_track_share']].rename(columns={'rank':'Rank','plays':'Plays','distinct_tracks':'Distinct tracks','most_played_track_label':'Most-played track','most_played_track_share':'Track share'}),hide_index=True,width='stretch')
    st.caption('Original accounts remain in this table when exclusion is enabled. Track share is the most-played track’s share of that account’s plays for this artist.')
