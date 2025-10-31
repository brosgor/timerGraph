from graph import TimerGraph

if __name__ == "__main__":
    # CSV
    #graph = TimerGraph("assets/csv/egresadost.csv")
    #graph.plot("año", "total", graph_type="time", title="Egresados")
    #graph.saveGraph("egresados.png")
    
    # Excel (descomentar si tienes .xlsx)
    graph = TimerGraph("assets/xlsx/egresadost.xlsx", sheet_name="ingreso")
    graph.plot("año", "total", graph_type="time", color='green')
    graph.saveGraph("ingreso.png")
    # 
    graph.changeSheet("egreso")
    graph.plot("año", "total", graph_type="time", color='red')
    graph.saveGraph("egreso.png")
