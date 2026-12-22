#!/usr/bin/env python3
"""Zero-dependency Antigravity Plugin packager, installer, and verifier for speak-to-learn-prompt-skill.

Packages the repository's single-source-of-truth Skill (`SKILL.md`, `scripts/`,
`references/`, `templates/`, `ui/`, `assets/sprites/`) together with the Antigravity
plugin bundle (`plugin/plugin.json`, `plugin/hooks.json`, `plugin/rules/AGENTS.md`,
`assets/logo.svg`) into a clean, toggleable Antigravity plugin directory:

  ~/.gemini/config/plugins/speak-to-learn/    (default --scope global)
  <workspace>/.agents/plugins/speak-to-learn/ (--scope workspace)

Privacy & Safety:
- 100% local file operations using Python 3.9+ standard library only (zero network, zero pip).
- Never edits `~/.gemini/config/config.json` or touches user vocabulary data (`~/.speak-to-learn/`).
- Removes Windows Junctions / symlinks via `os.rmdir`/`unlink` only — never traverses into target repos.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import stat
import sys
import tempfile
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
PLUGIN_ID = "speak-to-learn"
SKILL_ID = "speak-to-learn-prompt-skill"
PLUGIN_MANIFEST_SRC = REPO_ROOT / "plugin" / "plugin.json"
PLUGIN_HOOKS_SRC = REPO_ROOT / "plugin" / "hooks.json"
PLUGIN_MCP_SRC = REPO_ROOT / "plugin" / "mcp_config.json"
PLUGIN_RULE_SRC = REPO_ROOT / "plugin" / "rules" / "AGENTS.md"
PLUGIN_LOGO_SRC = REPO_ROOT / "assets" / "logo.svg"

_ALLOWED_MANIFEST_KEYS = frozenset(
    {
        "name",
        "displayName",
        "version",
        "description",
        "logo",
        "suggestedPrompts",
        "author",
        "homepage",
        "repository",
        "disabled",
    }
)

_IGNORED_NAMES = shutil.ignore_patterns("__pycache__", "*.pyc", "*.pyo", ".DS_Store", "Thumbs.db")


def _configure_utf8_streams() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass


def is_reparse_or_symlink(path: Path) -> bool:
    """Return True if path is a symlink or Windows directory junction/reparse point."""
    try:
        st = os.lstat(path)
    except OSError:
        return False
    if stat.S_ISLNK(st.st_mode):
        return True
    attrs = getattr(st, "st_file_attributes", 0)
    return bool(attrs & 0x0400)


def _path_exists_or_link(path: Path) -> bool:
    try:
        os.lstat(path)
        return True
    except OSError:
        return False


def _is_relative_to(path: Path, other: Path) -> bool:
    try:
        path.relative_to(other)
        return True
    except ValueError:
        return False


def _default_python_cmd() -> str:
    exe = str(sys.executable or "").strip()
    if exe and Path(exe).is_file():
        return exe
    if os.name == "nt":
        if shutil.which("python"):
            return "python"
        return "python"
    if shutil.which("python3"):
        return "python3"
    if shutil.which("python"):
        return "python"
    return "python3"


def _format_cmd_exe(py_cmd: str) -> str:
    clean = py_cmd.strip()
    if not clean:
        clean = _default_python_cmd()
    if " " in clean and not (clean.startswith('"') and clean.endswith('"')):
        return f'"{clean}"'
    return clean


def _render_hooks_json(hooks_src: Path, python_cmd: str | None = None) -> dict[str, Any]:
    raw = hooks_src.read_text(encoding="utf-8-sig")
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError(f"Invalid hooks.json object in {hooks_src}")
    exe = _format_cmd_exe(python_cmd if python_cmd is not None else _default_python_cmd())
    rendered: dict[str, Any] = {}
    for hook_name, spec in data.items():
        if not isinstance(spec, dict):
            rendered[hook_name] = spec
            continue
        new_spec: dict[str, Any] = {}
        for event_name, handlers in spec.items():
            if not isinstance(handlers, list):
                new_spec[event_name] = handlers
                continue
            new_handlers: list[Any] = []
            for item in handlers:
                if isinstance(item, dict) and isinstance(item.get("command"), str):
                    updated = dict(item)
                    cmd = str(item["command"])
                    if cmd.startswith("python -B "):
                        updated["command"] = f"{exe} -B {cmd[len('python -B '):]}"
                    new_handlers.append(updated)
                else:
                    new_handlers.append(item)
            new_spec[event_name] = new_handlers
        rendered[hook_name] = new_spec
    return rendered


def _render_mcp_config_json(mcp_src: Path, python_cmd: str | None = None) -> dict[str, Any]:
    raw = mcp_src.read_text(encoding="utf-8-sig")
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError(f"Invalid mcp_config.json object in {mcp_src}")
    exe = (python_cmd if python_cmd is not None else _default_python_cmd()).strip() or _default_python_cmd()
    servers = data.get("mcpServers")
    if not isinstance(servers, dict):
        return data
    new_servers: dict[str, Any] = {}
    for srv_name, cfg in servers.items():
        if isinstance(cfg, dict) and str(cfg.get("command") or "").strip() == "python":
            updated = dict(cfg)
            updated["command"] = exe
            new_servers[srv_name] = updated
        else:
            new_servers[srv_name] = cfg
    return {**data, "mcpServers": new_servers}


def load_and_validate_manifest(manifest_path: Path = PLUGIN_MANIFEST_SRC) -> dict[str, Any]:
    """Read plugin.json and verify official Antigravity manifest schema constraints."""
    raw = manifest_path.read_text(encoding="utf-8-sig")
    manifest = json.loads(raw)
    if not isinstance(manifest, dict):
        raise ValueError("plugin.json must be a JSON object")
    unknown = set(manifest.keys()) - _ALLOWED_MANIFEST_KEYS
    if unknown:
        raise ValueError(f"Unsupported top-level plugin.json keys: {sorted(unknown)}")
    name = manifest.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("plugin.json requires a non-empty string 'name'")
    prompts = manifest.get("suggestedPrompts")
    if prompts is not None:
        if not isinstance(prompts, list) or not all(isinstance(p, str) and p.strip() for p in prompts):
            raise ValueError("plugin.json 'suggestedPrompts' must be a list of non-empty strings")
        if len(prompts) > 3:
            raise ValueError("plugin.json 'suggestedPrompts' supports at most 3 items")
    logo = manifest.get("logo")
    if logo is not None:
        if not isinstance(logo, str) or "://" in logo or Path(logo).is_absolute():
            raise ValueError("plugin.json 'logo' must be a relative path inside the plugin directory")
    return manifest


def _is_own_plugin_dir(target: Path, expected_name: str = PLUGIN_ID) -> bool:
    manifest_file = target / "plugin.json"
    if not manifest_file.is_file():
        return False
    try:
        parsed = json.loads(manifest_file.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return False
    return isinstance(parsed, dict) and parsed.get("name") == expected_name


def _is_own_standalone_skill_dir(candidate: Path) -> bool:
    skill_md = candidate / "SKILL.md"
    if not skill_md.is_file():
        return False
    try:
        head = skill_md.read_text(encoding="utf-8-sig")[:1200]
    except OSError:
        return False
    return f"name: {SKILL_ID}" in head


def _guard_target_path(target: Path, repo_root: Path, home_dir: Path) -> None:
    resolved_target = target.resolve()
    resolved_repo = repo_root.resolve()
    resolved_home = home_dir.resolve()
    if resolved_target == resolved_target.parent:
        raise ValueError(f"Refusing to operate on filesystem root: {resolved_target}")
    if resolved_target == resolved_home:
        raise ValueError(f"Refusing to operate on home directory: {resolved_target}")
    if resolved_target == resolved_repo or _is_relative_to(resolved_repo, resolved_target):
        raise ValueError(f"Refusing to overwrite source repository: {resolved_target}")
    if _path_exists_or_link(target) and not is_reparse_or_symlink(target):
        if target.is_file():
            raise ValueError(f"Target path is a regular file, not a plugin directory: {target}")
        if any(target.iterdir()) and not _is_own_plugin_dir(target):
            raise ValueError(
                f"Target directory already exists and is not an existing '{PLUGIN_ID}' plugin: {target}"
            )


def _skills_json_has_standalone(path: Path) -> bool:
    if not path.is_file():
        return False
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return False
    if not isinstance(data, dict):
        return False
    entries = data.get("entries")
    if not isinstance(entries, list):
        return False
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        inc = entry.get("include_only")
        if isinstance(inc, list) and SKILL_ID in inc:
            return True
        raw_p = str(entry.get("path") or "").replace("\\", "/").rstrip("/")
        if raw_p.endswith(f"/{SKILL_ID}") or raw_p == SKILL_ID:
            return True
    return False


def _prune_standalone_from_skills_json(path: Path) -> bool:
    if not path.is_file():
        return False
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return False
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        return False
    changed = False
    kept: list[Any] = []
    for entry in data["entries"]:
        if not isinstance(entry, dict):
            kept.append(entry)
            continue
        inc = entry.get("include_only")
        if isinstance(inc, list) and SKILL_ID in inc:
            new_inc = [item for item in inc if item != SKILL_ID]
            changed = True
            if new_inc:
                updated = dict(entry)
                updated["include_only"] = new_inc
                kept.append(updated)
            continue
        raw_p = str(entry.get("path") or "").replace("\\", "/").rstrip("/")
        if raw_p.endswith(f"/{SKILL_ID}") or raw_p == SKILL_ID:
            changed = True
            continue
        kept.append(entry)
    if not changed:
        return False
    new_data = dict(data)
    new_data["entries"] = kept
    path.write_text(json.dumps(new_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return True


def _hooks_json_has_standalone(path: Path) -> bool:
    if not path.is_file():
        return False
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return False
    if not isinstance(data, dict):
        return False
    if "speak-to-learn-handshake" in data:
        return True
    for spec in data.values():
        if isinstance(spec, dict) and "agent_hook.py" in json.dumps(spec):
            return True
    return False


def _prune_standalone_from_hooks_json(path: Path) -> bool:
    if not path.is_file():
        return False
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return False
    if not isinstance(data, dict):
        return False
    changed = False
    kept: dict[str, Any] = {}
    for hook_name, spec in data.items():
        if hook_name == "speak-to-learn-handshake":
            changed = True
            continue
        if isinstance(spec, dict) and "agent_hook.py" in json.dumps(spec):
            changed = True
            continue
        kept[hook_name] = spec
    if not changed:
        return False
    path.write_text(json.dumps(kept, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return True


def detect_standalone_duplicates(
    *,
    home_dir: Path | None = None,
    workspace_dir: Path | None = None,
    repo_root: Path = REPO_ROOT,
) -> list[dict[str, Any]]:
    """Find standalone skill copies/junctions or loose config registrations that would stay active when plugin is disabled."""
    home = Path(home_dir).expanduser() if home_dir is not None else Path.home()
    workspace = Path(workspace_dir).expanduser() if workspace_dir is not None else Path.cwd()
    resolved_repo = repo_root.resolve()

    candidates: list[tuple[str, Path]] = [
        ("global_agents", home / ".agents" / "skills" / SKILL_ID),
        ("global_gemini", home / ".gemini" / "config" / "skills" / SKILL_ID),
        ("workspace_agents", workspace / ".agents" / "skills" / SKILL_ID),
    ]
    found: list[dict[str, Any]] = []
    seen: set[str] = set()
    for scope, path in candidates:
        if not _path_exists_or_link(path):
            continue
        key = os.path.normcase(str(path))
        if key in seen:
            continue
        seen.add(key)
        reparse = is_reparse_or_symlink(path)
        is_repo_itself = False
        if not reparse:
            try:
                is_repo_itself = path.resolve() == resolved_repo
            except OSError:
                is_repo_itself = False
        if is_repo_itself:
            continue
        if not reparse and not _is_own_standalone_skill_dir(path):
            continue
        found.append(
            {
                "scope": scope,
                "kind": "skill_dir",
                "path": str(path),
                "is_symlink_or_junction": reparse,
            }
        )

    for scope, cfg_path in (
        ("global_skills_json", home / ".gemini" / "config" / "skills.json"),
        ("workspace_skills_json", workspace / ".agents" / "skills.json"),
    ):
        if _skills_json_has_standalone(cfg_path):
            found.append(
                {
                    "scope": scope,
                    "kind": "skills_json",
                    "path": str(cfg_path),
                    "is_symlink_or_junction": False,
                }
            )

    for scope, hook_path in (
        ("global_hooks_json", home / ".gemini" / "config" / "hooks.json"),
        ("workspace_hooks_json", workspace / ".agents" / "hooks.json"),
    ):
        if _hooks_json_has_standalone(hook_path):
            found.append(
                {
                    "scope": scope,
                    "kind": "hooks_json",
                    "path": str(hook_path),
                    "is_symlink_or_junction": False,
                }
            )
    return found


def remove_standalone_entry_safely(path: Path, *, repo_root: Path = REPO_ROOT) -> bool:
    """Safely remove a standalone skill symlink/junction or copy without ever modifying repo_root."""
    if not _path_exists_or_link(path):
        return False
    if is_reparse_or_symlink(path):
        if os.name == "nt" and path.is_dir():
            # Windows Junctions and directory symlinks: os.rmdir removes ONLY the reparse entry.
            os.rmdir(path)
        else:
            path.unlink()
        return True
    resolved_path = path.resolve()
    resolved_repo = repo_root.resolve()
    if resolved_path == resolved_repo or _is_relative_to(resolved_repo, resolved_path):
        raise ValueError(f"Refusing to delete source repository path: {path}")
    if not _is_own_standalone_skill_dir(path):
        raise ValueError(f"Refusing to delete directory that is not '{SKILL_ID}': {path}")
    shutil.rmtree(path)
    return True


def resolve_target_dir(
    *,
    scope: str = "global",
    target: str | Path | None = None,
    home_dir: Path | None = None,
    workspace_dir: Path | None = None,
) -> Path:
    if target is not None and str(target).strip():
        return Path(target).expanduser()
    home = Path(home_dir).expanduser() if home_dir is not None else Path.home()
    workspace = Path(workspace_dir).expanduser() if workspace_dir is not None else Path.cwd()
    if scope == "workspace":
        return workspace / ".agents" / "plugins" / PLUGIN_ID
    return home / ".gemini" / "config" / "plugins" / PLUGIN_ID


def _populate_plugin_bundle(
    dest: Path,
    *,
    repo_root: Path,
    include_hooks: bool,
    include_rules: bool,
    include_mcp: bool,
    python_cmd: str | None,
    final_dest: Path | None = None,
) -> dict[str, Any]:
    manifest_src = repo_root / "plugin" / "plugin.json"
    hooks_src = repo_root / "plugin" / "hooks.json"
    mcp_src = repo_root / "plugin" / "mcp_config.json"
    rule_src = repo_root / "plugin" / "rules" / "AGENTS.md"
    logo_src = repo_root / "assets" / "logo.svg"

    manifest = load_and_validate_manifest(manifest_src)
    dest.mkdir(parents=True, exist_ok=True)

    # 1. Manifest, README, LICENSE, Logo
    (dest / "plugin.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    for root_file in ("README.md", "LICENSE"):
        src_file = repo_root / root_file
        if src_file.is_file():
            shutil.copy2(src_file, dest / root_file)
    if logo_src.is_file():
        (dest / "assets").mkdir(parents=True, exist_ok=True)
        shutil.copy2(logo_src, dest / "assets" / "logo.svg")

    # 2. Optional always-on compact rule (plain markdown, no frontmatter)
    if include_rules and rule_src.is_file():
        (dest / "rules").mkdir(parents=True, exist_ok=True)
        resolved_skill_dir = ((final_dest or dest) / "skills" / SKILL_ID).as_posix()
        rule_text = rule_src.read_text(encoding="utf-8").replace("<installed-skill-dir>", resolved_skill_dir)
        (dest / "rules" / "AGENTS.md").write_text(rule_text, encoding="utf-8", newline="\n")

    # 3. Optional metadata-only lifecycle hooks at plugin root
    hooks_written = False
    if include_hooks and hooks_src.is_file():
        rendered_hooks = _render_hooks_json(hooks_src, python_cmd=python_cmd)
        (dest / "hooks.json").write_text(
            json.dumps(rendered_hooks, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        hooks_written = True

    # 4. Optional native Antigravity MCP App server (side-pane + global sidebar)
    mcp_written = False
    if include_mcp and mcp_src.is_file():
        rendered_mcp = _render_mcp_config_json(mcp_src, python_cmd=python_cmd)
        (dest / "mcp_config.json").write_text(
            json.dumps(rendered_mcp, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        mcp_written = True

    # 5. Bundled skill payload (self-contained so scripts resolve UI, templates, references, and 38 sprites)
    skill_dest = dest / "skills" / SKILL_ID
    skill_dest.mkdir(parents=True, exist_ok=True)
    shutil.copy2(repo_root / "SKILL.md", skill_dest / "SKILL.md")

    for sub in ("scripts", "references", "templates", "ui"):
        src_dir = repo_root / sub
        if src_dir.is_dir():
            shutil.copytree(src_dir, skill_dest / sub, ignore=_IGNORED_NAMES)

    sprites_src = repo_root / "assets" / "sprites"
    if sprites_src.is_dir():
        shutil.copytree(sprites_src, skill_dest / "assets" / "sprites", ignore=_IGNORED_NAMES)

    return {
        "name": manifest["name"],
        "displayName": manifest.get("displayName", manifest["name"]),
        "version": manifest.get("version", ""),
        "hooks_enabled": hooks_written,
        "rules_enabled": bool(include_rules and rule_src.is_file()),
        "mcp_enabled": mcp_written,
        "logo_installed": (dest / "assets" / "logo.svg").is_file(),
        "skill_path": str(skill_dest / "SKILL.md"),
    }


def _sync_dir_in_place(src: Path, dst: Path) -> None:
    """Mirror src into an existing dst without renaming dst (avoids Windows watcher WinError 5)."""
    dst.mkdir(parents=True, exist_ok=True)
    src_rel_files: set[Path] = set()
    src_rel_dirs: set[Path] = set()
    for root, dirs, files in os.walk(src):
        rel_root = Path(root).relative_to(src)
        if rel_root != Path("."):
            src_rel_dirs.add(rel_root)
            (dst / rel_root).mkdir(parents=True, exist_ok=True)
        for d in dirs:
            rel_d = rel_root / d if rel_root != Path(".") else Path(d)
            src_rel_dirs.add(rel_d)
            (dst / rel_d).mkdir(parents=True, exist_ok=True)
        for f in files:
            rel_f = rel_root / f if rel_root != Path(".") else Path(f)
            src_rel_files.add(rel_f)
            shutil.copy2(src / rel_f, dst / rel_f)

    # Prune stale files and empty/removed directories bottom-up
    for root, dirs, files in os.walk(dst, topdown=False):
        rel_root = Path(root).relative_to(dst)
        for f in files:
            rel_f = rel_root / f if rel_root != Path(".") else Path(f)
            if rel_f not in src_rel_files:
                (dst / rel_f).unlink()
        for d in dirs:
            rel_d = rel_root / d if rel_root != Path(".") else Path(d)
            if rel_d not in src_rel_dirs:
                target_d = dst / rel_d
                if is_reparse_or_symlink(target_d):
                    os.rmdir(target_d) if (os.name == "nt" and target_d.is_dir()) else target_d.unlink()
                else:
                    shutil.rmtree(target_d)


def install_plugin(
    *,
    scope: str = "global",
    target: str | Path | None = None,
    home_dir: Path | None = None,
    workspace_dir: Path | None = None,
    repo_root: Path = REPO_ROOT,
    include_hooks: bool = True,
    include_rules: bool = True,
    include_mcp: bool = True,
    clean_standalone: bool = False,
    dry_run: bool = False,
    python_cmd: str | None = None,
) -> dict[str, Any]:
    """Install or update the Speak to Learn Antigravity plugin bundle atomically."""
    home = Path(home_dir).expanduser() if home_dir is not None else Path.home()
    workspace = Path(workspace_dir).expanduser() if workspace_dir is not None else Path.cwd()
    dest = resolve_target_dir(scope=scope, target=target, home_dir=home, workspace_dir=workspace)
    manifest = load_and_validate_manifest(repo_root / "plugin" / "plugin.json")
    _guard_target_path(dest, repo_root=repo_root, home_dir=home)

    duplicates = detect_standalone_duplicates(home_dir=home, workspace_dir=workspace, repo_root=repo_root)
    removed_duplicates: list[str] = []

    if dry_run:
        return {
            "ok": True,
            "action": "dry_run",
            "dir": dest.name,
            "target": str(dest),
            "customization_link": f"[{manifest.get('displayName', manifest['name'])}](customization://{dest.name})",
            "hooks_enabled": include_hooks,
            "rules_enabled": include_rules,
            "mcp_enabled": include_mcp,
            "standalone_duplicates": duplicates,
            "cleaned_standalone": [d["path"] for d in duplicates] if clean_standalone else [],
        }

    dest.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".stl-plugin-stage-", dir=str(dest.parent)))
    backup: Path | None = None
    try:
        meta = _populate_plugin_bundle(
            staging,
            repo_root=repo_root,
            include_hooks=include_hooks,
            include_rules=include_rules,
            include_mcp=include_mcp,
            python_cmd=python_cmd,
            final_dest=dest,
        )
        if _path_exists_or_link(dest):
            if is_reparse_or_symlink(dest):
                remove_standalone_entry_safely(dest, repo_root=repo_root)
                os.replace(staging, dest)
            else:
                try:
                    backup = Path(tempfile.mkdtemp(prefix=".stl-plugin-bak-", dir=str(dest.parent)))
                    backup.rmdir()
                    os.replace(dest, backup)
                except PermissionError:
                    # Live IDE/Language Server directory watcher holds dest on Windows: sync in-place cleanly.
                    backup = None
                    _sync_dir_in_place(staging, dest)
                else:
                    try:
                        os.replace(staging, dest)
                    except Exception:
                        if backup is not None and backup.exists() and not dest.exists():
                            os.replace(backup, dest)
                        raise
                    if backup is not None and backup.exists():
                        shutil.rmtree(backup, ignore_errors=True)
        else:
            os.replace(staging, dest)
    finally:
        if staging.exists():
            shutil.rmtree(staging, ignore_errors=True)
        if backup is not None and backup.exists() and dest.exists():
            shutil.rmtree(backup, ignore_errors=True)

    if clean_standalone:
        for item in duplicates:
            kind = item.get("kind", "skill_dir")
            item_path = Path(item["path"])
            cleaned = False
            if kind == "skills_json":
                cleaned = _prune_standalone_from_skills_json(item_path)
            elif kind == "hooks_json":
                cleaned = _prune_standalone_from_hooks_json(item_path)
            else:
                cleaned = remove_standalone_entry_safely(item_path, repo_root=repo_root)
            if cleaned:
                removed_duplicates.append(item["path"])

    remaining_duplicates = detect_standalone_duplicates(home_dir=home, workspace_dir=workspace, repo_root=repo_root)
    meta["skill_path"] = str(dest / "skills" / SKILL_ID / "SKILL.md")
    return {
        "ok": True,
        "action": "installed",
        "dir": dest.name,
        "target": str(dest),
        "customization_link": f"[{meta['displayName']}](customization://{dest.name})",
        **meta,
        "standalone_duplicates": remaining_duplicates,
        "cleaned_standalone": removed_duplicates,
    }


def uninstall_plugin(
    *,
    scope: str = "global",
    target: str | Path | None = None,
    home_dir: Path | None = None,
    workspace_dir: Path | None = None,
    repo_root: Path = REPO_ROOT,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Remove an installed Speak to Learn plugin directory safely."""
    home = Path(home_dir).expanduser() if home_dir is not None else Path.home()
    workspace = Path(workspace_dir).expanduser() if workspace_dir is not None else Path.cwd()
    dest = resolve_target_dir(scope=scope, target=target, home_dir=home, workspace_dir=workspace)
    if not _path_exists_or_link(dest):
        return {"ok": True, "action": "not_installed", "dir": dest.name, "target": str(dest)}
    _guard_target_path(dest, repo_root=repo_root, home_dir=home)
    if not is_reparse_or_symlink(dest) and not _is_own_plugin_dir(dest):
        raise ValueError(f"Refusing to uninstall non-{PLUGIN_ID} directory: {dest}")
    if dry_run:
        return {"ok": True, "action": "dry_run_uninstall", "dir": dest.name, "target": str(dest)}
    if is_reparse_or_symlink(dest):
        if os.name == "nt" and dest.is_dir():
            os.rmdir(dest)
        else:
            dest.unlink()
    else:
        shutil.rmtree(dest)
    return {"ok": True, "action": "uninstalled", "dir": dest.name, "target": str(dest)}


