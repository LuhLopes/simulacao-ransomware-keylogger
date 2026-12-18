# Keylogger: funcionamento e análise

## Conceito

Keylogger é um mecanismo que registra entradas de teclado. Pode ser utilizado em contextos legítimos e transparentes, como diagnóstico autorizado, mas também pode ser abusado para capturar senhas, mensagens e dados pessoais sem consentimento.

## Riscos

- Roubo de credenciais;
- exposição de informações pessoais e corporativas;
- comprometimento de contas;
- fraude e violação de privacidade.

## Indicadores e contexto

Um keylogger malicioso pode tentar obter execução persistente, ocultar sua atividade ou transmitir dados. Em uma investigação, a equipe de segurança deve observar processos desconhecidos, mecanismos de inicialização suspeitos, conexões inesperadas e alertas de ferramentas de proteção.

## Demonstração segura

O arquivo `scripts/captura_voluntaria_demo.py` pede ao participante que digite uma frase de teste no terminal e grava somente essa linha em um arquivo temporário. Não captura eventos globais do teclado, não opera em segundo plano, não oculta sua atividade e não envia dados por e-mail ou rede.

## Privacidade e ética

Qualquer registro de entrada deve ser transparente, limitado ao propósito informado, autorizado e protegido. Capturar dados de outra pessoa sem consentimento pode violar sua privacidade e a legislação aplicável.
