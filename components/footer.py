# -*- coding: utf-8 -*-
"""
Created on Wed May  6 22:55:39 2026

@author: gdv19
"""
import streamlit as st

def footer():
    with st.bottom:
        st.html("""
                <hr>
                <div style="text-align:center; color:gray; font-size:0.9em; padding-top:10px;">
                    © 2026 – Ad Rationibus –
                    <a href="mailto:adrationibus@gmail.com" style="color:gray; text-decoration:none;">
                        adrationibus@gmail.com
                    </a>
                </div>
                """)

