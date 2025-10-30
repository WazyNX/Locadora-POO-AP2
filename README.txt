PROJETO: Sistema de Locadora de Carros

1. OBJETIVO:
   Sistema em Python orientado a objetos que gerencia aluguel de carros,
   calcula multas por atraso e aplica limite de locações por cliente.

2. ESTRUTURA:
   - src/locadora.py → código principal
   - tests/test_locadora.py → testes unitários
   - requirements.txt → dependências
   - README.txt → instruções de uso

3. AMBIENTE VIRTUAL:
   python -m venv venv-locadora
   venv-locadora\Scripts\activate        # Windows
   source venv-locadora/bin/activate       # Linux/Mac
   pip install -r requirements.txt

4. EXECUÇÃO DOS TESTES:
   pytest -v

5. REGRAS:
   - Máx. 2 locações por cliente
   - Multa: R$50/dia após 3 dias de uso
   - Erros tratados: carro indisponível, limite excedido, devolução inválida
