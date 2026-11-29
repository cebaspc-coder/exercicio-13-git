import argparse
import platform
import subprocess
import time


def testar_host(host, count):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    recebidos = 0
    tempos = []

    print(f"Iniciando monitoramento de {host} ({count} pacotes)...\n")

    for _ in range(count):
        inicio = time.time()
        resultado = subprocess.run(
            ["ping", param, "1", host],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        fim = time.time()

        if resultado.returncode == 0:
            recebidos += 1
            tempos.append((fim - inicio) * 1000)

    perda = ((count - recebidos) / count) * 100
    media = sum(tempos) / len(tempos) if tempos else 0.0

    status = "OK" if recebidos > 0 else "FALHA"
    print(
        f"[{status}] Host: {host} | Enviados: {count} | Recebidos: {recebidos} | Perda: {perda:.0f}% | Latência média: {media:.1f} ms"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Monitor de Conectividade e Latência de Rede"
    )
    parser.add_argument("--host", required=True, help="Endereço IP ou domínio")
    parser.add_argument("--count", type=int, default=4, help="Quantidade de pacotes")
    args = parser.parse_args()

    testar_host(args.host, args.count)
