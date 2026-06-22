from validator import validate_vcf


def test_validate_vcf():
    result = validate_vcf("sample.vcf")

    assert result.variants == 4
    assert result.missing_qual == 2
    assert result.version == "VCFv4.2"