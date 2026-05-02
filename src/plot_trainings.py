from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


def get_project_root() -> Path:
    """
    Retorna o diretório raiz do projeto.
    Assumimos que este arquivo está em base-aerobica/src/plot_trainings.py
    """
    return Path(__file__).resolve().parents[1]


def load_processed_data() -> pd.DataFrame:
    """
    Lê o arquivo CSV processado de treinos e retorna um DataFrame do pandas.
    """
    project_root = get_project_root()
    path = project_root / "data" / "processed" / "trainings_2026_clean.csv"

    if not path.exists():
        raise FileNotFoundError(f"Arquivo processado não encontrado: {path}")

    df = pd.read_csv(path)

    # Garante que a coluna de data está como datetime
    df["date"] = pd.to_datetime(df["date"])

    return df


def ensure_output_dir() -> Path:
    """
    Garante que o diretório de saída para as figuras exista.
    Retorna o caminho do diretório.
    """
    project_root = get_project_root()
    figures_dir = project_root / "reports" / "figures"
    figures_dir.mkdir(parents=True, exist_ok=True)
    return figures_dir


def plot_distance_over_time(df: pd.DataFrame, output_dir: Path) -> None:
    """
    Gera um gráfico de distância (km) ao longo do tempo
    e salva como PNG.
    """
    plt.figure(figsize=(10, 5))
    plt.plot(df["date"], df["distance_km"], marker="o", linestyle="-")
    plt.title("Distância por treino ao longo do tempo")
    plt.xlabel("Data")
    plt.ylabel("Distância (km)")
    plt.grid(True)

    output_path = output_dir / "distance_over_time.png"
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"Figura salva em: {output_path}")


def plot_duration_over_time(df: pd.DataFrame, output_dir: Path) -> None:
    """
    Gera um gráfico de duração (min) ao longo do tempo
    e salva como PNG.
    """
    plt.figure(figsize=(10, 5))
    plt.plot(df["date"], df["duration_min"], marker="o", linestyle="-", color="orange")
    plt.title("Duração por treino ao longo do tempo")
    plt.xlabel("Data")
    plt.ylabel("Duração (min)")
    plt.grid(True)

    output_path = output_dir / "duration_over_time.png"
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"Figura salva em: {output_path}")


def plot_avg_hr_by_workout_type(df: pd.DataFrame, output_dir: Path) -> None:
    """
    Gera um boxplot da frequência cardíaca média (bpm)
    por tipo de treino (corrida vs caminhada) e salva como PNG.
    """
    # Filtra apenas linhas com avg_hr_bpm não nulo, por segurança
    df_plot = df.dropna(subset=["avg_hr_bpm", "workout_type"])

    plt.figure(figsize=(6, 5))
    df_plot.boxplot(column="avg_hr_bpm", by="workout_type")
    plt.title("Frequência cardíaca média por tipo de treino")
    plt.suptitle("")  # remove o título extra padrão do pandas
    plt.xlabel("Tipo de treino")
    plt.ylabel("FC média (bpm)")
    plt.grid(True, axis="y", linestyle="--", alpha=0.5)

    output_path = output_dir / "avg_hr_by_workout_type.png"
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"Figura salva em: {output_path}")


def main():
    print("Carregando dados processados...")
    df = load_processed_data()

    print("Garantindo diretório de saída para figuras...")
    output_dir = ensure_output_dir()

    print("Gerando gráfico de distância ao longo do tempo...")
    plot_distance_over_time(df, output_dir)

    print("Gerando gráfico de duração ao longo do tempo...")
    plot_duration_over_time(df, output_dir)

    print("Gerando gráfico de FC média por tipo de treino...")
    plot_avg_hr_by_workout_type(df, output_dir)

    print("Geração de figuras concluída.")


if __name__ == "__main__":
    main()