import seaborn as sns
import matplotlib.pyplot as plt

# Cargar el DataSet 'iris' de Seaborn
iris = sns.load_dataset('iris')

# Seleccionar sólo las columnas numéricas
numeric_columns = iris.select_dtypes(include=['float64','int64'])

# Calcular la matiz de Correlación
correlation_matrix = numeric_columns.corr()

# Crear el "Clustermap" avanzado
sns.clustermap(correlation_matrix,annot=True,fmt=".2f",cmap="coolwarm",linewidth=.5,linecolor='black',cbar_kws={'label':'Correlación'})

# Añadir Título
plt.title('Clustermap de la Matriz de Correlación del DataSet IRIS',y=1.05)

# Mostrar el gráfico
plt.show()