def plugin_status(
    *,
    scope: str = "global",
    target: str | Path | None = None,
    home_dir: Path | None = None,
    workspace_dir: Path | None = None,
    repo_root: Path = REPO_ROOT,
) -> dict[str, Any]:
    """Inspect current Antigravity plugin installation and duplicate standalone skills."""
    home = Path(home_dir).expanduser() if home_dir is not None else Path.home()
    workspace = Path(workspace_dir).expanduser() if workspace_dir is not None else Path.cwd()
    dest = resolve_target_dir(scope=scope, target=target, home_dir=home, workspace_dir=workspace)
    installed = _is_own_plugin_dir(dest)
    version = ""
    if installed:
        try:
            parsed = json.loads((dest / "plugin.json").read_text(encoding="utf-8-sig"))
            version = str(parsed.get("version") or "")
        except (OSError, ValueError):
            pass
    return {
        "ok": True,
        "installed": installed,
        "dir": dest.name,
        "target": str(dest),
        "version": version,
        "has_skill": (dest / "skills" / SKILL_ID / "SKILL.md").is_file(),
        "has_hooks": (dest / "hooks.json").is_file(),
        "has_rules": (dest / "rules" / "AGENTS.md").is_file(),
        "has_mcp": (dest / "mcp_config.json").is_file(),
        "has_logo": (dest / "assets" / "logo.svg").is_file(),
        "customization_link": f"[Speak to Learn](customization://{dest.name})",
        "standalone_duplicates": detect_standalone_duplicates(
            home_dir=home, workspace_dir=workspace, repo_root=repo_root
        ),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="install_plugin.py",
        description="Package and install speak-to-learn-prompt-skill as a native Antigravity plugin.",
        allow_abbrev=False,
    )
    parser.add_argument(
        "--scope",
        choices=["global", "workspace"],
        default="global",
        help="Install globally (~/.gemini/config/plugins/speak-to-learn) or per-workspace (.agents/plugins/speak-to-learn)",
    )
    parser.add_argument("--target", default=None, help="Override destination plugin directory path")
    parser.add_argument("--no-hooks", action="store_true", help="Omit root hooks.json (disable automatic metadata handshake)")
    parser.add_argument("--no-rules", action="store_true", help="Omit rules/AGENTS.md (rely strictly on skill progressive disclosure)")
    parser.add_argument("--no-mcp", action="store_true", help="Omit mcp_config.json (disable native Antigravity Side-Pane MCP App)")
    parser.add_argument(
        "--clean-standalone",
        action="store_true",
        help="Remove duplicate standalone skill symlinks/junctions/copies so toggling the plugin controls activation cleanly",
    )
    parser.add_argument("--python-cmd", default=None, help="Override Python executable written into hooks.json")
    parser.add_argument("--uninstall", action="store_true", help="Uninstall the plugin bundle from the target path")
    parser.add_argument("--status", action="store_true", help="Show installation status and standalone duplicate check")
    parser.add_argument("--dry-run", action="store_true", help="Preview actions without modifying disk")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    return parser


