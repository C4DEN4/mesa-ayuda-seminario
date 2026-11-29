"""Introduce tres errores en una copia Git temporal y acredita su detección y restauración."""

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from defusedxml import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def sha256(path):
    """Devuelve el hash del archivo sin mostrar su contenido."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(args, cwd):
    """Ejecuta una lista explícita de argumentos, sin shell."""
    return subprocess.run(  # noqa: S603 - argumentos internos; sin entrada remota ni shell.
        args, cwd=cwd, text=True, encoding="utf-8", errors="replace", capture_output=True
    )


def main():
    """Crea snapshot, ejecuta cada mutante, restaura con Git y compara hashes."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "docs/semana7_pruebas/evidencias")
    args = parser.parse_args()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    temporary_root = ROOT.parent / "tmp"
    temporary_root.mkdir(exist_ok=True)
    snapshot = Path(tempfile.mkdtemp(prefix="s7-mutaciones-", dir=temporary_root)).resolve()
    if not snapshot.is_relative_to(temporary_root.resolve()):
        raise RuntimeError("El snapshot debe permanecer dentro del directorio temporal autorizado")
    git = shutil.which("git")
    if git is None:
        raise RuntimeError("Se requiere Git para acreditar la restauración")

    for folder in ("mesa_ayuda", "tests"):
        shutil.copytree(
            ROOT / folder, snapshot / folder,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
        )
    shutil.copy2(ROOT / "pyproject.toml", snapshot / "pyproject.toml")
    shutil.copy2(ROOT / ".gitattributes", snapshot / ".gitattributes")
    (snapshot / ".gitignore").write_text("__pycache__/\n.pytest_cache/\n*.pyc\n", encoding="utf-8")
    for command in (
        [git, "init", "--quiet"],
        [git, "add", "mesa_ayuda", "tests", "pyproject.toml", ".gitignore", ".gitattributes"],
        [git, "-c", "user.name=Verificador S7", "-c", "user.email=s7@example.invalid",
         "commit", "--quiet", "-m", "snapshot temporal de pruebas S7"],
    ):
        result = run(command, snapshot)
        if result.returncode:
            raise RuntimeError(result.stderr or result.stdout)

    mutations = [
        ("M-01", "mesa_ayuda/domain.py", "if not minimo <= len(valor) <= maximo:",
         "if not minimo < len(valor) <= maximo:", "Excluir indebidamente el límite mínimo"),
        ("M-02", "mesa_ayuda/domain.py",
         "if not isinstance(prioridad, str) or prioridad not in PRIORIDADES:",
         "if not isinstance(prioridad, str):", "Aceptar prioridades de texto fuera del catálogo"),
        ("M-03", "mesa_ayuda/service.py", 'if actor["role"] not in roles:',
         "if False:", "Omitir la comprobación de permisos y permitir cualquier rol"),
    ]
    protected = {name: sha256(ROOT / name) for _, name, *_ in mutations}
    baseline = run([sys.executable, "-m", "pytest", "tests/semana7", "-q"], snapshot)
    (output / "02_mutaciones_base.txt").write_text(
        baseline.stdout + baseline.stderr, encoding="utf-8"
    )
    if baseline.returncode:
        raise RuntimeError("La suite base debe aprobar antes de introducir errores")
    reports = []
    for mutation_id, name, original, replacement, description in mutations:
        path = snapshot / name
        before_bytes = path.read_bytes()
        before = sha256(path)
        source = before_bytes.decode("utf-8")
        if source.count(original) != 1:
            raise RuntimeError(f"La mutación {mutation_id} debe tener un único objetivo")
        line = source[:source.index(original)].count("\n") + 1
        xml_path = output / f"{mutation_id}_resultado.xml"
        try:
            path.write_text(
                source.replace(original, replacement, 1), encoding="utf-8", newline="\n"
            )
            # Evita reutilizar bytecode cuando una edición conserva tamaño y segundo de mtime.
            for cache_file in (snapshot / "mesa_ayuda").glob("__pycache__/*.pyc"):
                cache_file.unlink()
            result = run(
                [sys.executable, "-m", "pytest", "tests/semana7", "-q", "--tb=short",
                 f"--junitxml={xml_path}"], snapshot,
            )
            log = (
                f"{mutation_id}: {description}\nArchivo: {name}:{line}\n"
                f"Original: {original}\nMutación: {replacement}\n"
                f"Comando: python -m pytest tests/semana7 -q --tb=short --junitxml=...\n"
                + result.stdout + result.stderr
            )
            (output / f"{mutation_id}_fallo.txt").write_text(log, encoding="utf-8")
            failed = [
                case.attrib["name"] for case in ET.parse(xml_path).iter("testcase")
                if case.find("failure") is not None
            ]
            if result.returncode != 1 or not failed:
                raise RuntimeError(f"{mutation_id} no fue detectada por pruebas fallidas")
        finally:
            restored = run([git, "restore", "--source=HEAD", "--", name], snapshot)
            if restored.returncode:
                path.write_bytes(before_bytes)
                raise RuntimeError(
                    "Falló git restore en el snapshot; archivo recuperado por seguridad"
                )
        after = sha256(path)
        if before != after:
            raise RuntimeError("La restauración no conservó el hash original")
        reports.append({
            "id": mutation_id, "descripcion": description, "archivo": name, "linea": line,
            "original": original, "mutacion": replacement, "pruebas_fallidas": failed,
            "cantidad_fallidas": len(failed), "pytest_exit_code": result.returncode,
            "restauracion": f"git restore --source=HEAD -- {name}",
            "sha256_antes": before, "sha256_despues": after, "restaurado": before == after,
        })

    final = run([sys.executable, "-m", "pytest", "tests/semana7", "-q"], snapshot)
    (output / "03_mutaciones_restaurado.txt").write_text(
        final.stdout + final.stderr, encoding="utf-8"
    )
    clean = run([git, "status", "--porcelain"], snapshot)
    original_unchanged = all(sha256(ROOT / name) == value for name, value in protected.items())
    report = {
        "ejecutado_utc": datetime.now(timezone.utc).isoformat(),
        "alcance": "Tres errores deliberados y aislados, uno a la vez; no son fallos de producción",
        "entorno": "Snapshot Git temporal con código y tests; sin instance ni credenciales locales",
        "mutaciones": reports, "mutaciones_detectadas": len(reports),
        "suite_restaurada_exit_code": final.returncode,
        "snapshot_limpio": clean.returncode == 0 and not clean.stdout.strip(),
        "produccion_sin_cambios": original_unchanged,
    }
    (output / "mutaciones.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    if final.returncode or not report["snapshot_limpio"] or not original_unchanged:
        raise RuntimeError("No se acreditó la restauración completa")
    print(json.dumps({key: value for key, value in report.items() if key != "mutaciones"},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
