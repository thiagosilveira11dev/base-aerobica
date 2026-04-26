# Estrutura Atual dos Dados de Treino

Atualmente, os dados dos treinos são registrados manualmente em um arquivo CSV após cada sessão de treino.

## Local do arquivo

- Pasta: `data/raw/`
- Nome do arquivo: `treinos_2026_raw.csv`

## Formato geral

- Delimitador: vírgula (`,`) ou ponto e vírgula (`;`) (conforme configuração usada na exportação/edição).
- Codificação: UTF-8 (recomendado).
- Uma linha por treino.

## Colunas existentes

Abaixo estão as colunas atualmente presentes no arquivo, com exemplos baseados em um treino real:

1. **`data`**
   - Exemplo: `04/01/2026`
   - Formato atual: `DD/MM/AAAA`
   - Descrição: Data em que o treino foi realizado.

2. **`distancia`**
   - Exemplo: `4.09`
   - Tipo: numérico (float)
   - Unidade: quilômetros (km)
   - Descrição: Distância total percorrida no treino.

3. **`duracao`**
   - Exemplo: `00:27:22`
   - Formato: `HH:MM:SS`
   - Descrição: Duração total do treino.

4. **`velocidade_media`**
   - Exemplo: `9.0`
   - Tipo: numérico (float)
   - Unidade: quilômetros por hora (km/h)
   - Descrição: Velocidade média do treino.

5. **`ritmo_medio`**
   - Exemplo: `6'41"`
   - Formato: `M'SS"` (minutos e segundos por quilômetro)
   - Descrição: Ritmo médio do treino (pace médio).

6. **`passos`**
   - Exemplo: `3950`
   - Tipo: numérico (inteiro)
   - Descrição: Número total de passos durante o treino.

7. **`bpm_medio`**
   - Exemplo: `154`
   - Tipo: numérico (inteiro)
   - Unidade: batimentos por minuto (bpm)
   - Descrição: Frequência cardíaca média no treino.

8. **`cadencia`**
   - Exemplo: `144`
   - Tipo: numérico (inteiro)
   - Unidade: passos por minuto (passos/min) ou passadas/min (a confirmar)
   - Descrição: Cadência média durante o treino.

9. **`comprimento_passo`**
   - Exemplo: `103`
   - Tipo: numérico (inteiro ou float)
   - Unidade: centímetros (provavelmente) — confirmar
   - Descrição: Comprimento médio da passada.

10. **`bpm_maximo`**
    - Exemplo: `173`
    - Tipo: numérico (inteiro)
    - Unidade: batimentos por minuto (bpm)
    - Descrição: Frequência cardíaca máxima registrada no treino.

11. **`ritmo_maximo`**
    - Exemplo: `4'00"`
    - Formato: `M'SS"` (minutos e segundos por quilômetro)
    - Descrição: Melhor (menor) ritmo registrado no treino.

12. **`velocidade_maxima`**
    - Exemplo: `15.0`
    - Tipo: numérico (float)
    - Unidade: quilômetros por hora (km/h)
    - Descrição: Maior velocidade registrada no treino.

13. **`tipo`**
    - Exemplo: `corrida`
    - Tipo: texto
    - Descrição: Tipo de atividade (por exemplo: `corrida`, `caminhada`, etc.).

## Mapeamento futuro de nomes (PT → EN)

Os nomes abaixo representam uma sugestão de padronização para inglês, a ser aplicada em versões processadas dos dados:

- `data` → `date`
- `distancia` → `distance_km`
- `duracao` → `duration`
- `velocidade_media` → `avg_speed_kmh`
- `ritmo_medio` → `avg_pace_min_km`
- `passos` → `steps`
- `bpm_medio` → `avg_hr_bpm`
- `cadencia` → `cadence_spm`
- `comprimento_passo` → `stride_cm`
- `bpm_maximo` → `max_hr_bpm`
- `ritmo_maximo` → `best_pace_min_km`
- `velocidade_maxima` → `max_speed_kmh`
- `tipo` → `workout_type`

## Planejamento de padronização (dataset processado)

Para o conjunto de dados processado (por exemplo, `data/processed/trainings_2026_clean.csv`), foram definidas as seguintes padronizações:

- **Data (`data` → `date`)**
  - Formato atual: `DD/MM/AAAA` (ex.: `04/01/2026`).
  - Formato no dataset processado: `YYYY-MM-DD` (ISO), ex.: `2026-01-04`.

- **Duração (`duracao` → `duration_min`)**
  - Formato atual: `HH:MM:SS` (ex.: `00:27:22`).
  - Formato no dataset processado: minutos em formato numérico (float).
    - Exemplo: `00:27:22` → `27.37`.

- **Ritmo médio e máximo (`ritmo_medio`, `ritmo_maximo`)**
  - Formato atual: `M'SS"` (ex.: `6'41"`, `4'00"`).
  - Decisão: manter o mesmo formato no dataset processado, pois é o formato usualmente utilizado pela comunidade de corrida.

- **Cadência (`cadencia` → `cadence_spm`)**
  - Unidade: passos por minuto (**spm**).

- **Comprimento do passo (`comprimento_passo` → `stride_cm`)**
  - Unidade: centímetros (**cm**).

---

## Observações

- Esta estrutura representa o **formato bruto** dos dados em 2026.
- Formatos como `data` (`DD/MM/AAAA`) e `ritmo` (`M'SS"`) poderão ser convertidos posteriormente para formatos mais padronizados (por exemplo, ISO `AAAA-MM-DD` e segundos por quilômetro).
- Qualquer mudança importante (adição, remoção ou renomeação de colunas) deve ser:
  - Atualizada neste arquivo.
  - Registrada também em `docs/project_journal.md`.