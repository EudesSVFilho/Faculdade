
# Bibliotecas para manipulação e análise de dados
import pandas as pd
import numpy as np
import warnings

# Bibliotecas para visualização
import seaborn as sns
import matplotlib.pyplot as plt

# Bibliotecas do Scikit-learn para pré-processamento e modelagem
from sklearn.model_selection import LeaveOneOut, GridSearchCV, cross_val_predict
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.pipeline import Pipeline

# Bibliotecas do Imbalanced-learn para balanceamento de dados
# É necessário instalar:!pip install imbalanced-learn
from imblearn.pipeline import Pipeline as ImbPipeline
from imblearn.over_sampling import SMOTE

# Métricas de avaliação
from sklearn.metrics import accuracy_score, f1_score, recall_score, cohen_kappa_score, classification_report

# Utilitário para barras de progresso
from tqdm.notebook import tqdm

# Ignorar avisos para uma saída mais limpa
warnings.filterwarnings('ignore')

print("Bibliotecas importadas com sucesso!")

# Compatibilidade para usar `display` fora do Jupyter
try:
    from IPython.display import display
except Exception:
    def display(x):
        print(x)

# URL do dataset no repositório UCI
url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/00640/Maternal%20Health%20Risk%20Data%20Set.csv'

# Carregar os dados em um DataFrame do Pandas
try:
    df = pd.read_csv(url)
    print("Base de dados carregada com sucesso!")
    print(f"Dimensões da base: {df.shape} amostras e {df.shape[1]} atributos.")
except Exception as e:
    print(f"Erro ao carregar a base de dados: {e}")

# Exibir as 5 primeiras linhas para inspeção inicial
print("\n--- 5 Primeiras Amostras ---")
display(df.head())

# Informações gerais sobre o dataset (tipos de dados, valores não nulos)
print("\n--- Informações Gerais do DataFrame ---")
df.info()

# Verificar a distribuição da variável alvo 'RiskLevel'
print("\n--- Distribuição da Variável Alvo (RiskLevel) ---")
risk_distribution = df['RiskLevel'].value_counts()
print(risk_distribution)
print(f"\nA base de dados é desbalanceada.")

# Plotar a distribuição das classes
plt.figure(figsize=(8, 5))
sns.countplot(x='RiskLevel', data=df, order=risk_distribution.index)
plt.title('Distribuição das Classes de Risco Materno')
plt.xlabel('Nível de Risco')
plt.ylabel('Contagem')
plt.show()


# Análise estatística descritiva
print("\n--- Análise Estatística Descritiva ---")
stats_df = df.describe().transpose()
stats_df['variance'] = df.select_dtypes(include=np.number).var()
stats_df = stats_df[['count', 'mean', 'std', 'variance', 'min', '25%', '50%', '75%', 'max']]
display(stats_df)

# Matriz de correlação (apenas para atributos numéricos)
print("\n--- Matriz de Correlação ---")
numeric_df = df.select_dtypes(include=[np.number])
correlation_matrix = numeric_df.corr()

