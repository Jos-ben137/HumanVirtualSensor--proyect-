# el siguiente programa se encarga de leer el dataset Olympic Summer & Winter Games, 1896-2022 
# creado por José Antonio Benavides Ortega y Pedro Antonio Ibarra Facio
# Fime I.C.I colima coquimatlan

import pandas as pd
import os

class DataProcessor:
    def __init__(self, data_path="data"):
        self.data_path = data_path

    def filter_cycling_data(self):
      
        file_path = os.path.join(self.data_path, "olympic_results.csv")
        
        if not os.path.exists(file_path):
            return "Error: Archivo no encontrado en la ruta especificada."

        df = pd.read_csv(file_path)
        
        # Filtrar por disciplinas de ciclismo
        cycling_df = df[df['discipline_title'].str.contains("Cycling", case=False, na=False)]
        
        # Guardar el subset para la simulación
        output_path = os.path.join(self.data_path, "cycling_cleaned.csv")
        cycling_df.to_csv(output_path, index=False)
        return f"Proceso completado. Datos guardados en {output_path}"

if __name__ == "__main__":
    proc = DataProcessor()
    print(proc.filter_cycling_data())