# Monitor de Conectividade e Latência de Rede

Ferramenta em linha de comando desenvolvida em Python para testar a disponibilidade de hosts, medir latência (ping) e registrar logs de estabilidade de conexão em redes locais e externas.

## Funcionalidades

* Verificação contínua de disponibilidade de servidores e gateways (ICMP/TCP).
* Cálculo de latência média, mínima, máxima e perda de pacotes.
* Exportação automática de relatórios de diagnóstico em formato `.log` e `.csv`.

## Instalação

1. Clone este repositório para a sua máquina local:
   ```bash
   git clone [https://github.com/cebaspc-coder/exercicio-13-git.git](https://github.com/cebaspc-coder/exercicio-13-git.git)
   ```

2. Acesse o diretório do projeto:
   ```bash
   cd exercicio-13-git
   ```

3. Crie e ative um ambiente virtual Python:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # No Windows: .venv\Scripts\activate
   ```

4. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

Execute o script principal informando o endereço IP ou domínio desejado e a quantidade de pacotes:

```bash
python monitor_rede.py --host 8.8.8.8 --count 10
```

Exemplo de saída no terminal:
```text
[OK] Host: 8.8.8.8 | Enviados: 10 | Recebidos: 10 | Perda: 0% | Latência média: 18.4 ms
```

## Licença

Este projeto está sob a licença **MIT**. Consulte o arquivo `LICENSE` para mais detalhes.