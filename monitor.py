import requests
import time

# Criando a lista de sites para monitorar
sites = [
    "https://www.google.com",
    "https://github.com",
    "https://www.amazon.com.br",
    "https://um-site-que-nao-existe.com" # Adicione um falso para testar o erro depois!
]

print("🚀 Monitorando sites em tempo real... (Pressione Ctrl+C para parar)")


try:
    while True:

        with open("status_sites.txt", "a", encoding="utf-8") as arquivo:
            arquivo.write(f"\n--- Verificação em: {time.ctime()} ---\n")

            for site in sites:
                # Seu código atual vem aqui dentro...
                print(f"Testando o site: {site}")
                try:
                # Tente fazer a conexão
                    resposta = requests.get(site, timeout=5) # timeout evita que ele espere para sempre
                
                    if resposta.status_code == 200:
                        print("✅ O site está online!")
                        arquivo.write(f"{site}: ONLINE\n") # Registro no HD
                    else:
                        print(f"⚠️ O site respondeu com erro: {resposta.status_code}")
                        arquivo.write(f"{site}: ERRO {resposta.status_code}\n")
                    
                except requests.exceptions.RequestException:
                # Se houver erro de conexão (como no site falso), ele cai aqui
                    print("❌ Erro: Não foi possível conectar ao site (ele pode não existir).")
                    arquivo.write(f"{site}: INDISPONÍVEL\n")
        print("💤 Aguardando 60 segundos para a próxima verificação...")
        # 3. Pausa de 1 minuto (60 segundos)
        time.sleep(60)
except KeyboardInterrupt:
    # Este bloco captura o Ctrl + C e impede o erro vermelho no terminal
    print("\n\n👋 Interrupção detectada! Encerrando o monitor com segurança...")
    print("✅ Todos os dados foram salvos no arquivo. Até logo!")

