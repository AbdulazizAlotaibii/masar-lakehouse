import os
import sys
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def run(cmd, cwd=ROOT):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT / "src")
    env["MASAR_HOME"] = str(ROOT)
    print("RUN:", " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=cwd, env=env, check=True)

def module(name):
    run([sys.executable, "-m", name])

def main():
    if not (ROOT / "lakehouse/bronze/trips/_delta_log").exists():
        module("masar.ingest.land_bronze")
    else:
        print("Bronze already exists; skipping landing")

    module("masar.register")

    run(["dbt", "run"], ROOT / "dbt/masar")
    run(["dbt", "test"], ROOT / "dbt/masar")

    module("masar.quality.gate")
    module("masar.delta.enforce_silver")
    module("masar.delta.break_it")
    module("masar.delta.evolve_demo")
    module("masar.transform.build_gold")
    module("masar.serve.training_join")

    print("PIPELINE COMPLETED SUCCESSFULLY")

if __name__ == "__main__":
    main()
