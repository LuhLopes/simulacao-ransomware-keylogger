# Ransomware: funcionamento e análise

## Conceito

Ransomware é uma categoria de software malicioso que impede o acesso a dados ou sistemas, frequentemente por meio de criptografia, e exige pagamento para suposta recuperação. O pagamento não garante a devolução dos dados.

## Etapas comuns de um incidente

1. Acesso inicial por credenciais comprometidas, exploração de vulnerabilidade ou engenharia social.
2. Execução do código malicioso no ambiente.
3. Tentativa de ampliar privilégios ou alcançar outros sistemas.
4. Acesso, cópia ou preparação de dados.
5. Criptografia ou outra forma de interrupção do acesso.
6. Exibição de uma mensagem de extorsão.

Nem todo incidente segue exatamente essa sequência.

## Impactos

- Indisponibilidade de arquivos e serviços;
- interrupção das operações;
- custos de recuperação e investigação;
- exposição de dados, quando há exfiltração;
- impactos legais, reputacionais e operacionais.

## Demonstração segura

O arquivo `scripts/simulador_ransomware.py` usa Fernet para cifrar um único arquivo fictício criado em uma pasta temporária exclusiva. A chave é gerada em tempo de execução e mantida na memória para permitir a recuperação imediata. O programa não acessa arquivos preexistentes do usuário.

Essa demonstração ilustra o conceito de confidencialidade/integridade da cifra e a indisponibilidade temporária do conteúdo, mas não representa um ransomware real.

## Cuidados

- Não executar amostras reais de malware em computadores pessoais.
- Não testar códigos em arquivos importantes.
- Usar snapshots e máquinas virtuais isoladas quando houver laboratório autorizado.
- Manter backups offline ou imutáveis e testar a restauração.
