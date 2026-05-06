import streamlit as st
import pywhatkit as kit
import re
import time
import threading as th

# CONFIGURAÇÃO DA PÁGINA
st.set_page_config(
    page_title="JA Desenvolvimento - WhatsApp", 
    page_icon="💼", 
    layout="wide"
)

# INICIALIZAR SESSION STATE
if 'logado' not in st.session_state:
    st.session_state.logado = False

# TELA DE LOGIN
if not st.session_state.logado:
    st.markdown("""
    <div style='text-align: center; padding: 50px;'>
        <h1 style='color: #667eea;'>💼 JA Desenvolvimento</h1>
        <h3>Sistema de WhatsApp</h3>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("login"):
        usuario = st.text_input("Usuário")
        senha = st.text_input("Senha", type="password")
        botao = st.form_submit_button("Entrar")
        
        if botao:
            if usuario == "admin" and senha == "123":
                st.session_state.logado = True
                st.rerun()
            else:
                st.error("Usuário ou senha incorretos!")
    
    st.info("🔑 Credenciais: admin / 123")
    st.stop()  # Para aqui se não estiver logado

# ========== SEU CÓDIGO ORIGINAL (MODIFICADO COM INTERFACE) ==========

# CSS PARA DEIXAR BONITO
st.markdown("""
<style>
    .header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 20px;
    }
    .card {
        background: #f8f9fa;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown('<div class="header"><h1>💼 JA Desenvolvimento</h1><p>Sistema de Envio de Mensagens WhatsApp</p></div>', unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:
    st.success(f"✅ Logado como: admin")
    st.markdown("---")
    st.info("📌 **Informações**\n\n- WhatsApp Web aberto\n- Número formato internacional\n- Envio automático")
    st.markdown("---")
    if st.button("🚪 Sair"):
        st.session_state.logado = False
        st.rerun()

# CONTEÚDO PRINCIPAL
st.markdown("## 📱 Enviar mensagem no WhatsApp")

# CAMPOS DE ENTRADA (SEU CÓDIGO ORIGINAL)
numero = st.text_input("Digite o número do destinatário (com código do país, ex: +5511999999999):")
mensagem = st.text_area("Digite a mensagem que deseja enviar:")
delay = st.number_input("Atraso em minutos (0 para envio imediato):", min_value=0, value=0)

# BOTÃO ENVIAR
if st.button("📤 ENVIAR MENSAGEM", type="primary"):
    if numero and mensagem:
        if re.match(r'^\+\d{10,15}$', numero):
            if delay > 0:
                st.info(f"⏰ Mensagem agendada para envio em {delay} minutos.")
                th.Thread(target=lambda: (time.sleep(delay * 60), kit.sendwhatmsg_instantly(numero, mensagem))).start()
                st.success("✅ Mensagem agendada com sucesso!")
            else:
                try:
                    kit.sendwhatmsg_instantly(numero, mensagem)
                    st.success("✅ Mensagem enviada com sucesso!")
                    st.balloons()
                except Exception as e:
                    st.error(f"❌ Erro ao enviar mensagem: {str(e)}")
        else:
            st.error("❌ Número inválido. Certifique-se de que começa com '+' e contém apenas dígitos (10-15 dígitos).")
    else:
        st.error("❌ Por favor, preencha ambos os campos.")

# RODAPÉ
st.markdown("---")
st.markdown("### 📝 Exemplos de números válidos:")
st.code("""
+5511999999999  (Brasil - São Paulo)
+5521999999999  (Brasil - Rio de Janeiro)
+5511999999999  (Brasil - celular)
""")

st.markdown("---")
st.write("**Feito por JA Desenvolvimento**")
st.write("⚠️ **Nota:** O envio de mensagens pelo WhatsApp pode exigir que o WhatsApp Web esteja aberto e logado no computador.")