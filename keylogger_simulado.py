import os
import time

LOG_FILE = "keylog.txt"
SIMULATED_KEYS = [
    "u", "s", "e", "r", "n", "a", "m", "e", ":", " ", "j", "o", "h", "n", ".", "d", "o", "e", "\n",
    "p", "a", "s", "s", "w", "o", "r", "d", ":", " ", "S", "e", "c", "r", "e", "t", "1", "2", "3", "!"
]

# 1. Simulação da Captura de Teclas
def simulate_key_capture():
    print("--- SIMULAÇÃO DE KEYLOGGER INICIADA ---")
    print(f"Capturando teclas simuladas e salvando em '{LOG_FILE}'...")
    
    with open(LOG_FILE, "a") as f:
        for key in SIMULATED_KEYS:
            # Simula a escrita de cada tecla
            f.write(key)
            # time.sleep(0.01) # Simula um pequeno atraso
            
    print("Captura de teclas simulada concluída.")

# 2. Simulação do Envio por E-mail
def simulate_email_send():
    print("\n--- SIMULAÇÃO DE ENVIO DE LOG POR E-MAIL ---")
    
    if not os.path.exists(LOG_FILE):
        print(f"Erro: Arquivo de log '{LOG_FILE}' não encontrado.")
        return
        
    # Em um cenário real, você usaria a biblioteca smtplib para enviar o arquivo.
    # O código abaixo é um placeholder para fins educacionais e de segurança.
    
    print(f"Log de teclas simulado pronto para envio: {LOG_FILE}")
    print("A função real de envio por e-mail (usando smtplib) seria implementada aqui.")
    print("O log seria anexado e enviado para o e-mail do atacante.")
    
    # Simulação de limpeza do log após o envio
    os.remove(LOG_FILE)
    print("Log enviado e deletado localmente para manter a furtividade.")
    print("--- SIMULAÇÃO DE ENVIO DE E-MAIL CONCLUÍDA ---")

# 3. Simulação da Furtividade
def simulate_stealth():
    # Em um cenário real, o keylogger:
    # - Seria compilado em um executável (.exe)
    # - Seria adicionado a chaves de registro para inicialização automática
    # - Rodaria como um processo em segundo plano sem interface gráfica
    print("\n--- SIMULAÇÃO DE FURTIVIDADE ---")
    print("O Keylogger real seria executado em segundo plano, sem janelas ou ícones.")
    print("Nesta simulação, focamos na lógica de captura e envio.")

if __name__ == "__main__":
    simulate_key_capture()
    simulate_email_send()
    simulate_stealth()
