import matplotlib.pyplot as plt
import seaborn as sns

print('''
El gráfico CLUSTERMAP combina un "mapa de calor" con "Clustering Jerárquico", lo que facilita la identificación de patrones 
ocultos en los datos. 
Es particularmente útil para un DataSet con "múltiples variables", permitiendo agrupar tanto filas cómo columnas que tienen 
patrones similares.
''')

# Cargo el DataSet
iris = sns.load_dataset("iris")
print(iris)
species = iris.pop("species")
print(species)

# Ejemplo Clustermap
sns.clustermap(
    iris,
    figsize=(7,5),
    row_cluster=False,
    dendrogram_ratio=(.1,.2),
    cbar_pos=(0,.2,.03,.4)
)
plt.show()

print('''
Se cambia el tamaño y diseño de la figura.
''')