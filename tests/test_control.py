# Copyright 2026-present Orbit Contributors.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Verify the optional Core control action masks secret values."""

from orbit_secrets import SecretReference, SecretValue
from orbit_secrets.control import secret_provider_control_actions


class FakeProvider:
    """Return one fixed secret value and record the requested reference."""

    def __init__(self) -> None:
        self.references: list[SecretReference] = []

    async def resolve(self, reference: SecretReference) -> SecretValue:
        self.references.append(reference)
        return SecretValue(b"never-display-this", "version-7")

    async def refresh(self, reference: SecretReference) -> SecretValue:
        return await self.resolve(reference)

    async def aclose(self) -> None:
        return None


async def test_secret_control_action_displays_version_without_secret_value() -> None:
    """Successful resolution reports provider metadata and never echoes secret material."""
    provider = FakeProvider()
    (action,) = secret_provider_control_actions(provider)

    result = await action.handler({"name": "service/api-key", "version": "version-7"})

    assert result is not None
    assert result.succeeded
    assert result.summary == "Secret access succeeded; the value was not displayed."
    assert result.details == ("Provider version: version-7",)
    assert all("never-display-this" not in part for part in (result.summary, *result.details))
    assert provider.references == [SecretReference(name="service/api-key", version="version-7")]


async def test_secret_control_action_rejects_invalid_reference_before_provider_call() -> None:
    """Malformed masked inputs do not reach a provider adapter."""
    provider = FakeProvider()
    (action,) = secret_provider_control_actions(provider)

    result = await action.handler({"name": " "})

    assert result is not None
    assert not result.succeeded
    assert result.summary == "Secret reference is invalid."
    assert provider.references == []
