# Base Aeróbica – Análise de Dados de Treinos

## Visão Geral

Este projeto tem como objetivo analisar a evolução da minha base aeróbica a partir dos dados dos meus treinos, utilizando Python e ferramentas de ciência de dados.  
Além de estudo técnico, o projeto também serve como portfólio, documentando o processo de coleta, tratamento e análise dos dados.

## Estrutura do Projeto

```text
base-aerobica/
├── data/
│   ├── raw/          # Dados brutos (treinos em CSV)
│   └── processed/    # Dados processados e padronizados para análise
├── docs/             # Documentação (diário de desenvolvimento, estrutura dos dados, etc.)
├── src/              # Scripts Python (processamento, análises, etc.)
├── notebooks/        # Notebooks Jupyter para exploração e visualizações (futuro)
├── README.md         # Este arquivo
├── requirements.txt  # Dependências do projeto
└── .gitignore        # Arquivos ignorados pelo Git
```

## Dados

- Arquivo bruto principal:
  - `data/raw/treinos_2026_raw.csv`
- Arquivo processado:
  - `data/processed/trainings_2026_clean.csv`

A documentação detalhada da estrutura dos dados (colunas, tipos, unidades e mapeamento PT → EN) está em:

- `docs/data_structure.md`

## Processamento dos Dados

O primeiro passo do projeto é padronizar os dados brutos de treino.

### Script de processamento

- Arquivo: `src/process_raw_trainings.py`
- Tarefas principais:
  - Ler `data/raw/treinos_2026_raw.csv`.
  - Padronizar a data para o formato ISO (`YYYY-MM-DD`).
  - Converter a duração do treino para minutos (`duration_min`).
  - Renomear as colunas para nomes em inglês (ex.: `distancia` → `distance_km`, `bpm_medio` → `avg_hr_bpm`).
  - Gerar `data/processed/trainings_2026_clean.csv`.

### Como executar

1. Clonar o repositório:

```bash
git clone <URL-DO-REPOSITORIO>
cd base-aerobica
```

2. Criar e ativar um ambiente virtual (opcional, mas recomendado):

```bash
python -m venv .venv
source .venv/bin/activate   # Linux
.venv\Scripts\activate      # Windows (PowerShell/cmd)
```

3. Instalar as dependências:

```bash
pip install -r requirements.txt
```

4. Executar o script de processamento:

```bash
python src/process_raw_trainings.py
```

O arquivo processado será criado em:

- `data/processed/trainings_2026_clean.csv`

## Diário de Desenvolvimento

Todas as decisões e etapas do projeto estão sendo registradas em:

- `docs/project_journal.md`

Esse arquivo documenta a evolução do projeto, mudanças de estrutura,

## Visualizações

O projeto gera algumas visualizações básicas dos treinos a partir do dataset processado.

### Script de gráficos

- Arquivo: `src/plot_trainings.py`
- Tarefas principais:
  - Ler `data/processed/trainings_2026_clean.csv`.
  - Gerar gráficos simples de evolução dos treinos e comparação entre tipos de treino.
  - Salvar as figuras em `reports/figures/`.

### Gráficos gerados

Atualmente, o script produz:

- `reports/figures/distance_over_time.png`  
  Gráfico de linha mostrando a distância de cada treino ao longo do tempo.

- `reports/figures/duration_over_time.png`  
  Gráfico de linha mostrando a duração de cada treino ao longo do tempo.

- `reports/figures/avg_hr_by_workout_type.png`  
  Boxplot comparando a frequência cardíaca média (`avg_hr_bpm`) entre os tipos de treino (`corrida` e `caminhada`).

### Como gerar as figuras

Após processar os dados:

```bash
python src/plot_trainings.py
```

As imagens serão salvas em:

- `reports/figures/`