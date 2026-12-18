# Copyright (c) Sebastian Raschka under Apache License 2.0 (see LICENSE.txt).
# ForgeLLM / ForgeLM package metadata tests

import llms_from_scratch


def test_package_metadata():
    """Verify ForgeLLM/ForgeLM metadata attributes exported by the package."""
    assert llms_from_scratch.__version__ == "1.0.20"
    assert llms_from_scratch.__project__ == "ForgeLLM"
    assert llms_from_scratch.__product__ == "ForgeLM"
