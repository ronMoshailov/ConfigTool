import subprocess
from pathlib import Path
import shutil

# ==========================
# שנה כאן את הנתיב לקובץ ה-class
# ==========================
CLASS_FILE = r"C:\Users\ron.MENORAH-RND\Desktop\test\TeilKnoten.class"

# ==========================

SCRIPT_DIR = Path(__file__).resolve().parent
CFR_JAR = SCRIPT_DIR / "cfr.jar"


def decompile_class(class_file):
    class_path = Path(class_file).resolve()

    if not class_path.exists():
        raise FileNotFoundError(f"File not found:\n{class_path}")

    if class_path.suffix.lower() != ".class":
        raise ValueError("The file must be a .class file")

    if not CFR_JAR.exists():
        raise FileNotFoundError(
            f"Cannot find cfr.jar\nExpected location:\n{CFR_JAR}"
        )

    if shutil.which("java") is None:
        raise RuntimeError(
            "Java is not installed or not in PATH."
        )

    output_dir = class_path.parent

    cmd = [
        "java",
        "-jar",
        str(CFR_JAR),
        str(class_path),
        "--outputdir",
        str(output_dir)
    ]

    print("Running:")
    print(" ".join(cmd))
    print()

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True
    )

    print("===== STDOUT =====")
    print(result.stdout)

    print("===== STDERR =====")
    print(result.stderr)

    if result.returncode != 0:
        raise RuntimeError("CFR failed.")

    print("\nDone!")

    java_file = output_dir / (class_path.stem + ".java")

    if java_file.exists():
        print(f"Java file created:\n{java_file}")
    else:
        print("CFR finished, but the java file was not found.")
        print("Check the output above.")


if __name__ == "__main__":
    decompile_class(CLASS_FILE)