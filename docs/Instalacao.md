# Instalação do KC Cortex 3.0

## 1. Antes de iniciar

Escolha onde deseja guardar a memória operacional. A conta deve ser controlada por você, com acesso protegido e mecanismos de recuperação adequados. O armazenamento precisa ser acessível ao assistente para que ele possa consultar documentos. O acesso de escrita é necessário para organização automática.

Conecte o armazenamento no recurso oferecido pelo seu assistente, quando disponível. Não compartilhe senhas ou tokens pelo chat. Use permissões adequadas ao seu objetivo e confira a conta escolhida.

A instalação não exige um aplicativo próprio, script, modelo de IA especial ou serviço pago do Kamuy Café. O armazenamento e o assistente que você escolher podem ter requisitos próprios.

## 2. Instalação assistida

Envie [KC_Cortex_3.0.txt](../KC_Cortex_3.0.txt) e diga:

> Quero configurar meu sistema de memória seguindo este arquivo. Preserve minhas instruções atuais.

Em conjunto com a IA, defina o nome, o local autorizado, as categorias iniciais, o escopo de autonomia e a política de preservação. A IA deve verificar a capacidade de leitura e escrita usando dados fictícios. Se alguma operação não estiver disponível, ela deve explicar e adaptar o procedimento.

Uma instalação básica contém a raiz, o mapa, o manual e os dois setores. O usuário pode chamar os setores de Memória e Galeria, Armário e Galeria ou outros nomes. As categorias podem começar vazias. O mapa guarda a estrutura real.

Evite copiar a árvore de projetos de outra pessoa. Crie categorias adequadas à sua rotina.

## 3. Instalação manual

Se o assistente não puder criar arquivos ou pastas, siga o procedimento:

1. Crie uma raiz dedicada dentro da área autorizada.
2. Crie os dois setores com os nomes escolhidos.
3. Crie as categorias iniciais e suas correspondentes nos dois setores.
4. Baixe e preencha [Mapa_do_Sistema.txt](../templates/Mapa_do_Sistema.txt) e [Manual_de_Organizacao.txt](../templates/Manual_de_Organizacao.txt). Salve ambos na raiz, em UTF-8. Use caminhos reais e IDs da sua conta, se existirem.
5. Se desejar, crie um projeto de teste nos dois setores e preencha seu [índice](../templates/Indice_do_Projeto.txt). O [manual técnico](../templates/Manual_Tecnico.txt) será útil quando houver requisitos de manutenção ou reconstrução.
6. Envie o caminho, link ou referência da raiz à IA. Peça que localize o mapa, leia as regras e encontre o projeto de teste. Se a IA não acessar o armazenamento, forneça os arquivos necessários como anexos.
7. Quando chegar a hora de guardar novas informações, a IA poderá produzir o TXT atualizado para você salvar. Faça a leitura posterior quando possível.

## 4. Vínculo entre conversas

Use o [modelo de vínculo](../templates/Vinculo_Persistente.txt) preenchido pelo assistente. Inclua o endereço real da raiz e os nomes efetivos dos documentos, sem segredos. Adicione esse vínculo às instruções persistentes do assistente ou do projeto, se o recurso estiver disponível e for adequado.

Mantenha sua personalidade e as demais instruções existentes. Guardar o prompt no Drive não altera as configurações do assistente. Sem uma função persistente, preserve o vínculo em local acessível e forneça-o na conversa em que precisar utilizá-lo.

## 5. Primeiro uso

Faça os [testes de validação](Validacao.md) em uma pasta dedicada a dados fictícios. Teste a retomada em outra conversa, sem anexar novamente os detalhes do projeto. Registre o que funcionou e o que ficou pendente.

A instalação pode ser usada em modo manual ou de leitura quando a escrita não existir. Nesse caso, mantenha expectativas compatíveis e não declare a automação completa.

## 6. Problemas comuns

| Sintoma | O que verificar |
|---|---|
| Não encontra a raiz | Conta, permissões, link/caminho e disponibilidade do conector |
| Lê, mas não salva | Capacidade de escrita e autorização na raiz. Se necessário, use o modo manual |
| Cria uma pasta em um setor só | Corrija o par espelhado, atualize o mapa e releia a gravação |
| Recupera rascunho como versão final | Confirme status no índice e na evidência de aprovação |
| Não encontra arquivos em conversa nova | Vínculo persistente, escopo do projeto e acesso real ao armazenamento |
| Diz que salvou sem evidência | Peça releitura do arquivo e identificação do destino verificado |
| Perdeu histórico ou links após migração | Restaure a cópia preservada e atualize o mapa com referências reais |
