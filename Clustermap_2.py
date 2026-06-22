import seaborn as sns
import matplotlib.pyplot as plt

# Cargar el DataSet 'flights' de Seaborn
flights = sns.load_dataset('flights')

# Crear una tabla pivote con los datos de vuelos
flights_pivot = flights.pivot(index='month',columns='year',values='passengers')

# Crear el Clustermap avanzado con los datos de vuelos
sns.clustermap(flights_pivot,cmap="YlGnBu",linewidths=.5,linecolor='black',cbar_kws={'label':'Número de Pasajeros'},annot=True,fmt='d')

# Añadir Título
plt.title('Clustermap del Número de Pasajeros por Mes y Año',y=1.05)

# Mostrar el gráfico
plt.show()

print('''
Explicación del Código: Carga y Preprocesamiento de Datos
En ambos ejemplos, se carga un DataSet (iris y flights) usando "sns.load_dataset".
Para el DataSet iris, se seleccionan sólo las columnas numéricas y se calcula la matriz de correlación.
Para el DataSet flights, se crea una tabla pivote con los meses cómo filas, los años cómo columnas y los 
números de pasajeros cómo valores.
      
Explicación del Código: Creación del Clustermap
"sns.clustermap" se utiliza para crear un mapa de calor con clustering jerárquico.
"cmap" define la paleta de colores.
"linewidths" y "linecolor" añaden líneas entre las celdas del heatmap.
"cbar_kws" se usa para personalizar la barra de color.
"annot" y "fmt" se utilizan para añadir anotaciones a las celdas del heatmap.

Explicación del Código: Personalización y Visualización
Se añaden títulos a los gráficos utilizando "plt.title".
y=1.05 en "plt.title" ajusta la posición del título para que no se superponga con el gráfico.
''')