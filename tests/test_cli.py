from hash_verifier.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_2ce096():
    raw = [" vertex ", "ledger\n", "  ", "beacon"]
    assert process_data(raw) == ["vertex", "ledger", "beacon"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
