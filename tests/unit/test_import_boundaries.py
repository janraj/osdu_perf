import subprocess
import sys
import textwrap


def run_import_probe(source):
    result = subprocess.run(
        [sys.executable, "-c", textwrap.dedent(source)],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr


def test_azure_cli_startup_does_not_initialize_locust():
    run_import_probe(
        """
        import sys
        import warnings

        from gevent.monkey import MonkeyPatchWarning

        warnings.simplefilter("error", MonkeyPatchWarning)

        from osdu_perf.cli.main import main

        assert "locust" not in sys.modules
        assert "urllib3.util.ssl_" not in sys.modules

        from osdu_perf.operations.azure_test_operation import AzureLoadTestRunner

        assert AzureLoadTestRunner is not None
        assert "locust" not in sys.modules
        """
    )


def test_performance_user_public_export_initializes_locust_safely():
    run_import_probe(
        """
        import sys
        import warnings

        from gevent.monkey import MonkeyPatchWarning

        warnings.simplefilter("error", MonkeyPatchWarning)

        import osdu_perf

        assert "locust" not in sys.modules
        assert "urllib3.util.ssl_" not in sys.modules

        performance_user = osdu_perf.PerformanceUser

        assert performance_user is osdu_perf.PerformanceUser
        assert "locust" in sys.modules
        """
    )