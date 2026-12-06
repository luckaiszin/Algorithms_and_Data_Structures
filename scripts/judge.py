"""Julga as soluções dos exercícios e sincroniza as caixas de status do exercicios/README.md.

Convenções (uma pasta por exercício):
  exercicios/<NN>_<nome>/enunciado.md
  exercicios/<NN>_<nome>/regras.json          linguagens, padrões proibidos/obrigatórios, tempo limite
  exercicios/<NN>_<nome>/solucao.<c|cpp|py>   a sua solução
  exercicios/<NN>_<nome>/tests/<k>.in e <k>.out

Além de comparar a saída, o juiz:
  - recusa linguagens fora das permitidas;
  - procura padrões proibidos (ex.: laços no exercício de recursão) e obrigatórios
    (ex.: realloc no vetor dinâmico), ignorando comentários e strings;
  - em C/C++, roda de novo todos os testes com AddressSanitizer e UBSan, quando o
    compilador suporta (Linux/macOS e o CI), para pegar vazamento de memória,
    acesso fora dos limites e comportamento indefinido.

Uso:
  python scripts/judge.py            julga tudo
  python scripts/judge.py 03         julga só os exercícios cujo nome contém "03"

Uma linha da tabela fica [x] só quando a solução existe e passa em tudo.
Sai com código 1 se alguma solução existente falhar.
"""

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXERCISES = ROOT / "exercicios"
README = EXERCISES / "README.md"
ROW = re.compile(r"^\| \[( |x)\] \| (\d{2}) \|")
EXE = ".exe" if os.name == "nt" else ""
SANITIZE_FLAGS = ["-fsanitize=address,undefined", "-fno-omit-frame-pointer", "-g", "-O1"]
SANITIZE_ENV = {
    "ASAN_OPTIONS": "detect_leaks=1:halt_on_error=1",
    "UBSAN_OPTIONS": "halt_on_error=1:print_stacktrace=1",
}
SANITIZE_SLOWDOWN = 5  # o tempo limite é multiplicado por isto na passada com sanitizers


# ------------------------------------------------------------------ análise estática
def strip_code(code: str, ext: str) -> str:
    """Remove comentários e literais de string/char, para as regras não pegarem texto."""
    if ext == ".py":
        pattern = r'("""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|#[^\n]*)'
    else:
        pattern = r'("(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|//[^\n]*|/\*[\s\S]*?\*/)'
    return re.sub(pattern, lambda m: "\n" * m.group(0).count("\n") or " ", code)


def check_rules(src: Path, rules: dict) -> list[str]:
    code = strip_code(src.read_text(encoding="utf-8"), src.suffix)
    problems = []
    for rule in rules.get("proibido", []):
        m = re.search(rule["padrao"], code)
        if m:
            line = code.count("\n", 0, m.start()) + 1
            problems.append(f"proibido na linha {line} ('{m.group(0).strip()}'): {rule['motivo']}")
    for rule in rules.get("obrigatorio", []):
        if not re.search(rule["padrao"], code):
            problems.append(f"falta: {rule['motivo']}")
    return problems


# ------------------------------------------------------------------ compilação e execução
_sanitizer_ok: dict[str, bool] = {}


def sanitizers_available(compiler: str) -> bool:
    if compiler not in _sanitizer_ok:
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "t.c"
            src.write_text("int main(void){return 0;}\n", encoding="utf-8")
            exe = Path(tmp) / f"t{EXE}"
            try:
                ok = subprocess.run([compiler, *SANITIZE_FLAGS, "-x", "c", str(src), "-o", str(exe)],
                                    capture_output=True).returncode == 0
                ok = ok and subprocess.run([str(exe)], capture_output=True).returncode == 0
            except (FileNotFoundError, OSError):
                ok = False
        _sanitizer_ok[compiler] = ok
    return _sanitizer_ok[compiler]


def compile_cmd(src: Path, exe: Path, sanitize: bool) -> list[str]:
    if src.suffix == ".c":
        base = ["gcc", "-std=c17", "-Wall"]
        tail = ["-lm"]
    else:
        base = ["g++", "-std=c++20", "-Wall"]
        tail = []
    opt = SANITIZE_FLAGS if sanitize else ["-O2"]
    return [*base, *opt, "-o", str(exe), str(src), *tail]


def build(src: Path, workdir: Path, sanitize: bool) -> list[str]:
    if src.suffix == ".py":
        return [sys.executable, str(src)]
    exe = workdir / (("san" if sanitize else "sol") + EXE)
    run = subprocess.run(compile_cmd(src, exe, sanitize), capture_output=True, text=True)
    if run.returncode != 0:
        raise RuntimeError(run.stderr.strip()[:2000])
    return [str(exe)]


