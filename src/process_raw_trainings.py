import os
from pathlib import Path

import pandas as pd # type: ignore


def get_project_root() -> Path:
    """
    Retorna o diretório raiz do projeto, assumindo que este arquivo
    está em base-aerobica/src/process_raw_trainings.py
    """
    return Path(__file__).resolve().parents[1]


def load_raw_data() -> pd.DataFrame:
    """
    Lê o arquivo CSV bruto de treinos e retorna um DataFrame do pandas.
    Considera que o separador é ';' (formato comum em PT-BR).
    """
    project_root = get_project_root()
    raw_path = project_root / "data" / "raw" / "treinos_2026_raw.csv"

    if not raw_path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {raw_path}")

    # Usa ';' como separador
    df = pd.read_csv(raw_path, sep=";")

    # Normaliza os nomes das colunas: tira espaços, BOM e deixa minúsculo
    df.columns = (
        df.columns
        .str.strip()               # remove espaços no início/fim
        .str.replace("\ufeff", "") # remove BOM se existir
        .str.lower()               # tudo minúsculo
    )

    return df


def convert_date_column(df: pd.DataFrame) -> pd.DataFrame:
    """
    Converte a coluna 'data' para string no formato ISO (YYYY-MM-DD),
    criando a coluna 'date'.

    Tenta detectar o formato automaticamente (ISO ou DD/MM/YYYY).
    """
    df["date"] = pd.to_datetime(
        df["data"],
        format="mixed",   # deixa o pandas inferir
        dayfirst=True     # se tiver DD/MM/YYYY ele entende corretamente
    ).dt.date

    df["date"] = df["date"].astype(str)
    return df


def duration_to_minutes(duration_str: str) -> float:
    """
    Converte uma duração no formato 'HH:MM:SS' para minutos (float),
    arredondando para 2 casas decimais.

    Exemplo:
        '00:27:22' -> 27.37
    """
    if pd.isna(duration_str):
        return None

    h, m, s = duration_str.split(":")
    h = int(h)
    m = int(m)
    s = int(s)

    total_minutes = h * 60 + m + s / 60.0
    # Arredonda para 2 casas decimais
    total_minutes = round(total_minutes, 2)

    return total_minutes


def convert_duration_column(df: pd.DataFrame) -> pd.DataFrame:
    """
    Converte a coluna 'duracao' (HH:MM:SS) para minutos (float),
    criando a nova coluna 'duration_min'.
    """
    df["duration_min"] = df["duracao"].apply(duration_to_minutes)
    return df


def rename_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Renomeia as colunas do DataFrame de português para inglês,
    seguindo o mapeamento definido na documentação.
    """
    column_mapping = {
        "distancia": "distance_km",
        "duracao": "duration_str",
        "velocidade_media": "avg_speed_kmh",
        "ritmo_medio": "avg_pace_str",
        "passos": "steps",
        "bpm_medio": "avg_hr_bpm",
        "cadencia": "cadence_spm",
        "comprimento_passo": "stride_cm",
        "bpm_maximo": "max_hr_bpm",
        "ritmo_maximo": "best_pace_str",
        "velocidade_maxima": "max_speed_kmh",
        "tipo": "workout_type",
    }

    # Renomeia colunas existentes (ignora as que não estão no mapping)
    df = df.rename(columns=column_mapping)

    return df


def build_final_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Define a ordem e o conjunto final de colunas do dataset processado.

    - Usa 'date' (ISO) e mantém 'duration_min' numérico.
    - Mantém também as versões de texto relevantes (ex.: avg_pace_str).
    """
    # Garante que os passos de conversão já foram feitos
    if "date" not in df.columns:
        raise ValueError("Coluna 'date' não encontrada. "
                         "Certifique-se de chamar convert_date_column antes.")
    if "duration_min" not in df.columns:
        raise ValueError("Coluna 'duration_min' não encontrada. "
                         "Certifique-se de chamar convert_duration_column antes.")

    # Colunas finais em ordem lógica
    final_columns = [
        "date",             # data ISO
        "distance_km",
        "duration_min",
        "avg_speed_kmh",
        "avg_pace_str",
        "steps",
        "avg_hr_bpm",
        "max_hr_bpm",
        "cadence_spm",
        "stride_cm",
        "best_pace_str",
        "max_speed_kmh",
        "workout_type",
    ]

    # Algumas colunas podem não existir (caso o CSV mude); selecionamos apenas as presentes
    existing_columns = [col for col in final_columns if col in df.columns]

    df_final = df[existing_columns].copy()

    return df_final


def save_processed_data(df: pd.DataFrame) -> None:
    """
    Salva o DataFrame processado em data/processed/trainings_2026_clean.csv.
    """
    project_root = get_project_root()
    processed_dir = project_root / "data" / "processed"
    processed_dir.mkdir(parents=True, exist_ok=True)

    output_path = processed_dir / "trainings_2026_clean.csv"

    df.to_csv(output_path, index=False)
    print(f"Arquivo processado salvo em: {output_path}")


def main():
    print("Carregando dados brutos...")
    df_raw = load_raw_data()

    print("\nColunas lidas do CSV:")
    print(df_raw.columns.tolist())

    print("Convertendo coluna de data para formato ISO (YYYY-MM-DD)...")
    df_raw = convert_date_column(df_raw)

    print("Convertendo coluna de duração para minutos (float)...")
    df_raw = convert_duration_column(df_raw)

    print("Renomeando colunas para inglês...")
    df_raw = rename_columns(df_raw)

    print("Montando DataFrame final...")
    df_final = build_final_columns(df_raw)

    print("Salvando dados processados...")
    save_processed_data(df_final)

    print("Processamento concluído.")


if __name__ == "__main__":
    main()