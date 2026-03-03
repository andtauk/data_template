"""
Camada de Repository - Acesso a dados.

Este módulo é responsável pela leitura e escrita de dados:
- Leitura de arquivos CSV, Parquet, JSON
- Conexões com bancos de dados
- Chamadas a APIs externas

Os repositories abstraem a fonte de dados, permitindo que
a camada de services trabalhe apenas com objetos Python.

Exemplo de uso:
    from src.repository import MeuRepository
"""