def same(expected: str, actual: str) -> bool:
    return expected.split() == actual.split()


def run_tests(cmd: list[str], cases: list[Path], time_limit: float, env: dict | None) -> tuple[bool, str]:
    for case in cases:
        expected = case.with_suffix(".out").read_text(encoding="utf-8")
        try:
            run = subprocess.run(cmd, input=case.read_text(encoding="utf-8"), capture_output=True,
                                 text=True, timeout=time_limit, env=env)
        except subprocess.TimeoutExpired:
            return False, f"teste {case.stem}: tempo limite excedido ({time_limit:g} s)"
        if run.returncode != 0:
            err = "\n    ".join(run.stderr.strip().splitlines()[:8])
            return False, f"teste {case.stem}: erro de execução (código {run.returncode})\n    {err}"
        if not same(expected, run.stdout):
            exp, got = expected.split(), run.stdout.split()
            i = next((j for j, (x, y) in enumerate(zip(exp, got)) if x != y), min(len(exp), len(got)))
            return False, (f"teste {case.stem}: resposta errada no token {i + 1}\n"
                           f"    esperado: {exp[i:i + 6]}\n    obtido:   {got[i:i + 6]}")
    return True, ""


# ------------------------------------------------------------------ julgamento
def judge(folder: Path, src: Path) -> tuple[bool, str]:
    rules = json.loads((folder / "regras.json").read_text(encoding="utf-8"))
    lang = src.suffix.lstrip(".")
    if lang not in rules["linguagens"]:
        return False, f"linguagem '{lang}' não permitida (use: {', '.join(rules['linguagens'])})"

    problems = check_rules(src, rules)
    if problems:
        return False, "regras violadas:\n    " + "\n    ".join(problems)

    tests = folder / "tests"
    cases = sorted(tests.glob("*.in"), key=lambda p: (len(p.stem), p.stem)) if tests.is_dir() else []
    if not cases:
        return False, "sem testes"
    time_limit = float(rules.get("tempo_limite", 2))

    with tempfile.TemporaryDirectory() as tmp:
        try:
            cmd = build(src, Path(tmp), sanitize=False)
        except RuntimeError as e:
            return False, f"erro de compilação:\n    {e}"
        except FileNotFoundError:
            compiler = "gcc" if src.suffix == ".c" else "g++"
            return False, f"compilador não encontrado: instale o {compiler} e coloque no PATH"
        ok, msg = run_tests(cmd, cases, time_limit, None)
        if not ok:
            return False, msg
        notes = [f"{len(cases)} teste(s) ok"]

        if src.suffix in (".c", ".cpp"):
            compiler = "gcc" if src.suffix == ".c" else "g++"
            if sanitizers_available(compiler):
                try:
                    san = build(src, Path(tmp), sanitize=True)
                except RuntimeError as e:
                    return False, f"erro de compilação com sanitizers:\n    {e}"
                env = {**os.environ, **SANITIZE_ENV}
                ok, msg = run_tests(san, cases, time_limit * SANITIZE_SLOWDOWN, env)
                if not ok:
                    return False, "erro de memória ou comportamento indefinido (ASan/UBSan):\n    " + msg
                notes.append("memória ok (ASan/UBSan)")
            else:
                notes.append("checagem de memória pulada: compilador sem ASan aqui (roda no CI)")
    return True, "; ".join(notes)


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    folders = [f for f in sorted(EXERCISES.glob("[0-9][0-9]_*")) if f.is_dir() and only in f.name]
    if not folders:
        print(f"nenhum exercício corresponde a '{only}'")
        return 1

    status: dict[str, bool] = {}
    failed = False
    for folder in folders:
        number = folder.name[:2]
        sources = sorted(folder.glob("solucao.*"))
        if not sources:
            print(f"---- {folder.name}: sem solução ainda")
            status[number] = False
            continue
        passed_all = True
        for src in sources:
            ok, msg = judge(folder, src)
            print(f"{'PASS' if ok else 'FAIL'} {src.relative_to(ROOT).as_posix()}: {msg}")
            passed_all &= ok
        status[number] = passed_all
        failed |= not passed_all

    text = README.read_text(encoding="utf-8")
    lines = text.split("\n")
    for i, line in enumerate(lines):
        m = ROW.match(line)
        if m and m.group(2) in status:
            lines[i] = f"| [{'x' if status[m.group(2)] else ' '}]" + line[len("| [ ]"):]
    new = "\n".join(lines)
    if new != text:
        README.write_text(new, encoding="utf-8", newline="")
        print("exercicios/README.md atualizado")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
