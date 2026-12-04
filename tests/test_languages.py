"""Language discovery and the container runner; none of these tests need Docker."""

import base64

import pytest

from lib.errors import AocError
from lib.registry import LANGUAGES, discover, get_language
from lib.runner import build_script, docker_command, image_name, parse_report
from lib.scaffold import create_solution


def test_python_keeps_its_key_and_folder(tmp_path):
    path = get_language("py").solution_path(2024, 5, tmp_path)
    assert path == tmp_path / "solutions" / "2024" / "python" / "day05.py"


@pytest.mark.parametrize("key", LANGUAGES)
def test_every_language_is_complete(tmp_path, key):
    language = get_language(key)
    assert (language.home / "Dockerfile").is_file()
    path, created = create_solution(2024, 5, tmp_path, lang=key)
    assert created and path == language.solution_path(2024, 5, tmp_path)
    assert "2024, day 5" in path.read_text()


def test_a_new_language_is_just_a_new_folder(tmp_path):
    home = tmp_path / "languages" / "ruby"
    home.mkdir(parents=True)
    (home / "language.toml").write_text('ext = "rb"\nrun = "ruby {src}"\n')
    (home / "Dockerfile").write_text("FROM ruby:slim\n")
    ruby = discover(tmp_path)["ruby"]
    assert ruby.solution_path(2024, 5, tmp_path).name == "day05.rb"
    assert image_name(ruby).startswith("aoc-ruby:")
    before = image_name(ruby)
    (home / "Dockerfile").write_text("FROM ruby:3\n")
    assert image_name(ruby) != before  # an edited Dockerfile is rebuilt


def test_unknown_language():
    with pytest.raises(AocError, match="Unknown language"):
        get_language("cobol-2077")


def test_compiled_languages_have_a_build_step():
    assert "go build" in build_script(get_language("go"), "/src/x.go", (1,))
    assert "javac" in build_script(get_language("java"), "/src/x.java", (1,))


@pytest.mark.parametrize("key", LANGUAGES)
def test_container_is_isolated(tmp_path, key):
    language = get_language(key)
    cmd = docker_command(language, "true", tmp_path)
    assert cmd[cmd.index("--network") + 1] == "none"
    cache, *mounts = [cmd[i + 1] for i, arg in enumerate(cmd) if arg == "-v"]
    assert cache == f"aoc-cache-{key}:/cache"
    assert all(mount.endswith(":ro") for mount in mounts)
    items = ["solutions", f"languages/{language.folder}", *language.mounts]
    assert mounts == [f"{tmp_path / item}:/work/{item}:ro" for item in items]


def test_parse_report():
    encoded = base64.b64encode(b"42\n").decode()
    report = parse_report(f"noise\n@@aoc build 1500000 -\n@@aoc 1 2000 {encoded}\n@@aoc 2 5 \n")
    assert report == {"build": (1.5, ""), "1": (0.002, "42"), "2": (0.000005, "")}
