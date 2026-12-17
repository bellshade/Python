"""Support Vector Machine (SVM) linear sederhana.

SVM mencari garis pemisah (hyperplane) dengan margin terbesar
di antara dua kelas. Implementasi ini melatih SVM linear dengan
gradient descent pada hinge loss, hanya memakai pustaka standar
Python, untuk tujuan pembelajaran.

Referensi: https://en.wikipedia.org/wiki/Support_vector_machine
"""


def latih_svm(
    data: list[list[float]],
    label: list[int],
    laju_belajar: float = 0.01,
    lambda_reg: float = 0.01,
    iterasi: int = 1000,
) -> tuple[list[float], float]:
    """
    Latih SVM linear untuk dua kelas berlabel -1 dan 1.

    Mengembalikan (bobot, bias). Contoh:
    >>> data = [[2.0, 2.0], [3.0, 3.0], [-2.0, -2.0], [-3.0, -3.0]]
    >>> label = [1, 1, -1, -1]
    >>> bobot, bias = latih_svm(data, label)
    >>> [prediksi_svm(titik, bobot, bias) for titik in data]
    [1, 1, -1, -1]
    """
    if not data or len(data) != len(label):
        raise ValueError("data dan label harus sama panjang dan tidak kosong")
    if any(nilai not in (-1, 1) for nilai in label):
        raise ValueError("label harus -1 atau 1")

    dimensi = len(data[0])
    bobot = [0.0] * dimensi
    bias = 0.0

    for _ in range(iterasi):
        for titik, target in zip(data, label):
            margin = target * (
                sum(w * x for w, x in zip(bobot, titik)) + bias
            )
            if margin >= 1:
                # Sudah di luar margin: hanya regularisasi.
                bobot = [
                    w - laju_belajar * 2 * lambda_reg * w for w in bobot
                ]
            else:
                bobot = [
                    w
                    + laju_belajar * (target * x - 2 * lambda_reg * w)
                    for w, x in zip(bobot, titik)
                ]
                bias += laju_belajar * target

    return bobot, bias


def prediksi_svm(
    titik: list[float], bobot: list[float], bias: float
) -> int:
    """
    Prediksi kelas satu titik: 1 bila di sisi positif garis, -1 bila tidak.

    >>> prediksi_svm([5.0, 5.0], [1.0, 1.0], 0.0)
    1
    >>> prediksi_svm([-5.0, -5.0], [1.0, 1.0], 0.0)
    -1
    """
    skor = sum(w * x for w, x in zip(bobot, titik)) + bias
    return 1 if skor >= 0 else -1


if __name__ == "__main__":
    import doctest

    doctest.testmod()
