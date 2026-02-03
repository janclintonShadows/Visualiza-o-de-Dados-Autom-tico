# 📊 Visualização de Dados Automática

Este projeto é uma aplicação **Flask** que permite ao usuário carregar datasets em formato CSV e gerar gráficos interativos com **Plotly**, sem necessidade de escrever código manualmente.  
O objetivo é facilitar a análise exploratória de dados de forma rápida e intuitiva.

---

## 🚀 Funcionalidades
- Upload de ficheiros CSV diretamente pela interface web.
- Resumo automático do dataset (linhas, colunas, tipos de dados).
- Visualização das primeiras linhas da tabela.
- Seleção de colunas para análise.
- Geração de gráficos interativos com Plotly:
  - Barras
  - Área
  - Histograma
  - Dispersão
- Interface moderna com **MaterializeCSS**.

---

## 🛠️ Tecnologias utilizadas
- [Python](https://www.python.org/)  
- [Flask](https://flask.palletsprojects.com/)  
- [Pandas](https://pandas.pydata.org/)  
- [Plotly](https://plotly.com/python/)  
- [MaterializeCSS](https://materializecss.com/)  

---

## 🧠 Conceitos de Engenharia de Dados Aplicados
- **Gestão de Sessão e Persistência:** Implementação de armazenamento com uma variavel global que guarda o dataframe.
- **Processamento In-Memory:** Otimização de leitura de dados para reduzir a latência de resposta.
- **Arquitetura Cliente-Servidor:** Separação clara entre a lógica de processamento de dados e a camada de apresentação.


---

## ⚙️ Instalação e execução

1. Clonar o repositório:
   ```bash
   git clone https://github.com/janclintonShadows/Visualiza-o-de-Dados-Autom-tico.git
   cd Visualiza-o-de-Dados-Autom-tico

## 🛠️ Como Executar
1. Instale as dependências: `pip install -r requirements.txt`
2. Execute a aplicação: `python app.py`
3. Aceda a `http://localhost:5000`


---
## 📊 Exemplo de uso
1. 	Carregar um ficheiro CSV.
2. 	Ver resumo automático do dataset.
3. 	Selecionar colunas e tipo de gráfico.
4. 	Visualizar o gráfico interativo diretamente na página.


## 📝 Contribuição
Sinta-se livre para abrir issues e enviar pull requests com melhorias ou novas funcionalidades.

## 📈 Próximos Passos
- [ ] Adicionar módulo de Machine Learning para detecção de outliers.
- [ ] Exportação de relatórios em PDF.
- [ ] Autenticação de utilizadores.

