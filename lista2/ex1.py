arquivos = int(input("Quantidade de arquivos: "))
tamanho_mb = float(input("Tamanho médio (MB): "))

total_gb = (arquivos * tamanho_mb) / 1024

print("Espaço total (GB):", total_gb)