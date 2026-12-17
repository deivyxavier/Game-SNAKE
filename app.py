import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Lenda das Cobrinhas | Jardim Celestial",
    page_icon="🐍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      html, body, [data-testid="stAppViewContainer"] {
        background: radial-gradient(circle at 50% 0%, #173b4b 0%, #0b1c2b 52%, #07121f 100%);
      }
      [data-testid="stHeader"], footer, #MainMenu { visibility: hidden; }
      .block-container { max-width: 1180px; padding: .55rem .7rem 0; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div style="text-align:center; padding: 4px 0 10px;">
      <div style="letter-spacing:.32em; text-transform:uppercase; font: 11px Georgia,serif; color:#9ed8d3;">
        aventura • magia • jardim celestial
      </div>
      <h1 style="margin:5px 0 0; color:#f4e6bf; font: 700 clamp(25px,4vw,38px) Georgia,serif; text-shadow:0 2px 16px #77d9d077;">
        A LENDA DAS COBRINHAS
      </h1>
    </div>
    """,
    unsafe_allow_html=True,
)

GAME_HTML = r'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
<style>
  :root {
    --gold: #e9cf91;
    --gold-light: #fff0c9;
    --aqua: #9ce6df;
    --ink: #102536;
    --panel: rgba(14, 35, 51, .94);
  }
