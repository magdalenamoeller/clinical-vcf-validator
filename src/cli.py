import typer
from .validator import validate_vcf

def main(file: str = typer.Argument(...)):
    result = validate_vcf(file)

    print("\n🧬 Clinical VCF Validation Report")
    print("=" * 40)
    print(f"Version: {result.version}")
    print(f"Variants: {result.variants}")
    print(f"Missing QUAL: {result.missing_qual}")


if __name__ == "__main__":
    typer.run(main)