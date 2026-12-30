<p align="center">
  <img src="assets/KC-Cortex.svg" alt="KC Cortex" width="186">
</p>

<h1 align="center">KC Cortex</h1>
<p align="center"><strong>Drive-Based Memory System</strong><br>Memória operacional externa para assistentes de IA · Kamuy Café</p>

> **Edição pública 3.0.0-rc.1 · PT-BR**  
> Candidata à publicação. A validação independente em uma nova conversa ainda está pendente.

## Para que serve?

KC Cortex é uma metodologia de organização documental que permite a um assistente de IA recuperar o contexto de projetos, consultar decisões aprovadas, localizar documentos e preservar a continuidade do trabalho em arquivos sob controle do usuário.

O projeto nasceu do **Armário 3.0**, a implementação pessoal desenvolvida no Kamuy Café. O nome da sua instalação é livre. Você pode chamar seu sistema de Cortex, Armário, Biblioteca ou qualquer outro nome, sem alterar a personalidade do seu assistente.

O Cortex funciona por meio de instruções em texto e arquivos de controle. O próprio prompt não conecta o armazenamento, concede acesso, treina uma IA, importa conversas ou cria memória automática. A disponibilidade de leitura e escrita depende das ferramentas e permissões efetivas do assistente.

## Comece aqui

**Você precisa apenas de [KC_Cortex_3.0.txt](KC_Cortex_3.0.txt).**

1. Abra o TXT e envie-o ao seu assistente, como anexo ou texto. Diga: "Quero configurar meu sistema de memória seguindo estas instruções."
2. Escolha um nome, o armazenamento autorizado e os projetos iniciais. O Google Drive foi a base da implementação original. Outros armazenamentos podem funcionar se a IA conseguir consultá-los.
3. O assistente verificará suas capacidades e proporá a estrutura. Com acesso de escrita e autorização, poderá criar os documentos; sem escrita, fornecerá os modelos para instalação manual.
4. Aplique o pequeno vínculo de consulta que o assistente entregar nas instruções persistentes disponíveis da conta ou do projeto. Se não houver esse recurso, guarde o vínculo para reenviá-lo quando necessário.
5. Faça o teste em uma conversa nova, usando apenas conteúdo fictício, antes de confiar informações importantes ao sistema.

O [guia de instalação](docs/Instalacao.md) detalha a configuração e o modo manual.

## Como o sistema organiza informações

```text
[Seu sistema]/
├── Mapa_do_Sistema.txt
├── Manual_de_Organizacao.txt
├── Memória/
│   └── Projeto Exemplo/
│       ├── Indice_do_Projeto.txt
│       ├── Manual_Tecnico.txt
│       └── Histórico/
└── Galeria/
    └── Projeto Exemplo/
        └── Histórico/
```

O mapa contém a localização dos arquivos e pastas. O manual contém regras de organização. A árvore de diretórios é espelhada entre Memória e Galeria, mas os arquivos são guardados no setor correspondente à sua necessidade de preservação. Uma arte insubstituível, por exemplo, pertence à área preservada.

| Nível | Documento | Função |
|---|---|---|
| 1 | Mapa | Encontrar a pasta e os arquivos certos |
| 2 | Índice do projeto | Retomar objetivos, decisões, estado e pendências |
| 3 | Manual técnico | Operar, manter, migrar ou reconstruir um projeto, quando aplicável |

Antes de trabalhar no projeto, a IA consulta o mapa, o manual e os documentos pertinentes. Após mudanças, verifica a gravação e atualiza o registro correspondente. Os arquivos originais e as versões anteriores são preservados.

## Exemplos de uso

- "Procure no meu sistema a última versão **aprovada** do projeto Exemplo."
- "Retome o projeto Exemplo. Quais são as decisões e pendências?"
- "Guarde este documento no setor correto e atualize o índice."
- "Crie uma subpasta de referências para o projeto e confira os dois lados do espelhamento."
- "Qual arquivo você realmente consultou para afirmar isso?"

## Compatibilidade e limites

| Acesso disponível | Uso |
|---|---|
| Leitura e escrita | Consulta e organização assistidas, conforme autorização |
| Somente leitura | Recuperação de contexto e produção dos arquivos para gravação manual |
| Sem conexão ao armazenamento | Uso manual com documentos fornecidos pelo usuário |
| Sem instruções persistentes | Retomada com o vínculo reenviado nas novas conversas |

Não há garantia de que todos os planos, contas, modelos, ferramentas ou provedores permitam as mesmas operações. Confira a capacidade na sua própria instalação. A persistência entre conversas depende de acesso real e do vínculo reaplicado ou persistido.

Uma pasta espelhada não é uma cópia de segurança. Configure backup independente, preserve dados essenciais e teste a recuperação. Consulte [validação](docs/Validacao.md) e [migração e manutenção](docs/Migracao_e_Manutencao.md).

## Arquivos

- [KC_Cortex_3.0.txt](KC_Cortex_3.0.txt) — instalador em forma de prompt autocontido.
- [templates/](templates/) — mapa, manual, índice, manual técnico e vínculo persistente editáveis.
- [docs/](docs/) — instalação, validação, migração e manutenção.
- [assets/](assets/) — identidade visual oficial.
- [tests/](tests/) — validação local e protocolo de teste real com dados fictícios.

## Estado do projeto

A metodologia original é utilizada no Kamuy Café. A adaptação pública conserva seus princípios de consulta, classificação, espelhamento, versionamento e continuidade, com nomes opcionais e sem dados privados da instalação original. A edição pública está em fase de validação; [resultados dos testes](docs/Resultados_da_Validacao.md).

## Licença e créditos

Desenvolvido pelo Kamuy Café. Prompt, modelos, documentação e testes sob a [licença MIT](LICENSE). A identidade visual tem [condições próprias](assets/README.md).

Feito na bancada, à base de café!
