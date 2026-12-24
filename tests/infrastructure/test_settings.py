import warnings

import pytest
from pydantic import ValidationError

from rana_process_sdk.settings.local_test_settings import LocalTestSettings
from rana_process_sdk.settings.settings import Settings


@pytest.mark.parametrize("settings_class", [Settings, LocalTestSettings])
def test_settings_do_not_warn_when_secrets_dir_is_missing(
    settings_class, tmp_path, monkeypatch
):
    # model_config is read at import time, so patch the class config directly. Provide empty YAML files so that
    # validation, not file loading, is what fails.
    yaml_file = tmp_path / "config.yaml"
    yaml_file.write_text("{}")
    (tmp_path / "local_test").mkdir()
    (tmp_path / "local_test" / "config.yaml").write_text("{}")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setitem(settings_class.model_config, "yaml_file", str(yaml_file))
    monkeypatch.setitem(
        settings_class.model_config, "secrets_dir", str(tmp_path / "missing")
    )

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        try:
            settings_class()
        except ValidationError:
            # Settings requires fields that are not set here; the sources are still read first.
            pass

    assert not [w for w in caught if "does not exist" in str(w.message)]
