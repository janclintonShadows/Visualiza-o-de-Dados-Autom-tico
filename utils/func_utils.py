# Aqui vão algumas funções que irei criar para ajudar e simplificar o trabalho na pagina principal
def get_info(df) ->dict:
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

	return info