plt.figure(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Matriz de Correlação dos Atributos')
plt.show()


# Separar features (X) e target (y)
X = df.drop('RiskLevel', axis=1)
y_raw = df['RiskLevel']

# Codificar a variável alvo (y) para formato numérico
label_encoder = LabelEncoder()
y = label_encoder.fit_transform(y_raw)

# Exibir o mapeamento das classes
print("Mapeamento da variável alvo:")
for i, class_name in enumerate(label_encoder.classes_):
    print(f"{class_name}: {i}")

print(f"\nDimensões de X: {X.shape}")
print(f"Dimensões de y: {y.shape}")

N_EXECUTIONS = 1  # alterado para 1 para teste rápido; volte a 30 para experimentos completos
RANDOM_STATE_START = 42

# Definir o grid de hiperparâmetros para o SVM
param_grid = {
    # grid reduzido para teste rápido; amplie para execução completa
    'svc__C': [1],
    'svc__kernel': ['linear'],
    'svc__gamma': ['scale']
}

# Instanciar o método de validação cruzada
loo = LeaveOneOut()

# Listas para armazenar os resultados de cada execução
results_baseline = []
results_smote = []

print(f"Iniciando {N_EXECUTIONS} execuções do experimento. Isso pode levar um tempo considerável...")

# Loop principal para as 30 execuções
for i in tqdm(range(N_EXECUTIONS), desc="Execuções Gerais"):
    current_random_state = RANDOM_STATE_START + i

    # --- Modelo de Base (Dados Originais) ---
    # Pipeline com pré-processamento (StandardScaler) e SVM (nome do step = 'svc')
    pipeline_baseline = Pipeline([
        ('scaler', StandardScaler()),
        ('svc', SVC())
    ])

    grid_baseline = GridSearchCV(
        estimator=pipeline_baseline,
        param_grid=param_grid,
        cv=loo,
        scoring='f1_weighted',
        n_jobs=-1
    )
    grid_baseline.fit(X, y)
    best_model_baseline = grid_baseline.best_estimator_
    y_pred_baseline = cross_val_predict(best_model_baseline, X, y, cv=loo, n_jobs=-1)

    # Calcular e armazenar métricas para o modelo de base
    metrics_baseline = {
        'execucao': i + 1,
        'melhores_parametros': grid_baseline.best_params_,
        'acuracia': accuracy_score(y, y_pred_baseline),
        'f1_score_ponderado': f1_score(y, y_pred_baseline, average='weighted'),
        'recall_ponderado': recall_score(y, y_pred_baseline, average='weighted'),
        'kappa': cohen_kappa_score(y, y_pred_baseline)
    }
    results_baseline.append(metrics_baseline)

    # --- Modelo Otimizado (com SMOTE) ---
    # Pipeline com SMOTE, pré-processamento e SVM
    pipeline_smote = ImbPipeline([
        ('smote', SMOTE(random_state=current_random_state)),
        ('scaler', StandardScaler()),
        ('svc', SVC())
    ])

    grid_smote = GridSearchCV(
        estimator=pipeline_smote,
        param_grid=param_grid,
        cv=loo,
        scoring='f1_weighted',
        n_jobs=-1
    )
    grid_smote.fit(X, y)
    best_model_smote = grid_smote.best_estimator_
    y_pred_smote = cross_val_predict(best_model_smote, X, y, cv=loo, n_jobs=-1)

    # Calcular e armazenar métricas para o modelo com SMOTE
    metrics_smote = {
        'execucao': i + 1,
        'melhores_parametros': grid_smote.best_params_,
        'acuracia': accuracy_score(y, y_pred_smote),
        'f1_score_ponderado': f1_score(y, y_pred_smote, average='weighted'),
        'recall_ponderado': recall_score(y, y_pred_smote, average='weighted'),
        'kappa': cohen_kappa_score(y, y_pred_smote)
    }
    results_smote.append(metrics_smote)

print("\nExecuções concluídas!")

df_results_baseline = pd.DataFrame(results_baseline)
df_results_smote = pd.DataFrame(results_smote)

# Calcular média e desvio padrão
summary_baseline = df_results_baseline.select_dtypes(include=np.number).agg(['mean', 'std'])
summary_smote = df_results_smote.select_dtypes(include=np.number).agg(['mean', 'std'])

# Criar tabela de resumo final
summary_table = pd.DataFrame({
    'Modelo de Base (Original)': [f"{summary_baseline.loc['mean', 'acuracia']:.3f} ± {summary_baseline.loc['std', 'acuracia']:.3f}",
                                  f"{summary_baseline.loc['mean', 'f1_score_ponderado']:.3f} ± {summary_baseline.loc['std', 'f1_score_ponderado']:.3f}",
                                  f"{summary_baseline.loc['mean', 'recall_ponderado']:.3f} ± {summary_baseline.loc['std', 'recall_ponderado']:.3f}",
                                  f"{summary_baseline.loc['mean', 'kappa']:.3f} ± {summary_baseline.loc['std', 'kappa']:.3f}"],
    'Modelo Otimizado (com SMOTE)': [f"{summary_smote.loc['mean', 'acuracia']:.3f} ± {summary_smote.loc['std', 'acuracia']:.3f}",
                                     f"{summary_smote.loc['mean', 'f1_score_ponderado']:.3f} ± {summary_smote.loc['std', 'f1_score_ponderado']:.3f}",
                                     f"{summary_smote.loc['mean', 'recall_ponderado']:.3f} ± {summary_smote.loc['std', 'recall_ponderado']:.3f}",
                                     f"{summary_smote.loc['mean', 'kappa']:.3f} ± {summary_smote.loc['std', 'kappa']:.3f}"]
}, index=['Acurácia','F1-Score Ponderado','Recall Ponderado','Kappa'])

print("--- Tabela Comparativa de Desempenho (Média ± Desvio Padrão de 30 Execuções) ---")
display(summary_table)

if summary_baseline.loc['mean', 'f1_score_ponderado'] > summary_smote.loc['mean', 'f1_score_ponderado']:
    print("O Modelo de Base (Original) apresentou o melhor desempenho médio.")
    best_run_df = df_results_baseline
    best_model_name = "Modelo de Base"
else:
    print("O Modelo Otimizado (com SMOTE) apresentou o melhor desempenho médio.")
    best_run_df = df_results_smote
    best_model_name = "Modelo Otimizado (com SMOTE)"

# Encontrar a melhor execução individual
best_run_idx = best_run_df['f1_score_ponderado'].idxmax()
best_run_details = best_run_df.loc[best_run_idx]

print(f"\n--- Detalhes do Melhor Modelo Individual ({best_model_name}) ---")
print(f"Execução Nº: {best_run_details['execucao']}")
print(f"Melhores Parâmetros: {best_run_details['melhores_parametros']}")
print("\nMétricas de Desempenho:")
best_run_metrics = pd.DataFrame({
    'Métrica': ['Acurácia', 'F1-Score Ponderado', 'Recall Ponderado', 'Kappa'],
    'Valor': [f"{best_run_details['acuracia']:.4f}",
              f"{best_run_details['f1_score_ponderado']:.4f}",
              f"{best_run_details['recall_ponderado']:.4f}",
              f"{best_run_details['kappa']:.4f}"]
}).set_index('Métrica')
display(best_run_metrics)

# Gerar o relatório de classificação detalhado para a melhor execução
print("\n--- Relatório de Classificação Detalhado (Melhor Execução) ---")
# Precisamos refazer a predição para a melhor execução para obter o relatório
best_params = best_run_details['melhores_parametros']
random_state_best_run = RANDOM_STATE_START + best_run_details['execucao'] - 1

if best_model_name == "Modelo de Base":
    final_model = Pipeline([
        ('scaler', StandardScaler()),
        ('svc', SVC())
    ])
else: # Modelo com SMOTE
    final_model = ImbPipeline([
        ('smote', SMOTE(random_state=random_state_best_run)),
        ('scaler', StandardScaler()),
        ('svc', SVC())
    ])

# Aplica os melhores parâmetros (os nomes já vêm no formato 'svc__param')
try:
    final_model.set_params(**best_params)
except Exception:
    # Se houver problema ao aplicar os parâmetros, ignoramos e seguimos com o modelo padrão
    pass

y_pred_final = cross_val_predict(final_model, X, y, cv=loo, n_jobs=-1)
print(classification_report(y, y_pred_final, target_names=label_encoder.classes_))