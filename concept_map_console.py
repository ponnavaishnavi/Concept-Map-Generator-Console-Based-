# concept_map_console.py
import spacy
import networkx as nx
import matplotlib.pyplot as plt
from itertools import combinations

nlp = spacy.load("en_core_web_sm")
text = input("Enter text to create concept map:\n")

doc = nlp(text)
concepts = list(set([tok.text for tok in doc if tok.pos_ in ["NOUN","PROPN"]]))
G = nx.Graph()
for c in concepts:
    G.add_node(c)
for sent in doc.sents:
    sent_concepts = [tok.text for tok in sent if tok.pos_ in ["NOUN","PROPN"]]
    for a,b in combinations(sent_concepts,2):
        G.add_edge(a,b)

plt.figure(figsize=(10,6))
pos = nx.spring_layout(G)
nx.draw(G, pos, with_labels=True, node_color="lightgreen", node_size=2500, font_size=10)
plt.show()
