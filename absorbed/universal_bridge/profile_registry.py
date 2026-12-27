"""Universal-Bridge profile/adapter registry absorbed into Agent-Bridge.

Loads the original v0.5 profile JSON contracts with provenance and validation.
No proprietary device SDK is bundled; these are protocol/profile data that the
owner relicensed for internal consolidation (see LICENSE_DECISION.md).
"""
from __future__ import annotations
import json
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parent / "profiles"
SCHEMA_KEYS = ("adapter_schema_version", "profile_schema_version", "schema_version")


class ProfileRegistryError(ValueError):
    pass


class ProfileRegistry:
    def __init__(self, root=None):
        self.root = Path(root) if root else DEFAULT_ROOT
        self._profiles = {}
        self._platforms = None
        self.errors = []

    @staticmethod
    def validate_data(data, filename=""):
        errors = []
        if not isinstance(data, dict):
            return ["not a JSON object"]
        if "platforms" in data:
            if not isinstance(data["platforms"], list) or not data["platforms"]:
                errors.append("platforms must be a non-empty list")
            if not any(k in data for k in SCHEMA_KEYS):
                errors.append("platform registry missing schema version")
            return errors
        if not any(k in data for k in SCHEMA_KEYS):
            errors.append("missing schema version")
        pid = data.get("id")
        if not isinstance(pid, str) or not pid.strip():
            errors.append("missing id")
        if not isinstance(data.get("display_name"), str) or not data.get("display_name", "").strip():
            errors.append("missing display_name")
        if "status" in data and not isinstance(data["status"], str):
            errors.append("status must be a string")
        return errors

    def load(self):
        self._profiles = {}
        self._platforms = None
        self.errors = []
        if not self.root.is_dir():
            self.errors.append("profile directory missing")
            return self
        for path in sorted(self.root.glob("*.json")):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError) as exc:
                self.errors.append(f"{path.name}: invalid JSON: {type(exc).__name__}")
                continue
            errs = self.validate_data(data, path.name)
            if errs:
                self.errors.extend(f"{path.name}: {e}" for e in errs)
                continue
            if "platforms" in data:
                self._platforms = data
                continue
            pid = data["id"]
            if pid in self._profiles:
                self.errors.append(f"duplicate profile id: {pid}")
                continue
            self._profiles[pid] = {"id": pid, "display_name": data["display_name"],
                                   "status": data.get("status"), "file": path.name,
                                   "schema_keys": [k for k in SCHEMA_KEYS if k in data],
                                   "data": data}
        return self

    def profile_ids(self):
        return sorted(self._profiles)

    def get(self, profile_id):
        if profile_id not in self._profiles:
            raise ProfileRegistryError("unknown profile id: " + str(profile_id))
        return self._profiles[profile_id]

    def platforms(self):
        return list((self._platforms or {}).get("platforms", []))

    def summary(self):
        return {"ok": not self.errors, "profile_count": len(self._profiles),
                "platform_registry_present": self._platforms is not None,
                "platform_count": len(self.platforms()),
                "profile_ids": self.profile_ids(),
                "errors": list(self.errors)}
