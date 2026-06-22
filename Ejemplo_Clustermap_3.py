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
lut = dict(zip(species.unique(),"rbg"))
row_colors = species.map(lut)
sns.clustermap(iris,row_colors=row_colors)
plt.show()

print('''
Se agregan etiquetas de colores para identificar las observaciones.
''')