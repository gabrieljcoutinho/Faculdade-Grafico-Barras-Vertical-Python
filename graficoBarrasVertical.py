from collections import Counter
import matplotlib.pyplot as plt

dados1 = ["Sim"]*20 + ["Não"]*45
print(dados1)

respostas1 = Counter(dados1)
print(respostas1)
print(type(respostas1)) #<class 'collections.Counter'>

labels = list(respostas1.keys())
values = list(respostas1.values())

colors = ["blue","green"]

plt.bar(labels, values, color=colors)
plt.title("Respostas Entrevistas")
plt.legend(labels, loc="upper center")
plt.show()


