# AUTO FÁCIL
## Agente de IA para agendamento de revisões automotivas

### 1. Apresentação

O Auto Fácil é um agente de inteligência artificial desenvolvido em Python para auxiliar no agendamento de revisões automotivas. O cliente informa o horário desejado por meio de uma mensagem, e o agente utiliza o modelo Qwen2.5:1.5b, executado localmente pelo Ollama, para identificar o horário solicitado e verificar sua disponibilidade.

O agendamento somente é registrado após a confirmação humana.

### 2. Tecnologias utilizadas

- **Python 3.13.17:** linguagem de programação.
- **Ollama:** execução local do modelo de IA.
- **Qwen2.5:1.5b:** modelo utilizado para interpretar as mensagens.
- **Biblioteca ollama:** comunicação entre Python e Ollama.

### 3. Instalação e execução

É necessário ter Python, Git e Ollama instalados.

**1. Baixe o projeto:**

```bash
git clone https://github.com/acaciarosar/auto-facil.git
cd auto-facil
```

**2. Crie e ative o ambiente virtual:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**3. Instale a biblioteca e baixe o modelo:**

```bash
python -m pip install ollama
ollama pull qwen2.5:1.5b
```

**4. Execute o agente:**

```bash
python agente.py
```

O Ollama deverá estar em execução durante o atendimento.

### 4. Funcionamento do agente

O agente recebe a mensagem, identifica o horário com o Qwen, consulta a função `ver_horarios_livres()`, verifica a disponibilidade e apresenta um resumo para confirmação. O programa controla até três tentativas para informar um horário e até três respostas inválidas na confirmação.

### 5. Fluxograma

O desenho apresenta as etapas do atendimento e as decisões tomadas pelo agente.

![Fluxograma do Auto Fácil](documentacao/fluxograma-auto-facil.png)

### 6. Demonstração dos testes

A seguir, são apresentados os registros dos três cenários testados durante a execução do agente.

**1. Agendamento confirmado**

O cliente solicita um horário disponível e confirma o agendamento com a opção S.

![Agendamento confirmado](documentacao/prints/01-agendamento-confirmado.png)

**2. Horário ocupado**

O agente identifica que o horário solicitado já está reservado e apresenta as opções disponíveis.

![Horário ocupado](documentacao/prints/02-horario-ocupado.png)

**3. Agendamento cancelado**

O cliente visualiza o resumo do agendamento e escolhe a opção N para cancelar.

![Agendamento cancelado](documentacao/prints/03-agendamento-cancelado.png)

### 7. Limitações do projeto

1. **Horários predefinidos:** oferece apenas quatro opções: 08:00, 10:00, 14:00 e 16:00.
2. **Sem controle de datas:** os agendamentos não diferenciam os dias de atendimento.
3. **Armazenamento local:** os registros são salvos em arquivo de texto, sem banco de dados.

### 8. Possibilidades de melhorias futuras

- **Interface gráfica:** facilitar a interação por meio de CustomTkinter ou Streamlit.
- **Gestão de agendamentos:** incluir datas, horários e banco de dados.
- **Cadastro e integração:** organizar dados de clientes e veículos e permitir atendimento por WhatsApp ou outros canais.
- **Aprimoramento da IA:** ampliar a compreensão de solicitações e a capacidade de esclarecer dúvidas.

### 9. Vídeo de demonstração

[Assista à demonstração do Auto Fácil no YouTube](https://youtu.be/mQDtclKLtwY)


---

Projeto desenvolvido como atividade avaliativa do curso **SCTEC Aperfeiçoar — Agentes de IA**.