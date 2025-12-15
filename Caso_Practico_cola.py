from collections import deque

class SistemaTickets:
    def __init__(self):
        self.cola = deque() # Usamos deque para eficiencia
        
    def generar_ticket(self, cliente):
        self.cola.append(cliente) # Enqueue
        print(f"Ticket generado para: {cliente}")
        
    def atender_cliente(self):
        if not self.cola:
            print("No hay clientes en espera.")
            return
        cliente = self.cola.popleft() # Dequeue
        print(f"Atendiendo a: {cliente}")

# --- Pruebas ---
print("\n--- CASO 2: ATENCIÓN AL CLIENTE (COLA) ---")
banco = SistemaTickets()
banco.generar_ticket("Ana")
banco.generar_ticket("Carlos")
banco.atender_cliente() # Atiende a Ana
banco.generar_ticket("Beatriz")
banco.atender_cliente() # Atiende a Carlos