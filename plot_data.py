import pandas as pd
import matplotlib.pyplot as plt


def main():
    # Citirea datelor din fisierul CSV (rezulta un DataFrame cu 169 randuri si 4 coloane)
    df = pd.read_csv("data.csv")

    # Parametrii studentului: David (X = 5), Boicea (Y = 6)
    X = 5
    Y = 6

    # 1. Grafic pentru TOATE valorile (Durata, Puls, MaxPuls, Calorii)
    cols_all = ["Durata", "Puls", "MaxPuls", "Calorii"]
    df[cols_all].plot(kind="line")
    plt.title("1. Toate valorile (Durata, Puls, MaxPuls, Calorii)")
    plt.xlabel("Index inregistrare")
    plt.ylabel("Valoare")
    plt.grid(True)
    plt.legend()

    # 2. Grafic pentru PRIMELE X (5) valori (Durata, Puls, Calorii)
    cols_first_x = ["Durata", "Puls", "Calorii"]
    df[cols_first_x].head(X).plot(kind="line", marker="o")
    plt.title(f"2. Primele X={X} valori (Durata, Puls, Calorii)")
    plt.xlabel("Index inregistrare")
    plt.ylabel("Valoare")
    plt.grid(True)
    plt.legend()

    # 3. Grafic pentru ULTIMELE Y (6) valori (Durata si Puls)
    # X = 5 => X % 6 == 5 => culori: verde, albastru | marker: diamant ('D')
    last_y = df[["Durata", "Puls"]].tail(Y)

    plt.figure()
    plt.plot(
        last_y.index,
        last_y["Durata"],
        color="green",
        marker="D",
        linestyle="-",
        label="Durata"
    )
    plt.plot(
        last_y.index,
        last_y["Puls"],
        color="blue",
        marker="D",
        linestyle="-",
        label="Puls"
    )
    plt.title(f"3. Ultimele Y={Y} valori (Durata & Puls) - X%6==5")
    plt.xlabel("Index inregistrare")
    plt.ylabel("Valoare")
    plt.grid(True)
    plt.legend()

    # Afisarea celor 3 grafice
    plt.show()


if __name__ == "__main__":
    main()