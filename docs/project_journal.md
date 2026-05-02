# Diário de Desenvolvimento – Projeto Base Aeróbica

## Visão Geral
Este diário registra as etapas de desenvolvimento do projeto de análise da minha base aeróbica.  
O objetivo é documentar decisões, mudanças de estrutura, aprendizados e marcos importantes ao longo do tempo.

---

## Linha do Tempo

### [2026-04-21] – Criação do projeto e da estrutura inicial

- Definição das tecnologias principais:
  - Python, Git, GitHub, arquivo CSV (inicialmente) e possível uso de SQLite no futuro.
- Criação do diretório raiz do projeto: `base-aerobica/`.
- Criação da estrutura inicial de pastas (detalhada no `README.md`):
  - `data/raw/` para dados brutos (.csv manual dos treinos).
  - `data/processed/` para dados tratados.
  - `docs/` para documentações do projeto.
  - `src/` para código-fonte.
  - `notebooks/` para análises exploratórias.
- Criação dos arquivos iniciais:
  - `README.md`
  - `docs/project_journal.md`
  - `docs/data_structure.md`
  - `requirements.txt` (ainda vazio)
- Decisão de usar nomes de arquivos e pastas em inglês, mantendo comentários e documentação em português do Brasil.


### [2026-04-22] – Documentação da estrutura do CSV bruto

- Criei o arquivo `docs/data_structure.md` descrevendo:
  - Local do arquivo `data/raw/treinos_2026_raw.csv`.
  - Todas as colunas existentes no CSV com exemplos e tipos.
- Defini um mapeamento inicial de nomes de colunas em português para nomes em inglês, que será aplicado em versões processadas dos dados.


### [2026-04-25] – Planejamento e implementação do primeiro script de processamento

- **Planejamento do script de processamento**
  - Definido que seria criado o script `src/process_raw_trainings.py`.
  - Objetivo do script:
    - Ler `data/raw/treinos_2026_raw.csv`.
    - Padronizar a data para o formato ISO (`YYYY-MM-DD`).
    - Converter a duração do treino para minutos em formato numérico.
    - Renomear as colunas para nomes em inglês.
    - Salvar o arquivo processado em `data/processed/trainings_2026_clean.csv`.

- **Leitura do CSV bruto**
  - Identificado que o arquivo `treinos_2026_raw.csv` utiliza ponto e vírgula (`;`) como separador.
  - Ajustei a função `load_raw_data()` para usar `sep=";"`.
  - Normalizei os nomes das colunas para minúsculas, removendo espaços e possíveis caracteres invisíveis (BOM).
  - Após esses ajustes, o DataFrame passou a reconhecer corretamente as colunas:
    - `data`, `distancia`, `duracao`, `velocidade_media`, `ritmo_medio`, `passos`, `bpm_medio`, `cadencia`, `comprimento_passo`, `bpm_maximo`, `ritmo_maximo`, `velocidade_maxima`, `tipo`.

- **Conversão de datas**
  - Ao rodar o script inicialmente, ocorreu erro na função `convert_date_column()` porque os valores da coluna `data` já estavam no formato ISO (`YYYY-MM-DD`), enquanto o código esperava `DD/MM/YYYY`.
  - Ajustei a função `convert_date_column()` para utilizar `pd.to_datetime()` com `format="mixed"` (permitindo interpretar datas em formato ISO e, no futuro, também `DD/MM/YYYY`).
  - Após o ajuste, a coluna `date` passou a ser gerada corretamente no formato ISO (`YYYY-MM-DD`).

- **Conversão da duração para minutos**
  - A função `duration_to_minutes()` foi implementada para converter a coluna `duracao` no formato `HH:MM:SS` para minutos.
  - Ajustei a função para arredondar o resultado para 2 casas decimais, deixando a coluna `duration_min` mais legível no dataset processado (ex.: `00:27:22` → `27.37`).

- **Renomeação de colunas e geração do dataset processado**
  - Implementei a função `rename_columns()` para mapear os nomes das colunas do português para o inglês (por exemplo, `distancia` → `distance_km`, `bpm_medio` → `avg_hr_bpm`, `ritmo_medio` → `avg_pace_str`, etc.).
  - Decidi não manter a coluna `date_pt` (com a data original), considerando que a coluna `date` em formato ISO é suficiente para o uso atual.
  - Implementei a função `build_final_columns()` para organizar as colunas na ordem lógica desejada.
  - Após rodar o script `src/process_raw_trainings.py` com todos os ajustes, o arquivo `data/processed/trainings_2026_clean.csv` foi gerado com sucesso, contendo:
    - Datas no formato ISO (`date`).
    - Duração em minutos numéricos (`duration_min`).
    - Colunas renomeadas para inglês e organizadas em uma estrutura mais limpa para análise.


### [2026-04-26] – Criação do repositório no GitHub e primeiro commit

- Criei o repositório público `base-aerobica` no GitHub com licença MIT.
- Configurei o repositório local para usar a branch principal `main` em vez de `master`.
- Realizei o primeiro commit com:
  - Estrutura inicial de pastas do projeto.
  - Arquivo `.gitignore` para ignorar arquivos temporários e de ambiente.
  - Script `src/process_raw_trainings.py` responsável pelo processamento dos dados brutos.
- Fiz o push do repositório local para o remoto na branch `main`.
- Configurei o acesso ao GitHub via HTTPS utilizando um Personal Access Token (PAT) para autenticar o comando `git push`.

### [2026-05-02] – Geração das primeiras visualizações dos treinos

- **Criação de script para gráficos**
  - Criei o arquivo `src/plot_trainings.py` para gerar visualizações a partir do dataset processado `data/processed/trainings_2026_clean.csv`.
  - Mantive o mesmo padrão de organização do `process_raw_trainings.py`:
    - Função `get_project_root()` para trabalhar com caminhos relativos.
    - Funções separadas por responsabilidade (carregar dados, garantir diretório de saída, gerar cada gráfico).
    - Docstrings em português explicando o objetivo de cada função.

- **Leitura dos dados e preparação**
  - Implementei a função `load_processed_data()` para ler o CSV processado e garantir que a coluna `date` seja interpretada como `datetime`.
  - Criei a função `ensure_output_dir()` para criar (se necessário) o diretório `reports/figures`, onde os arquivos de imagem são salvos.

- **Gráficos gerados**
  - `distance_over_time.png`:
    - Gráfico de linha mostrando a distância (`distance_km`) por treino ao longo do tempo.
  - `duration_over_time.png`:
    - Gráfico de linha mostrando a duração (`duration_min`) por treino ao longo do tempo.
  - `avg_hr_by_workout_type.png`:
    - Boxplot comparando a frequência cardíaca média (`avg_hr_bpm`) entre os tipos de treino (`corrida` e `caminhada`).

- **Execução**
  - Executei o script com `python src/plot_trainings.py`.
  - O script rodou sem erros e os arquivos de imagem foram gerados com sucesso em `reports/figures/`.