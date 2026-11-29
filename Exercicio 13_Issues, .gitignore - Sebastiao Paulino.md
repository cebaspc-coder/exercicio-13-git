**Curso:** Tecnologia em Rede de Computadores — 2º Período  
**Disciplina:** Técnicas de Versionamento de Código  
**Aluno:** Sebastião Paulino da Costa  
**Matrícula:** 20261164050029  
**Professor(a):** Pedro Victor Andrade Alves  

# Exercícios — Aula 13


## 1 - Issues. Crie três issues no seu repositório (uma de bug, uma de melhoria, uma de dúvida), usando labels apropriadas. Envie os links.

* **Issue 1 (Bug - label `bug`):** https://github.com/cebaspc-coder/exercicio-13-git/issues/1
* **Issue 2 (Melhoria - label `enhancement`):** https://github.com/cebaspc-coder/exercicio-13-git/issues/4
* **Issue 3 (Dúvida - label `question`):** https://github.com/cebaspc-coder/exercicio-13-git/issues/3

## 2 - Fechamento automático. Faça um commit ou PR que feche uma das issues usando Closes #N. Comprove que a issue foi fechada.

* **Issue fechada:** https://github.com/cebaspc-coder/exercicio-13-git/issues/1
* **Mensagem de commit utilizada:** `docs: adiciona questao 1 e corrige formatacao. Closes #1`
* **Comprovação:** Após o envio (`git push`) do *commit* contendo a palavra-chave `Closes #1` para a *branch* `main`, o GitHub fechou a Issue #1 automaticamente, alterando seu status de *Open* para *Closed* e vinculando o *commit* diretamente na linha do tempo da issue.


## 3 - .gitignore. Crie um .gitignore para um projeto (escolha uma linguagem) ignorando dependências, arquivos compilados, .env e arquivos do sistema. Cole o conteúdo e explique cada bloco.
**Linguagem escolhida:** Python

**Conteúdo do arquivo `.gitignore`:**

```gitignore
# Dependências e ambientes virtuais (Python)
venv/
.venv/
env/

# Arquivos compilados e cache de bytecode
__pycache__/
*.py[cod]
*$py.class
build/
dist/
*.egg-info/

# Variáveis de ambiente e segredos locais
.env
.env.local
*.key

# Arquivos gerados pelo sistema operacional e editores
.DS_Store
Thumbs.db
desktop.ini
.vscode/
```
**Explicação de cada bloco:**

* **Dependências e ambientes virtuais (`venv/`, `.venv/`, `env/`):** Ignora as pastas onde o gerenciador de pacotes (`pip`) instala bibliotecas externas localmente. Como essas dependências podem ser reinstaladas a partir de um ficheiro `requirements.txt`, versioná-las deixaria o repositório desnecessariamente pesado.
* **Arquivos compilados e cache de bytecode (`__pycache__/`, `*.py[cod]`, `build/`, `dist/`):** Ignora os ficheiros binários gerados automaticamente pelo interpretador Python para acelerar a execução e os pacotes gerados durante o *build*, pois são artefatos derivados do código-fonte.
* **Variáveis de ambiente e segredos locais (`.env`, `.env.local`, `*.key`):** Impede o envio acidental de ficheiros que armazenam senhas de banco de dados, chaves de API, *tokens* de acesso e configurações sensíveis específicas de cada máquina.
* **Arquivos gerados pelo sistema operacional e editores (`.DS_Store`, `Thumbs.db`, `desktop.ini`, `.vscode/`):** Ignora metadados ocultos criados pelo Windows ou macOS para visualização de pastas, além de preferências pessoais do editor de código que não fazem parte da aplicação.


## 4 - Segredo versionado. Simule um arquivo config.local.json já commitado e remova-o do rastreamento com git rm --cached, passando a ignorá-lo. Explique por que isso é importante para a segurança.

**Comandos executados na simulação:**

**Comandos executados na simulação:**

