"""Test unittest integration."""

# pylint: disable=missing-docstring
import sys
import unittest

from flexmock import flexmock
from tests.features import FlexmockTestCase


class TestUnitTestIntegration(FlexmockTestCase, unittest.TestCase):
    """Flexmock unittest integration specific tests."""

    def test_failed_test_case(self):
        """This tests that after a successful tests, failing flexmock assertions
        will change the test result from successful to failed.
        """
        flexmock().should_receive("this_test_should_fail").once()

    @unittest.expectedFailure
    def test_expected_failure_with_flexmock_assertion(self):
        """Failing flexmock assertions in an expectedFailure test should be
        recorded as an expected failure rather than an unexpected success.
        """
        flexmock().should_receive("this_test_should_fail").once()

    @unittest.expectedFailure
    def test_expected_failure_with_body_exception(self):
        """An exception raised in an expectedFailure test body should still be
        recorded as an expected failure.
        """
        flexmock().should_receive("this_test_should_fail").once()
        raise AssertionError("expected failure in body")

    @unittest.expectedFailure
    def test_unexpected_success_with_passing_flexmock(self):
        """An expectedFailure test whose flexmock expectations succeed should
        still be recorded as an unexpected success.
        """
        mock = flexmock(method=lambda: None)
        mock.should_receive("method").once()
        mock.method()


if __name__ == "__main__":
    EXPECTED_FAILURES = 1
    EXPECTED_XFAILS = 2
    EXPECTED_UNEXPECTED_SUCCESSES = 1
    test = unittest.main(exit=False)

    if (
        len(test.result.failures) == EXPECTED_FAILURES
        and len(test.result.expectedFailures) == EXPECTED_XFAILS
        and len(test.result.unexpectedSuccesses) == EXPECTED_UNEXPECTED_SUCCESSES
        # Make sure that inherited tests are executed
        and test.result.testsRun > EXPECTED_FAILURES
    ):
        sys.exit(0)  # OK
    sys.exit(1)
