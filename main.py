import glob
from nltk.sentiment import SentimentIntensityAnalyzer
import streamlit as st
import plotly.express as px


diary = glob.glob(r"C:\project\NLP\diary\*.txt")
d = []
dates = [name.strip(r"C:\project\NLP\diary").strip(".txt") for name in diary]
for name in diary:
    d.append(name.strip(".txt"))

print(d)
neg = []
pos=[]
sia = SentimentIntensityAnalyzer()

for name in d:
    with open(f"{name}.txt","r") as file :
         text = file.read()
    score = sia.polarity_scores(text)
    neg.append(score['neg'])
    pos.append(score['pos'])

st.title("positive and negative graps")

st.write("neagative Graps")
r =px.line(x=dates,y=neg,labels={"x:date","y:Negartive %"})

st.plotly_chart(r)

st.write("Positive Graps")
p = px.line(x= dates,y= pos,labels={"x:date","y:Positive %"})

st.plotly_chart(p)