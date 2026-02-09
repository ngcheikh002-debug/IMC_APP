import streamlit as st

st.title("IMC")

poids = st.number_input("kou bakh diokhel sa poids(kg)")
taille = st.number_input("kou bakh sa taille(cm)")

st.button("calcule")
if taille >0:
    imc = poids / taille*taille
    st.write(imc)
    if imc <18.5:
        st.write("kou bakh xana doo lekk")
    elif 18.5<imc<25:
        st.write("kou bakh ioe mom lepp nice")
    elif 25<imc<30:
        st.write("kou bakh ioe mi dieul gua poids")
    elif imc>30:
        st.write("kou bakh dagua obese dell dawi")
    
    
