from masar.quality.contract import load, validate


def run_gate():
    df = load("silver")
    results = validate(df)

    failed = []

    for name, result in results.items():
        print(
            f"{name}: passed={result['passed']} "
            f"bad_rows={result['bad_rows']}"
        )

        if not result["passed"] or result["bad_rows"] != 0:
            failed.append(name)

    if failed:
        raise RuntimeError(f"Quality Gate FAILED: {failed}")

    print("Quality Gate PASSED")


if __name__ == "__main__":
    run_gate()
