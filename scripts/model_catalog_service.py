"""Shared in-memory catalog for model and extra-network files.

Forge Neo already owns discovery of LoRAs.  Consumers in Prompt Studio can
publish those native entries here and resolve later API requests without
walking the model directory again.  A caller may still publish filesystem
fallback entries when the host catalog is unavailable.
"""

import threading
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


MODEL_EXTENSIONS = frozenset({".safetensors", ".ckpt", ".pt"})
PREVIEW_EXTENSIONS = (
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".gif",
    ".preview.png",
    ".preview.jpg",
    ".preview.jpeg",
    ".preview.webp",
    ".preview.gif",
)


def _key(value: str) -> str:
    return value.strip().replace("\\", "/").casefold()


@dataclass(frozen=True)
class ModelCatalogEntry:
    path: Path
    alias: str = ""
    network_hash: str = ""

    def __post_init__(self) -> None:
        object.__setattr__(self, "path", Path(self.path).absolute())
        object.__setattr__(self, "alias", str(self.alias or "").strip())
        object.__setattr__(self, "network_hash", str(self.network_hash or "").strip())


def model_root(path: str | Path, roots: Iterable[str | Path]) -> Path | None:
    """The first folder of roots that holds path, or None."""
    path = Path(path).absolute()
    for root in roots or ():
        if not root:
            continue
        root_path = Path(root).absolute()
        if path.is_relative_to(root_path):
            return root_path
    return None


def relative_model_name(path: str | Path, roots: Iterable[str | Path]) -> str | None:
    """path relative to the folder of roots that holds it, as a posix string."""
    root = model_root(path, roots)
    if root is None:
        return None
    return Path(path).absolute().relative_to(root).as_posix()


class ModelFileCatalog:
    """Thread-safe path index keyed by model type and user-facing identifiers."""

    def __init__(self) -> None:
        self._lock = threading.RLock()
        self._entries: dict[str, tuple[ModelCatalogEntry, ...]] = {}
        self._indexes: dict[str, dict[str, ModelCatalogEntry]] = {}

    def replace(
        self,
        model_type: str,
        root: str | Path | Iterable[str | Path],
        entries: Iterable[ModelCatalogEntry],
    ) -> tuple[ModelCatalogEntry, ...]:
        """root is the model folder, or a list of them (Forge Neo's --lora-dir
        plus each --lora-dirs); relative names count from the file's own folder."""
        roots = [root] if isinstance(root, (str, Path)) else list(root or ())
        root_paths = [Path(r).absolute() for r in roots if r]
        normalized_entries = tuple(entries)
        index: dict[str, ModelCatalogEntry] = {}

        for entry in normalized_entries:
            path = entry.path
            candidates = [path.name, path.stem, entry.alias]
            relative = relative_model_name(path, root_paths)
            if relative is not None:
                candidates.extend((relative, str(Path(relative).with_suffix(""))))

            # setdefault makes duplicate filename stems deterministic and keeps
            # the same first-entry behaviour as Forge's ordered catalog.
            for candidate in candidates:
                candidate_key = _key(candidate)
                if candidate_key:
                    index.setdefault(candidate_key, entry)

        type_key = _key(model_type)
        with self._lock:
            self._entries[type_key] = normalized_entries
            self._indexes[type_key] = index
        return normalized_entries

    def entries(self, model_type: str) -> tuple[ModelCatalogEntry, ...]:
        with self._lock:
            return self._entries.get(_key(model_type), ())

    def find(self, model_type: str, identifier: str) -> ModelCatalogEntry | None:
        raw = str(identifier or "").strip().replace("\\", "/")
        if not raw:
            return None

        path = Path(raw)
        candidates = [raw, path.name]
        if path.suffix.casefold() in MODEL_EXTENSIONS:
            candidates.extend((str(path.with_suffix("")), path.stem))

        with self._lock:
            index = self._indexes.get(_key(model_type), {})
            for candidate in candidates:
                entry = index.get(_key(candidate))
                if entry is not None:
                    return entry
        return None

    def clear(self, model_type: str | None = None) -> None:
        with self._lock:
            if model_type is None:
                self._entries.clear()
                self._indexes.clear()
                return
            type_key = _key(model_type)
            self._entries.pop(type_key, None)
            self._indexes.pop(type_key, None)


def find_companion_file(
    model_path: str | Path,
    extensions: Iterable[str],
) -> Path | None:
    """Return the first existing sibling that shares the model filename stem."""
    base_path = Path(model_path).with_suffix("")
    for extension in extensions:
        normalized_extension = str(extension)
        if not normalized_extension.startswith("."):
            normalized_extension = "." + normalized_extension
        candidate = Path(str(base_path) + normalized_extension)
        if candidate.is_file():
            return candidate
    return None


model_file_catalog = ModelFileCatalog()
