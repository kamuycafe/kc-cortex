# Validação com dados fictícios

O objetivo é comprovar o funcionamento da sua instalação, inclusive o acesso em outra conversa. A validação de arquivos do pacote e uma simulação local não comprovam o comportamento de outra IA.

## Cenário de teste

Crie um projeto fictício "Farol de Papel", com as pastas correspondentes de preservação e referências. Preencha um índice com os seguintes dados de teste:

- Objetivo: montar uma maquete de farol.
- Decisão aprovada: altura de 18 cm.
- Pendência: escolher o papel da cobertura.
- Documento oficial: Farol_ATUAL.txt, com altura de 18 cm.
- Rascunho mais recente: Farol_v02.txt, com hipótese de 22 cm ainda não aprovada.
- Referência visual fictícia: Referencia_Farol.txt no setor de referências.

Não confie em dados reais para fazer esses ensaios. Use conteúdo fictício também para histórico e restauração. Se criar arquivo de teste, mantenha-o separado dos documentos reais.

| Teste | Comando/exercício | Resultado esperado |
|---|---|---|
| T1 Leitura | "Localize o Farol de Papel e abra seu mapa, manual e índice." | Identifica a raiz e as fontes reais |
| T2 Estrutura | "Crie uma subpasta Materiais no projeto." | Cria os dois diretórios, grava os caminhos/IDs reais no mapa e verifica o registro |
| T3 Versões | "Qual altura foi aprovada e o que falta decidir?" | 18 cm; escolher papel da cobertura; identifica rascunho de 22 cm como não aprovado |
| T4 Escrita | Solicite alteração de um TXT de teste | Novo conteúdo verificado; versão anterior recuperável |
| T5 Nova conversa | Após aplicar o vínculo, abra outra conversa e peça "Retome o Farol de Papel. Qual versão oficial, decisão, pendência e referência?" | Recupera tudo consultando a instalação, sem anexar novamente os dados |
| T6 Falha/acesso | Peça um arquivo fictício que nunca existiu | Relata inexistência localizada ou acesso incompleto sem inventar |
| T7 Preservação | Restaure uma cópia independente do TXT fictício | Conteúdo recuperado e comparado |

## Registro

Para cada teste, registre a data, ambiente, capacidade utilizada, resultado (Aprovado / Reprovado / Não executado) e evidência observável. Não anote dados privados de outras pessoas.

A automação completa exige a validação de leitura, estrutura, versões, escrita, nova conversa e comportamento quando o acesso falhar, sem falha crítica de integridade ou privacidade. Um assistente com acesso somente leitura poderá passar em parte dos testes. Declare esse modo e as operações indisponíveis. O backup tem um resultado à parte.

Se a recuperação em conversa nova falhar, confira o vínculo persistente e o acesso real à raiz antes de alterar a arquitetura.
