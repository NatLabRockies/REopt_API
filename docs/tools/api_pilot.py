from __future__ import annotations

from collections.abc import Iterable
from typing import TYPE_CHECKING
from pathlib import Path
from uuid import uuid4

import django
from django.http import HttpRequest
import json

if TYPE_CHECKING:
    from django.db.models import Model
    from reoptjl.validators import InputValidator


def configure_api_probe(database: dict[str, object]) -> None:
    from django.conf import settings

    settings.configure(
        INSTALLED_APPS=["django.contrib.postgres", "ghpghx", "reo", "reoptjl"],
        DATABASES={"default": database},
    )
    django.setup()


def read_metadata(view) -> dict:
    request = HttpRequest()
    request.method = "GET"
    response = view(request)
    if response.status_code != 200:
        raise RuntimeError(f"{view.__name__} returned {response.status_code}: {response.content!r}")
    document = json.loads(response.content)
    if not isinstance(document, dict) or not document:
        raise RuntimeError(f"{view.__name__} did not return nonempty job metadata")
    return document


def run_api_validation(raw_inputs: dict) -> tuple[InputValidator, str]:
    from reoptjl.validators import InputValidator, validate_nested_ghpghx_inputs

    validator = InputValidator(raw_inputs, ghpghx_inputs_validation_errors=validate_nested_ghpghx_inputs(raw_inputs))
    for step in (validator.clean_fields, validator.clean, validator.cross_clean):
        step()
        if not validator.is_valid:
            return validator, step.__name__
    return validator, "accepted"


def create_probe_tables(expected_directory: Path, *, related_models: Iterable[type[Model]] = ()) -> None:
    from django.db import connection
    from reoptjl.models import APIMeta

    with connection.cursor() as cursor:
        cursor.execute("SELECT current_setting('data_directory'), current_setting('server_version_num'), "
                       "current_database(), current_user")
        row = cursor.fetchone()
        if (not row or Path(row[0]).resolve() != expected_directory
                or int(row[1]) // 10_000 != 18 or row[2:] != (connection.settings_dict["NAME"], connection.settings_dict["USER"])):
            raise RuntimeError("Refusing to initialize any database other than the disposable cluster")
        cursor.execute("SELECT EXISTS (SELECT 1 FROM pg_catalog.pg_tables WHERE schemaname = 'public')")
        if cursor.fetchone() != (False,):
            raise RuntimeError("Refusing to initialize a database with existing public tables")
    with connection.schema_editor() as editor:
        editor.create_model(APIMeta)
        for model in related_models:
            editor.create_model(model)


def scenario(*, off_grid=False, **technology) -> dict:
    payload = {
        "APIMeta": {"run_uuid": uuid4(), "api_version": 3},
        "Settings": {"off_grid_flag": off_grid},
        "Site": {"latitude": 34.58, "longitude": -118.12},
        "ElectricLoad": {"loads_kw": [75.0, 125.0] * 4380, "year": 2017},
        **technology,
    }
    if not off_grid:
        payload.setdefault("ElectricTariff", {"blended_annual_energy_rate": 0.12, "blended_annual_demand_rate": 1.0})
    return payload


def observe_api_case(payload: dict, *, persist: bool = False) -> tuple[str, dict]:
    from django.db import transaction
    from reoptjl.models import APIMeta

    run_uuid = payload["APIMeta"]["run_uuid"]
    with transaction.atomic():
        try:
            validator, stage = run_api_validation(payload)
            if not APIMeta.objects.filter(run_uuid=run_uuid).exists():
                raise RuntimeError("The validator did not persist the disposable probe's metadata")
            if stage != "accepted":
                result = validator.validation_errors
            elif persist:
                from reoptjl.models import get_input_dict_from_run_uuid

                validator.save()
                result = get_input_dict_from_run_uuid(run_uuid)
            else:
                result = validator.validated_input_dict
        finally:
            transaction.set_rollback(True)
    if APIMeta.objects.filter(run_uuid=run_uuid).exists():
        raise RuntimeError("The API probe's metadata was not rolled back")
    return stage, result
