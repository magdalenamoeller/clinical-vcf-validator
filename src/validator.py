from dataclasses import dataclass


@dataclass
class VCFReport:
    version: str | None
    variants: int
    missing_qual: int


def validate_vcf(path: str) -> VCFReport:
    version = None
    variants = 0
    missing_qual = 0

    with open(path, "r") as f:
        for line in f:
            line = line.strip()

            if line.startswith("##fileformat="):
                version = line.replace("##fileformat=", "")

            if line.startswith("#"):
                continue

            if not line:
                continue

            fields = line.split()

            variants += 1

            # QUAL ist 6. Spalte (Index 5)
            if len(fields) > 5 and fields[5] == ".":
                missing_qual += 1

    return VCFReport(
        version=version,
        variants=variants,
        missing_qual=missing_qual,
    )