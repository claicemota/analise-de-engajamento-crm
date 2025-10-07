# Projeto: Plataforma de Análise de Comportamento de Usuário

Este projeto é uma plataforma web full-stack desenvolvida para coletar e analisar dados de engajamento e sentimento de usuários. O objetivo é demonstrar como dados podem ser transformados em insights acionáveis para otimizar estratégias de CRM, com foco em retenção e personalização da jornada do cliente.

### ✨ Funcionalidades Principais

*   **Autenticação de Usuários:** Sistema seguro de registro e login.
*   **Coleta de Dados Contínua:** Mecanismo de "check-in" diário para capturar KPIs de sentimento (escala 1-5) e feedback qualitativo.
*   **Dashboard de Análise:** Geração de relatórios visuais (gráficos de barra e linha) para monitorar a distribuição de sentimento e tendências ao longo do tempo.
*   **Segmentação de Usuários:** A análise permite a identificação de segmentos de risco (baixo sentimento) e oportunidades de fidelização (alto sentimento).

### 📊 Exemplo de Dashboard de Análise

Aqui estão exemplos dos relatórios gerados a partir dos dados coletados:

**Distribuição de Sentimento (Segmentação)**
![Gráfico de Distribuição do Humor](grafico_distribuicao_humor.png)

**Tendência de Sentimento (Monitoramento de KPI)**
![Gráfico de Tendência do Humor](grafico_tendencia_humor.png)

### 🛠️ Tecnologias Utilizadas

*   **Backend:** Python, Flask, SQLAlchemy
*   **Frontend:** HTML, CSS
*   **Análise de Dados:** Pandas, Matplotlib
*   **Banco de Dados:** SQLite

### 🚀 Como Executar Localmente

1.  Clone este repositório:
    ```bash
    git clone https://github.com/SEU-USUARIO/abraco-virtual.git
    cd abraco-virtual
    ```
2.  Crie e ative um ambiente virtual:
    ```bash
    python -m venv venv
    # Windows: venv\Scripts\activate | macOS/Linux: source venv/bin/activate
    ```
3.  Instale as dependências:
    ```bash
    pip install Flask Flask-SQLAlchemy werkzeug pandas matplotlib
    ```
4.  Execute a aplicação:
    ```bash
    python app.py
    ```
5.  Para gerar a análise, execute o script (após gerar alguns dados no app):
    ```bash
    python analise.py
    ```