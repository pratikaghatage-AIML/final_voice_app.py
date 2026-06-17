import streamlit as st
import assemblyai as aai
from deep_translator import GoogleTranslator

# API Key from your AssemblyAI Dashboard
aai.settings.api_key = "cfbcf518796e4906aac0bea2d7d92b2b"

st.set_page_config(layout="wide")
st.title("🎙️ Multilingual AI Dashboard")

audio_data = st.audio_input("Record your voice") 

if audio_data:
    st.audio(audio_data)
    if st.button("🚀 Translate to 4 Languages"):
        with st.spinner("AI is thinking..."):
            # FIX: We must specify the speech_models as a list
            config = aai.TranscriptionConfig(
                speech_models=["universal-2"] 
            )
            
            transcriber = aai.Transcriber()
            t = transcriber.transcribe(audio_data, config=config)
            original_text = t.text
            
            # FIXED: Changed from st.columns(3) to st.columns(4) to accommodate Hindi
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.header("🇬🇧 English")
                en_text = GoogleTranslator(source='auto', target='en').translate(original_text)
                st.write(en_text)
                
            with col2:
                st.header("🚩 Kannada")
                kn_text = GoogleTranslator(source='auto', target='kn').translate(original_text)
                st.write(kn_text)
                
            with col3:
                st.header("🚩 Marathi")
                mr_text = GoogleTranslator(source='auto', target='mr').translate(original_text)
                st.write(mr_text)

          
            with col4:
                st.header("🚩 Hindi")
                hi_text = GoogleTranslator(source='auto', target='hi').translate(original_text)
                st.write(hi_text)