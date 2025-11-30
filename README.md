Estruturas de Árvores: KD-Tree, Árvore Rubro-Negra e Árvore 2-3-4
📌 Descrição do Projeto

Este projeto implementa e demonstra três tipos de estruturas de árvores utilizadas em organização e busca de dados:

1. KD-Tree 2D

Apenas explicação conceitual.

Implementação simples com inserção e busca.

Alterna comparação entre eixo X e eixo Y.

2. Árvore Rubro-Negra (Red-Black Tree)

Implementação completa.

Operações: inserção, remoção, busca, balanceamento automático.

Inclui rotações e ajustes de cor.

3. Árvore 2-3-4 (B-Tree de ordem 4)

Implementação completa.

Inserção com divisão automática de nós.

Impressão por níveis.

Estrutura balanceada por construção.

O código foi desenvolvido inteiramente em Python, com estruturas manuais, sem uso de bibliotecas de árvores, conforme regras da disciplina de Teoria de Grafos.

📁 Estrutura de Arquivos
📦 trabalho_arvores
├── arvore_kd.py              # KD-Tree 2D (explicação + demonstração)
├── arvore_rubro_negra.py     # Implementação completa da Red-Black Tree
├── arvore_234.py             # Implementação completa da Árvore 2-3-4
├── main.py                   # Demonstração integrada das três árvores
└── README.md                 # Este arquivo

🛠 Requisitos

Python 3.x

Nenhuma biblioteca externa obrigatória

(Opcional) matplotlib ou graphviz podem ser usadas para visualizar árvores

▶️ Como Executar

Clone ou baixe o repositório.

Abra o terminal na pasta do projeto.

Execute:

python main.py

O programa main.py executa:

Inserção e busca de pontos na KD-Tree

Inserção, remoção e impressão da Árvore Rubro-Negra

Inserção e impressão por níveis da Árvore 2-3-4

📌 Observações Importantes

A Árvore Rubro-Negra e a Árvore 2-3-4 possuem balanceamento automático.

A KD-Tree, conforme a rubrica, foi desenvolvida apenas para demonstração conceitual.

Todos os valores utilizados na demonstração possuem mais de 21 nós, atendendo à exigência mínima da disciplina.

O código foi implementado de forma didática e original, seguindo os conceitos da matéria.

📊 Resultados Esperados
KD-Tree

Busca de pontos retornando True ou False.

Árvore Rubro-Negra

Impressão da árvore antes e depois de uma remoção.

Estrutura sempre balanceada conforme as regras R-B.

Árvore 2-3-4

Impressão por níveis.

Nós contendo 1, 2 ou 3 chaves, conforme a lógica da árvore.

As três implementações confirmam o funcionamento correto das operações de inserção, busca, remoção (quando aplicável) e balanceamento.

👤 Autor

Samuel Paula Nunes Salheb
CESUPA — Disciplina: Teoria de Grafos — Ano: 2025