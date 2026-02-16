# Aqui vão algumas funções que irei criar para ajudar e simplificar o trabalho na pagina principal
import json

def get_info(df) ->dict:
	"""Retorna um dicionario contendo informações de EDA básicas
	@args:
		df: O dataframe

	@return:
		dict: Dicionario

	"""
	info = {}
	info['linhas'], info['colunas'] = df.shape
	info['nomes_colunas'] = list(df.columns)
	info['colunas_numericas'] = list(df.select_dtypes(include=['number']).columns)
	info['colunas_categoricas'] = list(df.select_dtypes(include=['object']).columns)
	info['missing'] = df.isnull().sum().sum()
	info['missing_pct'] = round(df.isnull().mean().mean() * 100, 2)
	info['nunique'] = df.nunique().to_dict()
	info['todas_colunas'] = list(df.columns)
	info['colunas_booleanas'] = list(df.select_dtypes(include=['bool']).columns)
	info['outros'] = list(df.select_dtypes(exclude=['number','object','bool']).columns)
	info['isna'] = df.isna().sum().to_dict()

	return info

def get_decribe_all_html(df):
	"""Retorna a a descrição das colunas do dataset, transposada
	@args:
		df: O dataframe

	@return:
		html
	"""
	return df.describe(include='all').transpose().to_html(classes='highlight responsive-table centered')
