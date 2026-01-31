# 📊 Analisador de Dados Inteligente (Flask + IA)

Este projeto é uma ferramenta web escalável para análise exploratória de dados automática. Ele permite que utilizadores façam upload de grandes volumes de dados (CSV) e gerem visualizações interativas em tempo real sem recarregar a página.

## 🚀 Tecnologias Utilizadas
- **Backend:** Python & Flask (Micro-framework)
- **Frontend:** HTML5, Materialize CSS (Design Responsivo)
- **Visualização:** Plotly.js (Gráficos Dinâmicos)
- **Manipulação de Dados:** Pandas
- **Comunicação:** AJAX / Fetch API (Assíncrono)

## 🧠 Conceitos de Engenharia de Dados Aplicados
- **Gestão de Sessão e Persistência:** Implementação de armazenamento com uma variavel global que guarda o dataframe.
- **Processamento In-Memory:** Otimização de leitura de dados para reduzir a latência de resposta.
- **Arquitetura Cliente-Servidor:** Separação clara entre a lógica de processamento de dados e a camada de apresentação.

## 🛠️ Como Executar
1. Instale as dependências: `pip install flask pandas plotly`
2. Execute a aplicação: `python app.py`
3. Aceda a `http://localhost:5000`

## 📈 Próximos Passos
- [ ] Adicionar módulo de Machine Learning para detecção de outliers.
- [ ] Exportação de relatórios em PDF.
- [ ] Autenticação de utilizadores.
