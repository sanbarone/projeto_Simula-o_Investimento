Projeto Educacional: Simulação de Malwares com Python

Este projeto foi desenvolvido com o objetivo de demonstrar, em um ambiente seguro e controlado, o funcionamento interno de dois tipos de malwares proeminentes: Ransomware e Keylogger. A simulação é estritamente educacional e visa aprimorar a compreensão sobre cibersegurança e as estratégias de defesa.

1. Ransomware Simulado

O Ransomware é um tipo de malware que criptografa os arquivos da vítima, exigindo um pagamento (resgate) para a chave de descriptografia.

1.1. Funcionamento

O script ransomware_simulado.py utiliza a biblioteca cryptography do Python com o algoritmo Fernet (que é uma implementação de AES-128 em modo CBC).

1.Geração da Chave: Uma chave de criptografia única é gerada. Em um ataque real, esta chave seria enviada ao atacante. Na simulação, ela é salva localmente em chave.key para permitir a recuperação.

2.Criptografia: O script percorre os arquivos de teste (file1.txt, file2.txt, password.txt), criptografa seu conteúdo e salva a versão criptografada com a extensão .encrypted. O arquivo original é deletado.

3.Nota de Resgate: Uma nota de resgate (LEIA_ME_RESGATE.txt) é criada, informando a vítima sobre o sequestro dos dados e as instruções para o pagamento.

4.Descriptografia (Recuperação): A simulação de recuperação carrega a chave e reverte o processo, descriptografando os arquivos e deletando as versões .encrypted.

1.2. Código-Fonte (ransomware_simulado.py)

O código-fonte completo está disponível no arquivo ransomware_simulado.py.

2. Keylogger Simulado

O Keylogger é um software malicioso que registra as teclas digitadas pelo usuário, permitindo que o atacante roube credenciais, informações pessoais e dados sensíveis.

2.1. Funcionamento

O script keylogger_simulado.py simula a lógica de captura e exfiltração de dados. Devido às restrições de ambiente (que impedem a captura real de eventos de teclado), a simulação foca nos passos lógicos:

1.Captura Simulada: Uma lista predefinida de caracteres (simulando um nome de usuário e senha) é "capturada" e gravada em um arquivo de log (keylog.txt).

2.Furtividade: O script simula a execução em segundo plano e a ausência de interface gráfica.

3.Exfiltração e Limpeza: O script simula o envio do arquivo de log por e-mail para o atacante (usando um placeholder para a função smtplib real) e, em seguida, deleta o arquivo keylog.txt localmente para manter a furtividade.

2.2. Código-Fonte (keylogger_simulado.py)

O código-fonte completo está disponível no arquivo keylogger_simulado.py.

3. Reflexão sobre Defesa e Prevenção

A melhor defesa contra malwares é uma estratégia em camadas. A documentação detalhada sobre as medidas de prevenção está no arquivo DEFESA_E_PREVENCAO.md.

Tipo de Defesa
Exemplos Chave
Tecnológica
Antivírus/EDR, Firewall, Sandboxing, Backup 3-2-1.
Comportamental
Conscientização sobre Phishing, Uso de Gerenciadores de Senhas, Autenticação Multifator (MFA).


A principal lição é que o Backup Off-site é a única garantia contra o Ransomware, e o MFA é a melhor defesa contra o uso de credenciais roubadas por Keyloggers.




Arquivos Anexados:

1.ransomware_simulado.py: Código-fonte do Ransomware Simulado.

2.keylogger_simulado.py: Código-fonte do Keylogger Simulado.

3.Defesa_e_Prevenção_Contra_Ransomware_e_Keyloggers_FINAL: Documentação detalhada sobre as medidas de defesa.







