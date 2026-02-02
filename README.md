# 🌐 Monitor de Disponibilidade de Sites (Resiliente)

Este é um script em Python desenvolvido para monitorar a saúde de uma lista de websites em tempo real. O projeto foca em **resiliência** e **persistência de dados**, garantindo que o monitoramento não seja interrompido por falhas de conexão ou entradas acidentais do usuário.

## 🚀 Funcionalidades

- **Monitoramento Contínuo**: Verifica uma lista de sites em intervalos definidos (ex: 60 segundos).
- **Tratamento de Erros (Try/Except)**: O programa não trava se encontrar um site inexistente ou se a internet oscilar.
- **Logs Persistentes**: Salva o histórico de todas as verificações em um arquivo `.txt` usando o modo *append*.
- **Encerramento Elegante**: Captura a interrupção `Ctrl+C` para fechar o programa com uma mensagem amigável, sem erros no terminal.
- **Identificação de Status HTTP**: Diferencia sites online (200), sites com acesso negado (ex: Amazon 503) e sites indisponíveis.

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **Biblioteca Requests**: Para chamadas HTTP.
- **Biblioteca Time**: Para controle de intervalos e timestamps.

## 📋 Como usar

1. Clone o repositório:
   ```bash
   git clone [https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git](https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git)