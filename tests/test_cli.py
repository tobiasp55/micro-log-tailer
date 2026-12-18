from log_tailer.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_f698d7():
    raw = [" charlie ", "prism\n", "  ", "delta"]
    assert process_data(raw) == ["charlie", "prism", "delta"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
