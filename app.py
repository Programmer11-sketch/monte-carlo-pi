import numpy as np
import streamlit as st
import math as mt
import matplotlib.pyplot as plt
import random as r

st.title("Monte-Carlo-Berechnung von π")
st.write("Man berechnet π mittels zufälliger Punkte im Quadrat")
while True:
    wahl = st.selectbox("Was möchtest du tun?",["Berechnung starten","Beenden"])
    if wahl == "Berechnung starten":
        break
    else:
        n = st.number_input("Anzahl der Zufallspunkte:", min_value=1, value=1000)
        zähler = 0
        x = [r.uniform(0,1) for i in range(n)]
        y = [r.uniform(0,1) for i in range(n)]
        Beträge = [mt.sqrt(x[i]**2 + y[i]**2) for i in range(n)]
        for j in Beträge:
            if j > 1:
                zähler += 1
        pi = 4*(1 - zähler / n)
        st.write("π ≈ ", pi)

        xQ = [0, 1, 1, 0, 0]
        yQ = [0, 0, 1, 1, 0]

        t = np.linspace(0, np.pi/2, 500)

        xK = np.cos(t)
        yK = np.sin(t)
        
        plt.scatter(x,y, color="orange")
        plt.plot(xK,yK, color="purple")
        plt.plot(xQ,yQ)
        plt.axis("equal")
        plt.grid()
        
        st.pyplot(plt.gcf())
        plt.close()

        
                
