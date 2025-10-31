# TimerGraph

Genera gráficas desde CSV/Excel y las guarda como imágenes.

## Instalación
```bash
pip install -r requirements.txt
```

## Uso

```python
graph = TimerGraph("archivo.csv")
graph.plot("año", "total", graph_type="time")
graph.saveGraph("mi_grafica.png")
```

### Excel con hojas
```python
graph = TimerGraph("datos.xlsx", sheet_name="ingreso")
graph.plot("año", "total", graph_type="bar")
graph.saveGraph("ingreso.png")

graph.changeSheet("egreso")
graph.plot("año", "total", graph_type="time", color='red')
graph.saveGraph("egreso.png")
```

## Tipos de gráfica

- `"time"` - Línea temporal
- `"bar"` - Barras
- `"scatter"` - Dispersión

## Métodos

- `loadData(path, sheet)` - Cargar archivo
- `plot(x, y, graph_type, title, color)` - Crear gráfica
- `saveGraph(filename, dpi)` - Guardar imagen
- `changeSheet(name)` - Cambiar hoja Excel
