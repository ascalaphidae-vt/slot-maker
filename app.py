# -*- coding: utf-8 -*-
"""Streamlit Community Cloud entry point for スロットメーカー."""

from pathlib import Path
import re

import streamlit as st

display_session = st.query_params.get("slot_display", "")
display_only = isinstance(display_session, str) and bool(re.fullmatch(r"[a-f0-9]{32}", display_session))

st.set_page_config(
    page_title="スロットメーカー｜表示専用" if display_only else "スロットメーカー",
    page_icon="🎰",
    layout="wide",
    initial_sidebar_state="collapsed",
)

if display_only:
    # 表示専用画面はブラウザーの表示領域すべてを緑背景にする。
    st.markdown(
        """<style>
        html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] { background: #00ff00 !important; }
        [data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stStatusWidget"], footer { display: none !important; }
        [data-testid="stMain"] { overflow: hidden !important; }
        [data-testid="stMainBlockContainer"] { max-width: none !important; width: 100% !important; padding: 0 !important; }
        iframe[data-testid="stIFrame"] { display: block; width: 100vw !important; height: 100dvh !important; border: 0; }
        </style>""",
        unsafe_allow_html=True,
    )
    markup = Path(__file__).resolve().with_name("slot.html").read_text(encoding="utf-8")
    # 32桁の16進数として検証した値だけを属性へ渡す。
    markup = markup.replace('<html lang="ja">', f'<html lang="ja" data-display-session="{display_session}">', 1)
    st.iframe(markup, height="stretch", alt="管理画面と連動する、緑背景とリールだけの表示専用画面")
    st.stop()

# 操作とアニメーションは同じHTML内で完結させる。
# ボタンを押すたびにPythonを再実行しないので、他のリールの回転も途切れない。
st.markdown(
    """
    <style>
    .stApp { background: #0d0f12; }
    [data-testid="stHeader"] { display: none; }
    [data-testid="stMainBlockContainer"] {
        max-width: 1240px;
        padding: 1.5rem 1.5rem 1rem;
    }
    @media (max-width: 640px) {
        [data-testid="stMainBlockContainer"] { padding: 0.8rem 0.6rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# アプリに同梱したHTMLのみを読み込む。登録されたことばをHTMLへ埋め込まない。
st.iframe(
    Path(__file__).resolve().with_name("slot.html"),
    height="content",
    alt="スロットメーカーの演出画面と操作・ことば登録パネル",
)

