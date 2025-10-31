import pandas as pd
import matplotlib.pyplot as plt
import os

class TimerGraph():
    def __init__(self, file_path=None, sheet_name=None):
        self.file_path = file_path
        self.data = None
        self.excel_file = None
        self.available_sheets = []
        if file_path:
            self.loadData(file_path, sheet_name)
    
    def loadData(self, file_path, sheet_name=None):
        self.file_path = file_path
        ext = os.path.splitext(file_path)[1].lower()
        
        if ext == '.csv':
            self.data = pd.read_csv(file_path)
        elif ext in ['.xlsx', '.xls']:
            self.excel_file = pd.ExcelFile(file_path)
            self.available_sheets = self.excel_file.sheet_names
            self.data = pd.read_excel(self.excel_file, sheet_name=sheet_name or 0)
        else:
            raise ValueError(f"Formato no soportado: {ext}")
        return self.data
    
    def changeSheet(self, sheet_name):
        if not self.excel_file:
            raise ValueError("Solo para archivos Excel")
        self.data = pd.read_excel(self.excel_file, sheet_name=sheet_name)
        return self.data
    
    def plot(self, x, y, graph_type="time", title=None, color='blue', figsize=(10, 6)):
        if self.data is None:
            raise ValueError("Carga datos primero")
        
        fig, ax = plt.subplots(figsize=figsize)
        
        if graph_type in ["time", "line"]:
            ax.plot(self.data[x], self.data[y], marker='o', color=color, linewidth=2)
        elif graph_type == "bar":
            ax.bar(self.data[x], self.data[y], color=color)
        elif graph_type == "scatter":
            ax.scatter(self.data[x], self.data[y], color=color, s=100)
        
        ax.set_xlabel(x, fontsize=12)
        ax.set_ylabel(y, fontsize=12)
        ax.set_title(title or f"{y} vs {x}", fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        return fig
    
    def saveGraph(self, filename="graph.png", dpi=300):
        plt.savefig(filename, dpi=dpi, bbox_inches='tight')
        plt.close()
        print(f"✓ Guardado: {filename}")
        return filename
                