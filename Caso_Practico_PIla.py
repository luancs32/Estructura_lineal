def verificar_parentesis(expresion):
    pila = []
    
    for caracter in expresion:
        if caracter == '(':
            pila.append(caracter) # Push
        elif caracter == ')':
            if not pila:
                return False # Hay un cierre sin apertura
            pila.pop() # Pop: Cierra el par
            
    # Si la pila está vacía al final, está balanceado
    return len(pila) == 0

# --- Pruebas ---
casos = ["((2+3)*5)", "((2+3)", ")("]
print("--- CASO 1: BALANCEO DE PARÉNTESIS (PILA) ---")
for caso in casos:
    resultado = "Correcto" if verificar_parentesis(caso) else "Incorrecto"
    print(f"Expresión: {caso} -> {resultado}")