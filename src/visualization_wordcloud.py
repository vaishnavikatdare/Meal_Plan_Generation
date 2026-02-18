import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt


df = pd.read_excel("contact.xlsx")  # use raw string

text = ' '.join(df['Comments'].dropna().astype(str))

wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)

plt.figure(figsize=(10, 5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.show()
