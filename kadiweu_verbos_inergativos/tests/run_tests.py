import subprocess
import sys
from pathlib import Path

cases = Path("tests/cases.txt")
total = 0
failed = 0

for line in cases.read_text(encoding="utf-8").splitlines():

    line = line.strip()

    if not line or line.startswith("#"):
        continue

    fst, mode, inp, expected = line.split()

    cmd = ["flookup"]

    if mode == "down":
        cmd.append("-i")
    elif mode != "up":
        raise ValueError(f"Direção inválida: {mode}")

    cmd.append(fst)

    result = subprocess.run(
        cmd,
        input=inp + "\n",
        capture_output=True,
        text=True,
        check=True
    )

    outputs = {
        row.split("\t", 1)[1].strip()
        for row in result.stdout.splitlines()
        if "\t" in row
    }

    expected_outputs = set(expected.split("|"))
    total += 1

    if outputs == expected_outputs:
        print(f"OK: {fst} | {mode} | {inp} -> {expected}")

    else:
        failed += 1
        print(f"FALHA: {fst} | {mode} | {inp}")
        print(f"  Obtido:   {sorted(outputs)}")
        print(f"  Esperado: {sorted(expected_outputs)}")

print("\nResumo:")
print(f"Total: {total}")
print(f"Testes aprovados: {total - failed}")
print(f"Falhas: {failed}")

sys.exit(1 if failed else 0)