```bash
echo '{"api_key": "SEGREDO_12345", "db_password": "senha_secreta"}' > config.local.json
git add config.local.json
git commit -m "chore: adiciona arquivo de configuracao local"

git rm --cached config.local.json
echo "config.local.json" >> .gitignore
git add .gitignore
git commit -m "fix: remove config.local.json do rastreamento e adiciona ao .gitignore"
```
**Por que isso é importante para a segurança?**

* **Proteção de credenciais em repositórios remotos:** Ficheiros de configuração local costumam armazenar senhas de banco de dados, chaves de API e *tokens* privados. Se continuarem rastreados, qualquer pessoa com acesso ao repositório (ou qualquer utilizador na internet, caso o repositório seja público) poderá ler essas credenciais e comprometer servidores ou contas na nuvem.
* **Preservação do ambiente local:** O parâmetro `--cached` remove o ficheiro do controlo de versão sem o apagar do disco do programador, permitindo que a aplicação continue a funcionar localmente enquanto o `.gitignore` impede que futuras alterações voltem a ser enviadas ao GitHub.
* **Nota adicional de segurança:** Como o ficheiro já existia num *commit* anterior do histórico, em cenários reais também é obrigatório **revogar e gerar novas chaves/senhas** (e, se necessário, limpar o histórico com ferramentas como `git filter-repo`), pois o conteúdo antigo permanece acessível nos *commits* anteriores.

**Por que isso é importante para a segurança?**

* **Proteção de credenciais em repositórios remotos:** Ficheiros de configuração local costumam armazenar senhas de banco de dados, chaves de API e *tokens* privados. Se continuarem rastreados, qualquer pessoa com acesso ao repositório (ou qualquer utilizador na internet, caso o repositório seja público) poderá ler essas credenciais e comprometer servidores ou contas na nuvem.
* **Preservação do ambiente local:** O parâmetro `--cached` remove o ficheiro do controlo de versão sem o apagar do disco do programador, permitindo que a aplicação continue a funcionar localmente enquanto o `.gitignore` impede que futuras alterações voltem a ser enviadas ao GitHub.
* **Nota adicional de segurança:** Como o ficheiro já existia num *commit* anterior do histórico, em cenários reais também é obrigatório **revogar e gerar novas chaves/senhas** (e, se necessário, limpar o histórico com ferramentas como `git filter-repo`), pois o conteúdo antigo permanece acessível nos *commits* anteriores.

## 5 - Conventional Commits. Reescreva as mensagens abaixo no padrão Conventional Commits: "adicionei login", "bug resolvido", "mexi no readme", "mudei uns nomes de variável".

| Mensagem original | Padrão Conventional Commits | Tipo utilizado e justificativa |
| :--- | :--- | :--- |
| `"adicionei login"` | `feat: adiciona funcionalidade de login` *(ou `feat(auth): adiciona autenticacao de usuario`)* | **`feat`:** Introduz uma nova funcionalidade (*feature*) ao projeto. |
| `"bug resolvido"` | `fix: corrige falha no fluxo de execucao` | **`fix`:** Corrige um defeito ou comportamento inesperado (*bug*) no código. |
| `"mexi no readme"` | `docs: atualiza instrucoes no README.md` | **`docs`:** Altera apenas a documentação do projeto, sem modificar código funcional. |
| `"mudei uns nomes de variável"` | `refactor: renomeia variaveis para maior clareza` | **`refactor`:** Reestrutura e melhora a legibilidade do código sem corrigir bugs nem adicionar novas funcionalidades. |

(Nota: Em Conventional Commits, além do prefixo adequado — feat, fix, docs, refactor —, usa-se letra minúscula após os dois pontos e o verbo no modo imperativo/presente do indicativo, como "adiciona", "corrige", "atualiza", "renomeia", em vez do passado).

## 6 - README. Escreva um README.md completo (título, descrição, instalação, uso, licença) para um projeto seu. Envie o link do arquivo no GitHub.

* **Link do arquivo no GitHub:** https://github.com/cebaspc-coder/exercicio-13-git/blob/main/README.md
* **Estrutura incluída no `README.md`:** Título do projeto, descrição funcional, lista de funcionalidades, passo a passo de instalação (clone, ambiente virtual e dependências), exemplos de uso via terminal e definição de licença (MIT).