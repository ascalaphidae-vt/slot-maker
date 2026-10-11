# -*- coding: utf-8 -*-
"""Streamlit Community Cloud entry point for スロットメーカー."""

from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="スロットメーカー",
    page_icon="🎰",
    layout="wide",
    initial_sidebar_state="collapsed",
)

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
