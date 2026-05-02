from pathlib import Path
import pandas as pd


def get_project_root() -> Path:
    return Path(__file__).resolve().parents[1]


def load_processed_data() -> pd.DataFrame:
    project_root = get_project_root()
    path = project_root / "data" / "processed" / "trainings_2026_clean.csv"
    if not path.exists():
        raise FileNotFoundError(f"Arquivo processado não encontrado: {path}")
    df = pd.read_csv(path)
    return df


def basic_overview(df: pd.DataFrame) -> None:
    print("===== Visão geral =====")
    print(f"Número de treinos: {len(df)}")

    # Garantir que a coluna date é tratada como data
    df["date"] = pd.to_datetime(df["date"])

    print(f"Primeiro treino: {df['date'].min().date()}")
    print(f"Último treino:   {df['date'].max().date()}")

    print("\n===== Estatísticas de distância (km) =====")
    print(df["distance_km"].describe())

    print("\n===== Estatísticas de duração (min) =====")
    print(df["duration_min"].describe())

    if "avg_hr_bpm" in df.columns:
        print("\n===== Estatísticas de FC média (bpm) =====")
        print(df["avg_hr_bpm"].describe())

    if "max_hr_bpm" in df.columns:
        print("\n===== Estatísticas de FC máxima (bpm) =====")
        print(df["max_hr_bpm"].describe())

    if "cadence_spm" in df.columns:
        print("\n===== Estatísticas de cadência (spm) =====")
        print(df["cadence_spm"].describe())

    if "workout_type" in df.columns:
        print("\n===== Tipos de treino =====")
        print(df["workout_type"].value_counts())


def main():
    df = load_processed_data()
    basic_overview(df)


if __name__ == "__main__":
    main()