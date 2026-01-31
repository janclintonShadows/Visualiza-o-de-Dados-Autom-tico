from flask import Flask, render_template, request,session, jsonify
import pandas as pd
import io
import json
import plotly
import plotly.express as px


app = Flask(__name__)
app.secret_key = "segredo"

# criando o dataframe como uma variavel global para guardar os dados entre requesições
df = None

@app.route("/", methods =['GET','POST'])
def index():
	data_info = None
	tabela_html = None
	graphJSON = None
	global df


	# vamos criar um condicional para capturar tabelas inseridas pelo usuario
	if request.method == 'POST':
		file = request.files.get('file')

		if file and file.filename.endswith('.csv'):
			#Lemos directamente o ficheiro CSV na memoria (buffer)
			# O que cria um ficheiro temporario na memoria
			df = pd.read_csv(io.StringIO(file.stream.read().decode('utf-8')))

			# session['data'] = df.to_json()
			# print(file.filename, file)

			# PRocessamento de Dados: e gerar estatisticas rápidas e básicas
			data_info = {
			"linhas": df.shape[0],
			'colunas': df.shape[1],
			'nomes_colunas': ", ".join(df.columns.tolist()),
			"colunas_numericas":", ".join(df.select_dtypes('number').columns.tolist()),
			"colunas_categoricas":", ".join(df.select_dtypes('object').columns.tolist()),
			"todas_colunas":df.columns.tolist()
			}
			print('veio ate aqui 0')

			# Converter as primeiras 5 linhas para HTML (com classes do Materialize)
			tabela_html = df.head(10).to_html(classes='highlight responsive-table centered')

	return render_template('index.html', info=data_info, table=tabela_html)

@app.route("/gerar_grafico", methods= ['POST'])
def gerar_grafico():
	config = request.get_json() # recebe ficheiro json do js
	col_x = config.get('col_x')
	col_y = config.get("col_y")
	tipo_grafico = config.get('tipo')
	global df
	print(col_x, col_y, tipo_grafico)

	# verificando se o valor foi realmente salvo na na variavel global
	if df is None:
		return jsonify({"error": "Nenhum dataset carregado"}), 400

	# recupera os dados da sessão
	# df = pd.read_json(session.get('data'))

	# vamos analisar as condições começando se os dados são iguais
	if col_x == col_y:
		if pd.api.types.is_numeric_dtype(df[col_x]):
			print('Tipos numericos histograma')
			fig = px.histogram(df, x=col_x, template='plotly_white')
		else:
			# contagem do valor categorico
			print('contagem valores categoricos')
			contagem = df[col_x].value_counts().reset_index()
			contagem.columns = [col_x, "frequencia"]
			fig = px.bar(contagem, x=col_x, y="frequencia", title=f"Contagem de {col_x}", template="plotly_white")
	elif pd.api.types.is_numeric_dtype(df[col_x]):
		if pd.api.types.is_numeric_dtype(df[col_y]):
			fig = px.scatter(df, x=col_x, y=col_y, template="plotly_white")
			print('Tipos numericos, sctaerplot')
		else:
			fig = px.bar(df, x=col_x, y=col_y, template="plotly_white")
			print('um numerico outro categorio, grafico de barra')

	elif pd.api.types.is_numeric_dtype(df[col_y]):
		if pd.api.types.is_numeric_dtype(df[col_x]):
			fig = px.scatter(df, x=col_x, y=col_y, template="plotly_white")
			print('Tipos numericos, sctaerplot')
		else:
			fig = px.bar(df, x=col_y, y=col_x, template="plotly_white")
			print('um numerico outro categorio, grafico de barra')

	else:
		fig = px.bar(df, x=col_x, color=col_y, template="plotly_white")
		print('ambos numericos, mas diferentes tipos')

	grap = json.dumps(fig, cls= plotly.utils.PlotlyJSONEncoder)
	return jsonify(json.loads(grap))
 # devolve apenas o json do grafico






if __name__ == '__main__':
	app.run(debug=True)