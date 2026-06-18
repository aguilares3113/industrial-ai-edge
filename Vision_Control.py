import random
import time

class QualityInspector:
    def __init__(self, line_name):
        self.line_name = line_name
        print(f"[SISTEMA] Inspector IA activado en la línea: {self.line_name}")

    def analyze_piece(self):
        # Simula el procesamiento de una imagen buscando defectos en la producción
        defect_score = random.uniform(0, 100)
        
        # Si el score de defecto es mayor de 85, la pieza es defectuosa
        if defect_score > 85:
            return False, defect_score
        return True, defect_score

if __name__ == "__main__":
    inspector = QualityInspector(line_name="Biele-Main-Line-A")
    
    # Simulamos el paso de 5 piezas por la cámara de visión
    for i in range(1, 6):
        print(f"\n[INFO] Analizando pieza #{i}...")
        time.sleep(1) # Simula el tiempo de procesamiento de imagen de la IA
        
        status, score = inspector.analyze_piece()
        if status:
            print(f"  🟢 PIEZA APROBADA (Score defecto: {score:.2f}%)")
        else:
            print(f"  🔴 PIEZA RECHAZADA - Alerta enviada al PLC (Score defecto: {score:.2f}%)")