def main(argv: list[str] | None = None) -> int:
    _configure_utf8_streams()
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.status:
            result = plugin_status(scope=args.scope, target=args.target)
        elif args.uninstall:
            result = uninstall_plugin(scope=args.scope, target=args.target, dry_run=args.dry_run)
        else:
            result = install_plugin(
                scope=args.scope,
                target=args.target,
                include_hooks=not args.no_hooks,
                include_rules=not args.no_rules,
                include_mcp=not args.no_mcp,
                clean_standalone=args.clean_standalone,
                dry_run=args.dry_run,
                python_cmd=args.python_cmd,
            )
    except Exception as exc:
        if args.json:
            print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        else:
            print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        action = result.get("action", "status")
        if args.status:
            state = "INSTALLED" if result["installed"] else "NOT INSTALLED"
            print(f"Speak to Learn Plugin: {state} ({result['target']})")
            print(
                f"  skill={result['has_skill']} hooks={result['has_hooks']} "
                f"rules={result['has_rules']} mcp={result['has_mcp']} logo={result['has_logo']}"
            )
        else:
            print(f"Speak to Learn Plugin ({action}): {result['target']}")
            if result.get("customization_link"):
                print(f"  Manage in Antigravity: {result['customization_link']}")
        dups = result.get("standalone_duplicates") or []
        if dups:
            print("  Note: standalone skill installation(s) still detected (pass --clean-standalone to consolidate):")
            for item in dups:
                print(f"    - [{item['scope']}] {item['path']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
