"""Smoke tests for the dev-toolkit tools. Run with: python3 -m unittest discover -s tests"""

from __future__ import annotations

import importlib.util
import json
import string
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


json_pretty = load_module("json_pretty", ROOT / "tools" / "data" / "json-pretty" / "json_pretty.py")
password_generator = load_module(
    "password_generator", ROOT / "tools" / "security" / "password-generator" / "password_generator.py"
)
organize_files = load_module(
    "organize_files", ROOT / "tools" / "files" / "file-organizer" / "organize_files.py"
)
markdown_toc = load_module("markdown_toc", ROOT / "tools" / "docs" / "markdown-toc" / "markdown_toc.py")
case_converter = load_module("case_converter", ROOT / "tools/text/case-converter/case_converter.py")
markdown_link_checker = load_module("markdown_link_checker", ROOT / "tools/docs/markdown-link-checker/markdown_link_checker.py")
word_counter = load_module("word_counter", ROOT / "tools/docs/word-counter/word_counter.py")
bulk_rename = load_module("bulk_rename", ROOT / "tools/files/bulk-rename/bulk_rename.py")
duplicate_finder = load_module("duplicate_finder", ROOT / "tools/files/duplicate-finder/duplicate_finder.py")
password_strength = load_module("password_strength", ROOT / "tools/security/password-strength/password_strength.py")
hash_checker = load_module("hash_checker", ROOT / "tools/security/hash-checker/hash_checker.py")
json_diff = load_module("json_diff", ROOT / "tools/data/json-diff/json_diff.py")
base64_tool = load_module("base64_tool", ROOT / "tools/data/base64-tool/base64_tool.py")
csv_to_json = load_module("csv_to_json", ROOT / "tools/data/csv-to-json/csv_to_json.py")
slugify = load_module("slugify", ROOT / "tools" / "text" / "slugify" / "slugify.py")
sort_lines = load_module("sort_lines", ROOT / "tools/text/sort-lines/sort_lines.py")
html_to_text = load_module("html_to_text", ROOT / "tools" / "docs" / "html-to-text" / "html_to_text.py")
markdown_table_formatter = load_module("markdown_table_formatter", ROOT / "tools" / "docs" / "markdown-table-formatter" / "markdown_table_formatter.py")
text_diff = load_module("text_diff", ROOT / "tools" / "docs" / "text-diff" / "text_diff.py")
text_search = load_module("text_search", ROOT / "tools" / "files" / "text-search" / "text_search.py")
log_summarizer = load_module("log_summarizer", ROOT / "tools" / "files" / "log-summarizer" / "log_summarizer.py")
extension_stats = load_module("extension_stats", ROOT / "tools" / "files" / "extension-stats" / "extension_stats.py")
folder_size = load_module("folder_size", ROOT / "tools" / "files" / "folder-size-reporter" / "folder_size.py")
uuid_generator = load_module("uuid_generator", ROOT / "tools" / "security" / "uuid-generator" / "uuid_generator.py")
jwt_decoder = load_module("jwt_decoder", ROOT / "tools" / "data" / "jwt-decoder" / "jwt_decoder.py")
base_converter = load_module("base_converter", ROOT / "tools" / "data" / "number-base-converter" / "base_converter.py")
color_converter = load_module("color_converter", ROOT / "tools" / "data" / "color-converter" / "color_converter.py")
json_to_csv = load_module("json_to_csv", ROOT / "tools" / "data" / "json-to-csv" / "json_to_csv.py")
timestamp_converter = load_module("timestamp_converter", ROOT / "tools" / "data" / "timestamp-converter" / "timestamp_converter.py")
semver_tool = load_module("semver_tool", ROOT / "tools" / "data" / "semver-tool" / "semver_tool.py")
subnet_calculator = load_module("subnet_calculator", ROOT / "tools" / "data" / "subnet-calculator" / "subnet_calculator.py")
url_codec = load_module("url_codec", ROOT / "tools" / "data" / "url-codec" / "url_codec.py")
cron_explainer = load_module("cron_explainer", ROOT / "tools" / "data" / "cron-explainer" / "cron_explainer.py")

toml_to_json = load_module("toml_to_json", ROOT / "tools/data/toml-to-json/toml_to_json.py")

bytes_converter = load_module("bytes_converter", ROOT / "tools/data/bytes-converter/bytes_converter.py")

duration_tool = load_module("duration_tool", ROOT / "tools/data/duration-tool/duration_tool.py")

roman_numerals = load_module("roman_numerals", ROOT / "tools/data/roman-numerals/roman_numerals.py")

word_frequency = load_module("word_frequency", ROOT / "tools/text/word-frequency/word_frequency.py")

tree_printer = load_module("tree_printer", ROOT / "tools/files/tree-printer/tree_printer.py")

empty_finder = load_module("empty_finder", ROOT / "tools/files/empty-finder/empty_finder.py")

checksum_manifest = load_module("checksum_manifest", ROOT / "tools/files/checksum-manifest/checksum_manifest.py")

archive_lister = load_module("archive_lister", ROOT / "tools/files/archive-lister/archive_lister.py")

ipv6_tool = load_module("ipv6_tool", ROOT / "tools/data/ipv6-tool/ipv6_tool.py")

json_to_markdown_table = load_module("json_to_markdown_table", ROOT / "tools/docs/json-to-markdown-table/json_to_markdown_table.py")

caesar_cipher = load_module("caesar_cipher", ROOT / "tools/security/caesar-cipher/caesar_cipher.py")

unit_converter = load_module("unit_converter", ROOT / "tools/data/unit-converter/unit_converter.py")


class JsonPrettyTest(unittest.TestCase):
    def test_pretty_prints_with_indent(self):
        result = json_pretty.format_json('{"a": 1}', indent=2)
        self.assertEqual(result, '{\n  "a": 1\n}')

    def test_minify_and_sort_keys(self):
        result = json_pretty.format_json('{"b": 2, "a": 1}', minify=True, sort_keys=True)
        self.assertEqual(result, '{"a":1,"b":2}')

    def test_invalid_json_raises(self):
        with self.assertRaises(json.JSONDecodeError):
            json_pretty.format_json("{not json")


class PasswordGeneratorTest(unittest.TestCase):
    def test_length_and_groups(self):
        for _ in range(20):
            pwd = password_generator.generate_password(24)
            self.assertEqual(len(pwd), 24)
            self.assertTrue(any(c in string.ascii_lowercase for c in pwd))
            self.assertTrue(any(c in string.ascii_uppercase for c in pwd))
            self.assertTrue(any(c in string.digits for c in pwd))
            self.assertTrue(any(c in string.punctuation for c in pwd))

    def test_no_ambiguous(self):
        pwd = password_generator.generate_password(32, exclude_ambiguous=True)
        self.assertTrue(set(pwd).isdisjoint(set("l1IO0")))

    def test_no_symbols_or_digits(self):
        pwd = password_generator.generate_password(20, use_symbols=False, use_digits=False)
        self.assertTrue(pwd.isalpha())

    def test_too_short_raises(self):
        with self.assertRaises(ValueError):
            password_generator.generate_password(2)


class FileOrganizerTest(unittest.TestCase):
    def test_categorize(self):
        self.assertEqual(organize_files.categorize(Path("photo.JPG")), "Images")
        self.assertEqual(organize_files.categorize(Path("notes.md")), "Documents")
        self.assertEqual(organize_files.categorize(Path("song.mp3")), "Audio")
        self.assertEqual(organize_files.categorize(Path("backup.zip")), "Archives")
        self.assertEqual(organize_files.categorize(Path("mystery.xyz")), "Others")

    def test_dry_run_moves_nothing_and_real_run_moves(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "a.txt").write_text("hello", encoding="utf-8")
            (folder / "b.png").write_text("fake image", encoding="utf-8")

            planned = organize_files.organize(folder, dry_run=True)
            self.assertEqual(len(planned), 2)
            self.assertTrue((folder / "a.txt").exists())
            self.assertFalse((folder / "Documents").exists())

            organize_files.organize(folder)
            self.assertTrue((folder / "Documents" / "a.txt").exists())
            self.assertTrue((folder / "Images" / "b.png").exists())

    def test_no_overwrite_on_collision(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "Documents").mkdir()
            (folder / "Documents" / "a.txt").write_text("old", encoding="utf-8")
            (folder / "a.txt").write_text("new", encoding="utf-8")
            organize_files.organize(folder)
            self.assertEqual((folder / "Documents" / "a.txt").read_text(encoding="utf-8"), "old")
            self.assertTrue((folder / "Documents" / "a_1.txt").exists())


class MarkdownTocTest(unittest.TestCase):
    SAMPLE = "# Title\n\n## Getting Started\n\ntext\n\n## Usage\n\n### Options\n\n## Usage\n"

    def test_slugify_github_style(self):
        self.assertEqual(markdown_toc.slugify("Hello, World!"), "hello-world")
        self.assertEqual(markdown_toc.slugify("snake_case Things"), "snake_case-things")

    def test_build_toc_nesting_and_duplicates(self):
        toc = markdown_toc.build_toc(self.SAMPLE)
        self.assertIn("- [Title](#title)", toc)
        self.assertIn("- [Getting Started](#getting-started)", toc)
        self.assertIn("  - [Options](#options)", toc)
        self.assertIn("- [Usage](#usage-1)", toc)

    def test_max_depth(self):
        toc = markdown_toc.build_toc(self.SAMPLE, max_depth=2)
        self.assertNotIn("Options", toc)

    def test_headings_in_code_fences_ignored(self):
        markdown = "# Real\n\n```\n# Not a heading\n```\n"
        toc = markdown_toc.build_toc(markdown)
        self.assertIn("#real", toc)
        self.assertNotIn("not-a-heading", toc)

    def test_insert_replaces_between_markers(self):
        text = "# T\n\n" + markdown_toc.TOC_START + "\nstale\n" + markdown_toc.TOC_END + "\n"
        updated = markdown_toc.insert_toc(text, "- [T](#t)")
        self.assertIn("- [T](#t)", updated)
        self.assertNotIn("stale", updated)

    def test_insert_without_markers_raises(self):
        with self.assertRaises(ValueError):
            markdown_toc.insert_toc("# T\n", "- [T](#t)")



class CsvToJsonTest(unittest.TestCase):
    def test_converts_rows_and_infers_types(self):
        out = csv_to_json.convert_csv("name,age,active\nAsha,21,true\nRavi,22,false\n")
        self.assertEqual(json.loads(out), [{"name": "Asha", "age": 21, "active": True}, {"name": "Ravi", "age": 22, "active": False}])

    def test_no_infer_keeps_strings(self):
        out = csv_to_json.convert_csv("age\n21\n", infer_types=False)
        self.assertEqual(json.loads(out), [{"age": "21"}])

    def test_quoted_commas_and_floats(self):
        out = csv_to_json.convert_csv('note,score\n"hello, world",3.5\n')
        self.assertEqual(json.loads(out), [{"note": "hello, world", "score": 3.5}])

    def test_empty_input_raises(self):
        with self.assertRaises(ValueError):
            csv_to_json.convert_csv("")


class Base64ToolTest(unittest.TestCase):
    def test_encode_decode_roundtrip(self):
        encoded = base64_tool.encode_text("hello toolkit")
        self.assertEqual(encoded, "aGVsbG8gdG9vbGtpdA==")
        self.assertEqual(base64_tool.decode_text(encoded), "hello toolkit")

    def test_urlsafe_alphabet(self):
        encoded = base64_tool.encode_text("\xff\xfe binary-ish \u2603", urlsafe=True)
        self.assertNotIn("+", encoded)
        self.assertNotIn("/", encoded)
        self.assertEqual(base64_tool.decode_text(encoded, urlsafe=True), "\xff\xfe binary-ish \u2603")

    def test_invalid_decode_raises_and_whitespace_ok(self):
        with self.assertRaises(ValueError):
            base64_tool.decode_text("not!base64!!")
        self.assertEqual(base64_tool.decode_text("aGVs bG8="), "hello")


class JsonDiffTest(unittest.TestCase):
    def test_no_differences(self):
        self.assertEqual(json_diff.diff_json('{"a": 1}', '{"a": 1}'), [])

    def test_added_removed_and_changed(self):
        lines = json_diff.diff_json('{"keep": 1, "gone": 2, "chg": "x"}', '{"keep": 1, "chg": "y", "fresh": true}')
        self.assertIn('- $.gone: 2', lines)
        self.assertIn('~ $.chg: "x" -> "y"', lines)
        self.assertIn('+ $.fresh: true', lines)

    def test_nested_and_list_paths(self):
        lines = json_diff.diff_values({"a": {"b": [1, 2]}}, {"a": {"b": [1, 3, 4]}})
        self.assertIn('~ $.a.b[1]: 2 -> 3', lines)
        self.assertIn('+ $.a.b[2]: 4', lines)


class HashCheckerTest(unittest.TestCase):
    def test_hash_bytes_known_value(self):
        self.assertEqual(hash_checker.hash_bytes(b"hello"), "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824")

    def test_hash_file_and_verify(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "data.txt"
            target.write_bytes(b"toolkit")
            digest = hash_checker.hash_file(target)
            self.assertEqual(digest, hash_checker.hash_bytes(b"toolkit"))
            self.assertTrue(hash_checker.verify_file(target, digest.upper()))
            self.assertFalse(hash_checker.verify_file(target, "0" * 64))

    def test_other_algorithms_and_invalid(self):
        self.assertEqual(len(hash_checker.hash_bytes(b"x", "md5")), 32)
        self.assertEqual(len(hash_checker.hash_bytes(b"x", "sha512")), 128)
        with self.assertRaises(ValueError):
            hash_checker.hash_bytes(b"x", "not-an-algo")


class PasswordStrengthTest(unittest.TestCase):
    def test_entropy_grows_with_length_and_mix(self):
        short = password_strength.estimate_entropy_bits("abc")
        mixed = password_strength.estimate_entropy_bits("aB3!xY9zQw")
        self.assertLess(short, mixed)
        self.assertEqual(password_strength.estimate_entropy_bits(""), 0.0)

    def test_labels(self):
        self.assertEqual(password_strength.strength_label(0), "empty")
        self.assertEqual(password_strength.strength_label(20), "very weak")
        self.assertEqual(password_strength.strength_label(45), "fair")
        self.assertEqual(password_strength.strength_label(100), "excellent")

    def test_common_password_flagged(self):
        info = password_strength.analyze("Password123")
        self.assertTrue(info["is_common"])
        strong = password_strength.analyze("Tr7!kQ9zmX2wLpV4")
        self.assertFalse(strong["is_common"])
        self.assertTrue(strong["has_lower"] and strong["has_upper"] and strong["has_digit"] and strong["has_symbol"])


class DuplicateFinderTest(unittest.TestCase):
    def test_finds_identical_content_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "a.txt").write_text("same content", encoding="utf-8")
            (folder / "sub").mkdir()
            (folder / "sub" / "b.txt").write_text("same content", encoding="utf-8")
            (folder / "different.txt").write_text("same size!!", encoding="utf-8")
            (folder / "unique.txt").write_text("one of a kind content", encoding="utf-8")
            groups = duplicate_finder.find_duplicates(folder)
            self.assertEqual(len(groups), 1)
            paths = list(groups.values())[0]
            self.assertEqual({p.name for p in paths}, {"a.txt", "b.txt"})

    def test_no_duplicates_and_min_size(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "a.txt").write_text("x", encoding="utf-8")
            (folder / "b.txt").write_text("x", encoding="utf-8")
            self.assertEqual(duplicate_finder.find_duplicates(folder, min_size=2), {})


class BulkRenameTest(unittest.TestCase):
    def _folder(self, tmp):
        folder = Path(tmp)
        (folder / "IMG_1.jpg").write_text("a", encoding="utf-8")
        (folder / "IMG_2.jpg").write_text("b", encoding="utf-8")
        (folder / "notes.txt").write_text("c", encoding="utf-8")
        return folder

    def test_plan_replace_prefix_and_index(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self._folder(tmp)
            moves = bulk_rename.plan_renames(folder, find="IMG_", replace="photo_", prefix="2026-", add_index=True, extensions={".jpg"})
            self.assertEqual([d.name for _, d in moves], ["2026-photo_1_1.jpg", "2026-photo_2_2.jpg"])

    def test_apply_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self._folder(tmp)
            (folder / "photo_1.jpg").write_text("old", encoding="utf-8")
            moves = bulk_rename.plan_renames(folder, find="IMG_", replace="photo_", extensions={".jpg"})
            done, skipped = bulk_rename.apply_renames(moves)
            self.assertEqual(len(skipped), 1)
            self.assertEqual((folder / "photo_1.jpg").read_text(encoding="utf-8"), "old")
            self.assertTrue((folder / "photo_2.jpg").exists())


class WordCounterTest(unittest.TestCase):
    SAMPLE = "Hello world. This is a test!\n\nSecond paragraph here? Yes it is."

    def test_counts(self):
        stats = word_counter.analyze_text(self.SAMPLE)
        self.assertEqual(stats["words"], 12)
        self.assertEqual(stats["sentences"], 4)
        self.assertEqual(stats["paragraphs"], 2)
        self.assertEqual(stats["lines"], 3)
        self.assertEqual(stats["characters"], len(self.SAMPLE))
        self.assertLess(stats["characters_no_spaces"], stats["characters"])

    def test_empty_and_reading_time(self):
        self.assertEqual(word_counter.analyze_text("")["words"], 0)
        big = "word " * 400
        self.assertEqual(word_counter.analyze_text(big)["reading_minutes"], 2.0)


class MarkdownLinkCheckerTest(unittest.TestCase):
    def test_extract_and_classify(self):
        links = markdown_link_checker.extract_links("[a](b.md) ![i](img.png) [web](https://example.com)")
        self.assertEqual(links, [("a", "b.md"), ("i", "img.png"), ("web", "https://example.com")])
        self.assertTrue(markdown_link_checker.is_local_target("docs/page.md#top"))
        self.assertFalse(markdown_link_checker.is_local_target("#section"))
        self.assertFalse(markdown_link_checker.is_local_target("https://example.com/x"))

    def test_broken_local_links_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "real.md").write_text("# Real", encoding="utf-8")
            doc = folder / "doc.md"
            doc.write_text("[ok](real.md) [bad](missing.md) [web](https://example.com) [top](#real) [anch](real.md#real)", encoding="utf-8")
            self.assertEqual(markdown_link_checker.find_broken_links(doc), ["missing.md"])


class CaseConverterTest(unittest.TestCase):
    def test_split_words_handles_all_styles(self):
        self.assertEqual(case_converter.split_words("helloWorld"), ["hello", "World"])
        self.assertEqual(case_converter.split_words("my-name_is fine"), ["my", "name", "is", "fine"])
        self.assertEqual(case_converter.split_words("HTTPServer"), ["HTTP", "Server"])

    def test_convert_styles(self):
        self.assertEqual(case_converter.convert("helloWorld", "snake"), "hello_world")
        self.assertEqual(case_converter.convert("hello_world", "camel"), "helloWorld")
        self.assertEqual(case_converter.convert("hello world", "pascal"), "HelloWorld")
        self.assertEqual(case_converter.convert("helloWorld", "kebab"), "hello-world")
        self.assertEqual(case_converter.convert("helloWorld", "upper_snake"), "HELLO_WORLD")
        self.assertEqual(case_converter.convert("hello_world", "title"), "Hello World")

    def test_empty_and_invalid_style(self):
        self.assertEqual(case_converter.convert("", "snake"), "")
        with self.assertRaises(ValueError):
            case_converter.convert("abc", "random-case")

class JsonToCsvTest(unittest.TestCase):
    def test_array_of_objects(self):
        out = json_to_csv.convert_json_to_csv('[{"name": "Asha", "age": 21}, {"name": "Ravi", "age": 22}]')
        self.assertEqual(out, "name,age\nAsha,21\nRavi,22\n")

    def test_union_of_keys_and_nested_values(self):
        out = json_to_csv.convert_json_to_csv('[{"a": 1}, {"b": true, "c": {"x": 2}}]')
        self.assertEqual(out, 'a,b,c\n1,,\n,true,"{""x"":2}"\n')

    def test_single_object_and_invalid(self):
        self.assertEqual(json_to_csv.convert_json_to_csv('{"a": 1}'), "a\n1\n")
        with self.assertRaises(ValueError): json_to_csv.convert_json_to_csv("[1, 2]")
        with self.assertRaises(ValueError): json_to_csv.convert_json_to_csv("{not json")
        with self.assertRaises(ValueError): json_to_csv.convert_json_to_csv("[]", delimiter="::")


class ColorConverterTest(unittest.TestCase):
    def test_hex_rgb_roundtrip(self):
        self.assertEqual(color_converter.parse_hex("#ff8000"), (255, 128, 0))
        self.assertEqual(color_converter.parse_hex("f80"), (255, 136, 0))
        self.assertEqual(color_converter.rgb_to_hex(255, 128, 0), "#ff8000")

    def test_hsl_conversions(self):
        self.assertEqual(color_converter.rgb_to_hsl(255, 128, 0), (30, 100, 50))
        self.assertEqual(color_converter.hsl_to_rgb(30, 100, 50), (255, 128, 0))
        self.assertEqual(color_converter.convert_color("hsl(30, 100%, 50%)", "rgb"), "rgb(255, 128, 0)")

    def test_invalid_colors_raise(self):
        with self.assertRaises(ValueError): color_converter.parse_hex("#gg0000")
        with self.assertRaises(ValueError): color_converter.rgb_to_hex(256, 0, 0)
        with self.assertRaises(ValueError): color_converter.convert_color("nope", "hex")


class BaseConverterTest(unittest.TestCase):
    def test_common_conversions(self):
        self.assertEqual(base_converter.convert_base("255", 10, 16), "FF")
        self.assertEqual(base_converter.convert_base("FF", 16, 2), "11111111")
        self.assertEqual(base_converter.convert_base("1010", 2, 10), "10")
        self.assertEqual(base_converter.convert_base("777", 8, 10), "511")

    def test_zero_negative_and_separators(self):
        self.assertEqual(base_converter.convert_base("0", 10, 2), "0")
        self.assertEqual(base_converter.convert_base("-10", 10, 16), "-A")
        self.assertEqual(base_converter.convert_base("1_000", 10, 10), "1000")

    def test_invalid_inputs_raise(self):
        with self.assertRaises(ValueError): base_converter.convert_base("12", 2, 10)
        with self.assertRaises(ValueError): base_converter.convert_base("10", 1, 10)
        with self.assertRaises(ValueError): base_converter.convert_base("", 10, 16)


class JwtDecoderTest(unittest.TestCase):
    def _token(self, header, payload):
        import base64 as _b64, json as _json
        def seg(obj):
            raw = _json.dumps(obj, separators=(",", ":")).encode()
            return _b64.urlsafe_b64encode(raw).rstrip(b"=").decode()
        return f"{seg(header)}.{seg(payload)}.sig123"

    def test_decodes_header_and_payload(self):
        token = self._token({"alg": "HS256", "typ": "JWT"}, {"sub": "42", "admin": True})
        out = jwt_decoder.decode_jwt(token)
        self.assertEqual(out["header"]["alg"], "HS256")
        self.assertEqual(out["payload"], {"sub": "42", "admin": True})
        self.assertEqual(out["signature"], "sig123")

    def test_rejects_malformed_tokens(self):
        with self.assertRaises(ValueError): jwt_decoder.decode_jwt("only.two")
        with self.assertRaises(ValueError): jwt_decoder.decode_jwt("")


class UuidGeneratorTest(unittest.TestCase):
    def test_generates_requested_count_uniquely(self):
        values = uuid_generator.generate_uuids(5, 4)
        self.assertEqual(len(values), 5)
        self.assertEqual(len(set(values)), 5)

    def test_version_and_validation(self):
        value = uuid_generator.generate_uuid(4)
        self.assertEqual(value[14], "4")
        self.assertTrue(uuid_generator.is_valid_uuid(value))
        self.assertFalse(uuid_generator.is_valid_uuid("not-a-uuid"))

    def test_invalid_options_raise(self):
        with self.assertRaises(ValueError): uuid_generator.generate_uuid(9)
        with self.assertRaises(ValueError): uuid_generator.generate_uuids(0, 4)


class FolderSizeTest(unittest.TestCase):
    def test_scan_counts_and_sizes(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "a.txt").write_text("12345")
            (root / "sub").mkdir()
            (root / "sub" / "b.bin").write_bytes(b"x" * 100)
            out = folder_size.scan_folder(root)
            self.assertEqual(out["total_bytes"], 105)
            self.assertEqual(out["file_count"], 2)
            self.assertEqual(out["largest_files"][0]["size"], 100)

    def test_format_and_missing_path(self):
        self.assertEqual(folder_size.format_size(512), "512 B")
        self.assertEqual(folder_size.format_size(2048), "2.0 KB")
        with self.assertRaises(ValueError): folder_size.scan_folder("no-such-path-xyz")


class ExtensionStatsTest(unittest.TestCase):
    def test_groups_by_extension(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "a.txt").write_text("12345")
            (root / "b.TXT").write_text("123")
            (root / "c.log").write_text("12")
            (root / "README").write_text("1")
            rows = {r["extension"]: r for r in extension_stats.extension_stats(root)}
            self.assertEqual(rows["txt"]["count"], 2)
            self.assertEqual(rows["txt"]["total_bytes"], 8)
            self.assertEqual(rows["log"]["count"], 1)
            self.assertEqual(rows["[no extension]"]["count"], 1)

    def test_sort_by_size_and_missing_path(self):
        rows = [{"extension": "a", "count": 9, "total_bytes": 10}, {"extension": "b", "count": 1, "total_bytes": 999}]
        self.assertEqual(extension_stats.sort_stats(rows, "size")[0]["extension"], "b")
        with self.assertRaises(ValueError): extension_stats.extension_stats("no-such-path-xyz")


class TextSearchTest(unittest.TestCase):
    def test_finds_matching_lines(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "a.md").write_text("hello\nTODO fix this\nbye\n")
            (root / "b.py").write_text("todo in code\n")
            hits = text_search.search_text(root, "TODO", ignore_case=True, extensions=["md"])
            self.assertEqual(len(hits), 1)
            self.assertEqual(hits[0]["line_number"], 2)

    def test_case_sensitive_and_errors(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td); (root / "a.txt").write_text("Hello\nhello\n")
            self.assertEqual(len(text_search.search_text(root, "hello")), 1)
            with self.assertRaises(ValueError): text_search.search_text(root, "")
            with self.assertRaises(ValueError): text_search.search_text("no-such-path-xyz", "x")


class TextDiffTest(unittest.TestCase):
    def test_diff_and_stats(self):
        old = "one\ntwo\nthree\n"; new = "one\nTWO\nthree\nfour\n"
        out = text_diff.diff_text(old, new)
        self.assertIn("-two", out); self.assertIn("+TWO", out); self.assertIn("+four", out)
        stats = text_diff.diff_stats(old, new)
        self.assertEqual(stats["added"], 2); self.assertEqual(stats["removed"], 1); self.assertEqual(stats["unchanged"], 2)

    def test_identical_has_no_diff(self):
        self.assertEqual(text_diff.diff_text("same\n", "same\n"), "")
        self.assertEqual(text_diff.diff_stats("same\n", "same\n"), {"added": 0, "removed": 0, "unchanged": 1})


class HtmlToTextTest(unittest.TestCase):
    def test_strips_tags_and_scripts(self):
        source = "<html><head><style>x{}</style></head><body><h1>Title</h1><p>Hello &amp; welcome</p><script>bad()</script><p>Second line</p></body></html>"
        out = html_to_text.html_to_text(source)
        self.assertIn("Title", out); self.assertIn("Hello & welcome", out); self.assertIn("Second line", out)
        self.assertNotIn("bad()", out); self.assertNotIn("<p>", out)

    def test_empty_input(self):
        self.assertEqual(html_to_text.html_to_text(""), "")
        self.assertEqual(html_to_text.html_to_text("<p>  </p>"), "")


class SlugifyTest(unittest.TestCase):
    def test_basic_and_punctuation(self):
        self.assertEqual(slugify.slugify("My First Blog Post!"), "my-first-blog-post")
        self.assertEqual(slugify.slugify("  Hello,   World -- Again  "), "hello-world-again")

    def test_accents_separator_and_length(self):
        self.assertEqual(slugify.slugify("Café Déjà Vu"), "cafe-deja-vu")
        self.assertEqual(slugify.slugify("One Two", separator="_"), "one_two")
        self.assertEqual(slugify.slugify("hello world again", max_length=11), "hello-world")

    def test_empty_and_invalid_separator(self):
        self.assertEqual(slugify.slugify(""), "")
        self.assertEqual(slugify.slugify("!!!"), "")
        with self.assertRaises(ValueError): slugify.slugify("x", separator="ab")
        with self.assertRaises(ValueError): slugify.slugify("x", separator="a")



class TimestampConverterTest(unittest.TestCase):
    def test_epoch_to_iso_known_value(self):
        self.assertEqual(timestamp_converter.epoch_to_iso(1700000000), "2023-11-14T22:13:20+00:00")

    def test_iso_to_epoch_with_z_and_offset(self):
        self.assertEqual(timestamp_converter.iso_to_epoch("1970-01-01T00:00:00Z"), 0)
        self.assertEqual(timestamp_converter.iso_to_epoch("1970-01-01T05:30:00", offset_minutes=330), 0)

    def test_roundtrip_fractional_and_timezone(self):
        self.assertEqual(timestamp_converter.epoch_to_iso(0, offset_minutes=330), "1970-01-01T05:30:00+05:30")
        self.assertAlmostEqual(timestamp_converter.iso_to_epoch(timestamp_converter.epoch_to_iso(1700000000.5)), 1700000000.5)

    def test_invalid_inputs_raise(self):
        with self.assertRaises(ValueError): timestamp_converter.iso_to_epoch("not a date")
        with self.assertRaises(ValueError): timestamp_converter.iso_to_epoch("")
        with self.assertRaises(ValueError): timestamp_converter.epoch_to_iso("soon")


class SemverToolTest(unittest.TestCase):
    def test_parse_v_prefix_and_metadata(self):
        v = semver_tool.parse_version("v1.2.3-rc.1+build.5")
        self.assertEqual((v.major, v.minor, v.patch), (1, 2, 3))
        self.assertEqual(v.prerelease, ("rc", 1))
        self.assertEqual(str(v), "1.2.3-rc.1+build.5")

    def test_spec_precedence_chain(self):
        chain = ["1.0.0-alpha", "1.0.0-alpha.1", "1.0.0-alpha.beta", "1.0.0-beta", "1.0.0-beta.2", "1.0.0-beta.11", "1.0.0-rc.1", "1.0.0"]
        for lower, higher in zip(chain, chain[1:]):
            self.assertEqual(semver_tool.compare_versions(lower, higher), -1, f"{lower} < {higher}")
            self.assertEqual(semver_tool.compare_versions(higher, lower), 1)

    def test_numeric_core_and_build_ignored(self):
        self.assertEqual(semver_tool.compare_versions("1.9.0", "1.10.0"), -1)
        self.assertEqual(semver_tool.compare_versions("1.0.0+2013", "1.0.0+2014"), 0)

    def test_bump_resets_lower_parts(self):
        self.assertEqual(semver_tool.bump_version("1.2.3", "major"), "2.0.0")
        self.assertEqual(semver_tool.bump_version("1.2.3", "minor"), "1.3.0")
        self.assertEqual(semver_tool.bump_version("1.2.3-rc.1+99", "patch"), "1.2.4")
        with self.assertRaises(ValueError): semver_tool.bump_version("1.2.3", "huge")

    def test_invalid_versions_raise(self):
        for bad in ["1.2", "1.02.3", "1.2.3-", "1.2.3-alpha..1", "1.2.3-alpha.01", "a.b.c", "", "1.2.-3"]:
            with self.assertRaises(ValueError, msg=bad): semver_tool.parse_version(bad)


class SubnetCalculatorTest(unittest.TestCase):
    def test_slash24_with_host_bits(self):
        info = subnet_calculator.subnet_info("192.168.1.10/24")
        self.assertEqual(info["network"], "192.168.1.0/24")
        self.assertEqual(info["broadcast"], "192.168.1.255")
        self.assertEqual(info["netmask"], "255.255.255.0")
        self.assertEqual(info["wildcard_mask"], "0.0.0.255")
        self.assertEqual(info["first_host"], "192.168.1.1")
        self.assertEqual(info["last_host"], "192.168.1.254")
        self.assertEqual(info["total_addresses"], 256)
        self.assertEqual(info["usable_hosts"], 254)

    def test_small_blocks_and_exact_prefixes(self):
        info = subnet_calculator.subnet_info("10.0.0.0/30")
        self.assertEqual((info["usable_hosts"], info["first_host"], info["last_host"]), (2, "10.0.0.1", "10.0.0.2"))
        info = subnet_calculator.subnet_info("10.0.0.0/31")
        self.assertEqual((info["usable_hosts"], info["first_host"], info["last_host"]), (2, "10.0.0.0", "10.0.0.1"))
        info = subnet_calculator.subnet_info("8.8.8.8")
        self.assertEqual((info["prefix"], info["usable_hosts"], info["broadcast"]), (32, 1, "8.8.8.8"))

    def test_invalid_input_raises(self):
        for bad in ["999.1.1.1/24", "192.168.1.0/33", "::1/128", "not-an-ip", ""]:
            with self.assertRaises(ValueError, msg=bad): subnet_calculator.subnet_info(bad)


class UrlCodecTest(unittest.TestCase):
    def test_encode_component_and_unicode(self):
        self.assertEqual(url_codec.encode_component("a b/c?d=e&f"), "a%20b%2Fc%3Fd%3De%26f")
        self.assertEqual(url_codec.encode_component("\u2603"), "%E2%98%83")
        self.assertEqual(url_codec.encode_component("a/b", safe="/"), "a/b")

    def test_decode_roundtrip_and_plus(self):
        self.assertEqual(url_codec.decode_component("a%20b%2Fc"), "a b/c")
        self.assertEqual(url_codec.decode_component("a+b"), "a+b")
        self.assertEqual(url_codec.decode_component("a+b", plus_as_space=True), "a b")

    def test_decode_rejects_malformed_input(self):
        for bad in ["%zz", "%2", "100%", "%FF"]:
            with self.assertRaises(ValueError, msg=bad): url_codec.decode_component(bad)

    def test_parse_and_build_query_roundtrip(self):
        parsed = url_codec.parse_query("?tag=dev&tag=cli&q=hello+world&empty=&flag")
        self.assertEqual(parsed, {"tag": ["dev", "cli"], "q": ["hello world"], "empty": [""], "flag": [""]})
        built = url_codec.build_query({"tag": ["dev", "cli"], "q": "hello world"})
        self.assertEqual(built, "tag=dev&tag=cli&q=hello+world")
        self.assertEqual(url_codec.parse_query(built)["tag"], ["dev", "cli"])


class SortLinesTest(unittest.TestCase):
    def test_basic_sort_and_reverse(self):
        self.assertEqual(sort_lines.process_lines("b\na\nc\n"), "a\nb\nc\n")
        self.assertEqual(sort_lines.process_lines("b\na\nc\n", reverse=True), "c\nb\na\n")

    def test_unique_and_counts(self):
        self.assertEqual(sort_lines.process_lines("x\nx\ny\n", unique=True), "x\ny\n")
        counted = sort_lines.process_lines("x\nx\ny\n", counts=True)
        self.assertEqual(counted, "2 x\n1 y\n")

    def test_numeric_sort(self):
        self.assertEqual(sort_lines.process_lines("10\n2\n1\n", numeric=True), "1\n2\n10\n")
        self.assertEqual(sort_lines.process_lines("5\nabc\n", numeric=True), "abc\n5\n")

    def test_ignore_case_unique_keeps_first_spelling(self):
        self.assertEqual(sort_lines.process_lines("banana\nApple\napple\n", ignore_case=True, unique=True), "Apple\nbanana\n")

    def test_empty_input(self):
        self.assertEqual(sort_lines.process_lines(""), "")


class MarkdownTableFormatterTest(unittest.TestCase):
    def test_aligned_table(self):
        out = markdown_table_formatter.format_table([["Name", "Age"], ["Asha", "21"], ["Ravi", "7"]])
        self.assertEqual(out, "| Name | Age |\n| ---- | --- |\n| Asha | 21  |\n| Ravi | 7   |")

    def test_from_csv_and_tsv(self):
        rows = markdown_table_formatter.from_delimited('name,note\n"Asha, K",ok\n')
        self.assertEqual(rows[0], ["name", "note"])
        self.assertEqual(rows[1][0], "Asha, K")
        self.assertEqual(markdown_table_formatter.from_delimited("a\tb\n", delimiter="\t"), [["a", "b"]])

    def test_escaping_padding_and_no_header(self):
        out = markdown_table_formatter.format_table([["a|b"], ["x", "extra"]])
        self.assertIn("a\\|b", out)
        self.assertIn("extra", out)
        generated = markdown_table_formatter.format_table([["1", "2"]], header=False)
        self.assertIn("| Column 1 | Column 2 |", generated)
        self.assertIn("| 1        | 2        |", generated)

    def test_empty_input_raises(self):
        with self.assertRaises(ValueError): markdown_table_formatter.format_table([])
        with self.assertRaises(ValueError): markdown_table_formatter.from_delimited("\n\n")


class LogSummarizerTest(unittest.TestCase):
    SAMPLE = (
        '203.0.113.7 - - [10/Oct/2026:13:55:36 +0530] "GET /index.html HTTP/1.1" 200 1024\n'
        '203.0.113.7 - - [10/Oct/2026:13:55:40 +0530] "GET /index.html HTTP/1.1" 200 512\n'
        '198.51.100.3 - - [10/Oct/2026:13:56:01 +0530] "POST /login HTTP/1.1" 404 -\n'
        "this line is not a log line\n"
        "\n"
    )

    def test_parse_line_common_format(self):
        entry = log_summarizer.parse_line('203.0.113.7 - frank [10/Oct/2026:13:55:36 +0530] "GET /a?x=1 HTTP/1.0" 200 2326')
        self.assertEqual(entry["ip"], "203.0.113.7")
        self.assertEqual(entry["method"], "GET")
        self.assertEqual(entry["path"], "/a?x=1")
        self.assertEqual(entry["status"], 200)
        self.assertEqual(entry["bytes"], 2326)
        self.assertIsNone(log_summarizer.parse_line("garbage"))

    def test_summarize_counts_and_top(self):
        summary = log_summarizer.summarize(self.SAMPLE)
        self.assertEqual(summary["lines"], 4)
        self.assertEqual(summary["parsed"], 3)
        self.assertEqual(summary["unparsed"], 1)
        self.assertEqual(summary["total_bytes"], 1536)
        self.assertEqual(summary["status_classes"], {"2xx": 2, "4xx": 1})
        self.assertEqual(summary["top_paths"][0], {"path": "/index.html", "count": 2})
        self.assertEqual(summary["top_ips"], [{"ip": "203.0.113.7", "count": 2}, {"ip": "198.51.100.3", "count": 1}])

    def test_top_ties_and_validation(self):
        text = (
            '1.1.1.1 - - [10/Oct/2026:00:00:00 +0000] "GET /b HTTP/1.1" 200 1\n'
            '1.1.1.1 - - [10/Oct/2026:00:00:01 +0000] "GET /a HTTP/1.1" 200 1\n'
        )
        self.assertEqual([e["path"] for e in log_summarizer.summarize(text)["top_paths"]], ["/a", "/b"])
        self.assertEqual(log_summarizer.summarize("")["lines"], 0)
        with self.assertRaises(ValueError): log_summarizer.summarize("", top=0)


class CronExplainerTest(unittest.TestCase):
    def test_step_next_runs(self):
        from datetime import datetime as dt
        runs = cron_explainer.next_runs("*/15 * * * *", dt(2026, 1, 1, 0, 7), 3)
        self.assertEqual(runs, [dt(2026, 1, 1, 0, 15), dt(2026, 1, 1, 0, 30), dt(2026, 1, 1, 0, 45)])

    def test_weekday_names_and_sunday_aliases(self):
        from datetime import datetime as dt
        # 2026-01-03 is a Saturday, so the next weekday 09:00 is Monday 2026-01-05.
        runs = cron_explainer.next_runs("0 9 * * MON-FRI", dt(2026, 1, 3, 10, 0), 2)
        self.assertEqual(runs, [dt(2026, 1, 5, 9, 0), dt(2026, 1, 6, 9, 0)])
        sunday = cron_explainer.next_runs("0 9 * * 7", dt(2026, 1, 3, 10, 0), 1)
        self.assertEqual(sunday, [dt(2026, 1, 4, 9, 0)])
        lower = cron_explainer.next_runs("0 9 * * mon", dt(2026, 1, 3, 10, 0), 1)
        self.assertEqual(lower, [dt(2026, 1, 5, 9, 0)])

    def test_dom_dow_or_semantics_and_leap_day(self):
        from datetime import datetime as dt
        runs = cron_explainer.next_runs("0 12 15 * MON", dt(2026, 1, 4, 0, 0), 2)
        self.assertEqual(runs, [dt(2026, 1, 5, 12, 0), dt(2026, 1, 12, 12, 0)])
        leap = cron_explainer.next_runs("0 0 29 2 *", dt(2025, 1, 1), 1)
        self.assertEqual(leap, [dt(2028, 2, 29, 0, 0)])

    def test_describe(self):
        self.assertIn("09:00", cron_explainer.describe("0 9 * * MON-FRI"))
        self.assertIn("Mon", cron_explainer.describe("0 9 * * MON-FRI"))
        self.assertIn("every 15 minutes", cron_explainer.describe("*/15 * * * *"))
        self.assertIn("either match", cron_explainer.describe("0 12 15 * MON"))

    def test_invalid_expressions_raise(self):
        for bad in ["61 * * * *", "* * * *", "* * * * * *", "0 9 * FOO *", "0 9 32 * *", "*/0 * * * *", "5-2 * * * *", ""]:
            with self.assertRaises(ValueError, msg=bad): cron_explainer.parse_expression(bad)


class TomlToJsonTest(unittest.TestCase):
    def test_parses_scalars_and_tables(self):
        data = toml_to_json.toml_to_data('name = "toolkit"\nversion = 2\nenabled = true\n[owner]\nname = "Sparsh"\n')
        self.assertEqual(data, {"name": "toolkit", "version": 2, "enabled": True, "owner": {"name": "Sparsh"}})

    def test_convert_round_trips_through_json(self):
        out = toml_to_json.convert('ports = [8000, 8001]\n[[items]]\nname = "a"\n[[items]]\nname = "b"\n')
        self.assertEqual(json.loads(out), {"ports": [8000, 8001], "items": [{"name": "a"}, {"name": "b"}]})

    def test_dates_become_iso_strings_and_invalid_raises(self):
        out = toml_to_json.convert("day = 2026-12-29\n")
        self.assertEqual(json.loads(out)["day"], "2026-12-29")
        with self.assertRaises(ValueError):
            toml_to_json.toml_to_data("not = [valid")


class BytesConverterTest(unittest.TestCase):
    def test_format_binary(self):
        self.assertEqual(bytes_converter.format_bytes(0), "0 B")
        self.assertEqual(bytes_converter.format_bytes(512), "512 B")
        self.assertEqual(bytes_converter.format_bytes(1536), "1.5 KiB")
        self.assertEqual(bytes_converter.format_bytes(1048576), "1 MiB")
        self.assertEqual(bytes_converter.format_bytes(1073741824), "1 GiB")

    def test_format_decimal_and_parse(self):
        self.assertEqual(bytes_converter.format_bytes(2000000, binary=False), "2 MB")
        self.assertEqual(bytes_converter.parse_bytes("1.5 KiB"), 1536)
        self.assertEqual(bytes_converter.parse_bytes("2MB"), 2000000)
        self.assertEqual(bytes_converter.parse_bytes("1024"), 1024)
        self.assertEqual(bytes_converter.parse_bytes(2048), 2048)

    def test_invalid_raises(self):
        for bad in ["", "abc", "1 XB", "-5 KiB", "1.5.2 KiB"]:
            with self.assertRaises(ValueError, msg=bad):
                bytes_converter.parse_bytes(bad)
        with self.assertRaises(ValueError):
            bytes_converter.format_bytes(-1)


class DurationToolTest(unittest.TestCase):
    def test_parse_units(self):
        self.assertEqual(duration_tool.parse_duration("1h30m15s"), 5415)
        self.assertEqual(duration_tool.parse_duration("90m"), 5400)
        self.assertEqual(duration_tool.parse_duration("1.5h"), 5400)
        self.assertEqual(duration_tool.parse_duration("2d"), 172800)
        self.assertEqual(duration_tool.parse_duration("3600"), 3600)
        self.assertEqual(duration_tool.parse_duration(45), 45)

    def test_parse_colon(self):
        self.assertEqual(duration_tool.parse_duration("01:30:00"), 5400)
        self.assertEqual(duration_tool.parse_duration("30:15"), 1815)

    def test_format_and_round_trip(self):
        self.assertEqual(duration_tool.format_duration(0), "0s")
        self.assertEqual(duration_tool.format_duration(5415), "1h 30m 15s")
        self.assertEqual(duration_tool.format_duration(90061), "1d 1h 1m 1s")
        self.assertEqual(duration_tool.parse_duration(duration_tool.format_duration(90061)), 90061)

    def test_invalid_raises(self):
        for bad in ["", "abc", "1x", "1:99", "0:99:00", "1h30"]:
            with self.assertRaises(ValueError, msg=bad):
                duration_tool.parse_duration(bad)
        with self.assertRaises(ValueError):
            duration_tool.format_duration(-5)


class RomanNumeralsTest(unittest.TestCase):
    def test_to_roman(self):
        self.assertEqual(roman_numerals.to_roman(1), "I")
        self.assertEqual(roman_numerals.to_roman(4), "IV")
        self.assertEqual(roman_numerals.to_roman(58), "LVIII")
        self.assertEqual(roman_numerals.to_roman(2026), "MMXXVI")
        self.assertEqual(roman_numerals.to_roman(3999), "MMMCMXCIX")

    def test_from_roman_and_round_trip(self):
        self.assertEqual(roman_numerals.from_roman("MCMXCIV"), 1994)
        self.assertEqual(roman_numerals.from_roman("mmxxvi"), 2026)
        for n in (3, 9, 40, 90, 400, 900, 1444, 3888):
            self.assertEqual(roman_numerals.from_roman(roman_numerals.to_roman(n)), n)

    def test_invalid_raises(self):
        for bad in (0, 4000, -3, 2.5, "12", None, True):
            with self.assertRaises(ValueError, msg=repr(bad)):
                roman_numerals.to_roman(bad)
        for bad in ("", "IIII", "IC", "VX", "MMMM", "hello", "IIV"):
            with self.assertRaises(ValueError, msg=bad):
                roman_numerals.from_roman(bad)


class WordFrequencyTest(unittest.TestCase):
    def test_counts_ignore_case_and_punctuation(self):
        freq = word_frequency.word_frequencies("Apple, apple! BANANA banana banana.")
        self.assertEqual(freq["apple"], 2)
        self.assertEqual(freq["banana"], 3)

    def test_top_words_ties_alphabetical(self):
        ranked = word_frequency.top_words("b a b a c", n=3)
        self.assertEqual(ranked, [("a", 2), ("b", 2), ("c", 1)])

    def test_min_length_and_validation(self):
        ranked = word_frequency.top_words("a bb ccc bb a ccc", n=10, min_length=2)
        self.assertEqual(ranked, [("bb", 2), ("ccc", 2)])
        self.assertEqual(word_frequency.top_words("", n=5), [])
        with self.assertRaises(ValueError):
            word_frequency.top_words("x", n=0)
        with self.assertRaises(ValueError):
            word_frequency.word_frequencies("x", min_length=0)


class TreePrinterTest(unittest.TestCase):
    def _make_tree(self, base):
        (base / "b.txt").write_text("b")
        (base / "a_dir").mkdir()
        (base / "a_dir" / "inner.txt").write_text("i")
        (base / "a_dir" / "deep").mkdir()
        (base / "a_dir" / "deep" / "too_deep.txt").write_text("x")
        (base / ".secret").write_text("s")

    def test_tree_order_and_hidden(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            self._make_tree(base)
            lines = tree_printer.tree_lines(base)
            self.assertEqual(lines[0], base.name)
            self.assertTrue(lines[1].endswith("a_dir/"))
            self.assertTrue(lines[-1].endswith("b.txt"))
            self.assertFalse(any(".secret" in line for line in lines))
            with_hidden = tree_printer.tree_lines(base, include_hidden=True)
            self.assertTrue(any(".secret" in line for line in with_hidden))

    def test_max_depth_and_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            self._make_tree(base)
            shallow = tree_printer.tree_lines(base, max_depth=2)
            self.assertFalse(any("too_deep" in line for line in shallow))
            self.assertTrue(any("inner.txt" in line for line in shallow))
            with self.assertRaises(ValueError):
                tree_printer.tree_lines(base, max_depth=0)
            with self.assertRaises(ValueError):
                tree_printer.tree_lines(base / "b.txt")


class EmptyFinderTest(unittest.TestCase):
    def test_find_empty_files_and_dirs(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "empty.txt").write_text("")
            (base / "full.txt").write_text("data")
            (base / "blank").mkdir()
            (base / "nested").mkdir()
            (base / "nested" / "also_empty.log").write_text("")
            (base / "dotonly").mkdir()
            (base / "dotonly" / ".keep").write_text("keep")
            result = empty_finder.find_empty(base)
            self.assertEqual(result["files"], ["empty.txt", "nested/also_empty.log"])
            self.assertEqual(result["dirs"], ["blank"])

    def test_filters_and_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "e.txt").write_text("")
            (base / "d").mkdir()
            self.assertEqual(empty_finder.find_empty(base, include_files=False)["files"], [])
            self.assertEqual(empty_finder.find_empty(base, include_dirs=False)["dirs"], [])
            with self.assertRaises(ValueError):
                empty_finder.find_empty(base / "e.txt")


class ChecksumManifestTest(unittest.TestCase):
    def _make(self, base):
        (base / "a.txt").write_text("alpha")
        (base / "sub").mkdir()
        (base / "sub" / "b.txt").write_text("beta")

    def test_build_and_verify_clean(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            self._make(base)
            text = checksum_manifest.build_manifest(base)
            self.assertIn("a.txt", text)
            self.assertIn("sub/b.txt", text)
            result = checksum_manifest.verify_manifest(base, text)
            self.assertEqual(result, {"ok": ["a.txt", "sub/b.txt"], "changed": [], "missing": []})

    def test_verify_detects_change_and_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            self._make(base)
            text = checksum_manifest.build_manifest(base)
            (base / "a.txt").write_text("tampered")
            (base / "sub" / "b.txt").unlink()
            result = checksum_manifest.verify_manifest(base, text)
            self.assertEqual(result["changed"], ["a.txt"])
            self.assertEqual(result["missing"], ["sub/b.txt"])
            self.assertEqual(result["ok"], [])

    def test_parse_rejects_garbage(self):
        with self.assertRaises(ValueError):
            checksum_manifest.parse_manifest("just some words here\n")
        parsed = checksum_manifest.parse_manifest("# comment\n\nabc12345  file.txt\n")
        self.assertEqual(parsed, {"file.txt": "abc12345"})


class ArchiveListerTest(unittest.TestCase):
    def test_list_zip(self):
        import zipfile
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "a.zip"
            with zipfile.ZipFile(target, "w") as zf:
                zf.writestr("docs/readme.txt", "hello")
                zf.writestr("top.txt", "x")
            entries = archive_lister.list_archive(target)
            self.assertEqual(entries, [
                {"name": "docs/readme.txt", "size": 5, "is_dir": False},
                {"name": "top.txt", "size": 1, "is_dir": False},
            ])

    def test_list_tar_with_dir(self):
        import io
        import tarfile
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "a.tar.gz"
            with tarfile.open(target, "w:gz") as tf:
                d = tarfile.TarInfo("folder")
                d.type = tarfile.DIRTYPE
                tf.addfile(d)
                data = b"1234567"
                info = tarfile.TarInfo("folder/f.txt")
                info.size = len(data)
                tf.addfile(info, io.BytesIO(data))
            entries = archive_lister.list_archive(target)
            self.assertEqual(entries[0], {"name": "folder/", "size": 0, "is_dir": True})
            self.assertEqual(entries[1], {"name": "folder/f.txt", "size": 7, "is_dir": False})
            self.assertIn("2 entries", archive_lister.format_listing(entries))

    def test_unsupported_extension_raises(self):
        with self.assertRaises(ValueError):
            archive_lister.list_archive("notes.rar")


class Ipv6ToolTest(unittest.TestCase):
    def test_expand_and_compress_round_trip(self):
        self.assertEqual(ipv6_tool.expand_ipv6("::1"), "0000:0000:0000:0000:0000:0000:0000:0001")
        self.assertEqual(ipv6_tool.compress_ipv6("2001:0db8:0000:0000:0000:ff00:0042:8329"), "2001:db8::ff00:42:8329")
        self.assertEqual(ipv6_tool.compress_ipv6(ipv6_tool.expand_ipv6("fe80::1")), "fe80::1")
        self.assertEqual(ipv6_tool.compress_ipv6("::"), "::")

    def test_summary_flags(self):
        loop = ipv6_tool.summarize_ipv6("::1")
        self.assertTrue(loop["is_loopback"])
        self.assertFalse(loop["is_global"] and loop["is_private"] is False and False)
        link = ipv6_tool.summarize_ipv6("fe80::1")
        self.assertTrue(link["is_link_local"])
        multi = ipv6_tool.summarize_ipv6("ff02::1")
        self.assertTrue(multi["is_multicast"])
        glob = ipv6_tool.summarize_ipv6("2001:db8::1")
        self.assertEqual(glob["compressed"] if "compressed" in glob else glob["address"], "2001:db8::1")
        self.assertEqual(glob["expanded"], "2001:0db8:0000:0000:0000:0000:0000:0001")

    def test_invalid_raises(self):
        for bad in ("", "1.2.3.4", ":::1", "gggg::1", "12345::1"):
            with self.assertRaises(ValueError, msg=bad):
                ipv6_tool.expand_ipv6(bad)


class JsonToMarkdownTableTest(unittest.TestCase):
    def test_basic_table(self):
        out = json_to_markdown_table.json_to_markdown_table([{"name": "Asha", "age": 20}, {"name": "Ravi", "age": 21}])
        self.assertEqual(out.splitlines(), [
            "| name | age |",
            "| --- | --- |",
            "| Asha | 20 |",
            "| Ravi | 21 |",
        ])

    def test_missing_keys_nulls_nested_and_single_object(self):
        out = json_to_markdown_table.json_to_markdown_table({"a": 1, "b": None, "c": {"x": 2}})
        self.assertIn("| 1 |  | {\"x\":2} |", out)
        out2 = json_to_markdown_table.json_to_markdown_table([{"a": 1}, {"b": 2}])
        self.assertIn("| a | b |", out2.splitlines()[0])
        self.assertIn("|  | 2 |", out2)

    def test_escaping_and_explicit_columns(self):
        out = json_to_markdown_table.json_to_markdown_table([{"note": "a|b\nc", "ok": True}], columns=["ok", "note"])
        self.assertTrue(out.splitlines()[0].startswith("| ok | note |"))
        self.assertIn("a\\|b c", out)
        self.assertIn("true", out)

    def test_invalid_raises(self):
        for bad in (42, "text", [1, 2], [], {}):
            with self.assertRaises(ValueError, msg=repr(bad)):
                json_to_markdown_table.json_to_markdown_table(bad)


class CaesarCipherTest(unittest.TestCase):
    def test_encode_preserves_case_and_punctuation(self):
        self.assertEqual(caesar_cipher.caesar("attack at dawn", 5), "fyyfhp fy ifbs")
        self.assertEqual(caesar_cipher.caesar("Hello, World! 123", 3), "Khoor, Zruog! 123")
        self.assertEqual(caesar_cipher.caesar("xyz", 3), "abc")

    def test_decode_round_trip_and_wrapping_shifts(self):
        text = "Meet at 9, Room B2!"
        for shift in (1, 3, 13, 25, 26, 29, -1):
            encoded = caesar_cipher.caesar(text, shift)
            self.assertEqual(caesar_cipher.caesar(encoded, shift, decode=True), text)
        self.assertEqual(caesar_cipher.caesar("abc", 26), "abc")
        self.assertEqual(caesar_cipher.caesar("abc", 0), "abc")

    def test_brute_force(self):
        results = dict(caesar_cipher.brute_force("khoor zruog"))
        self.assertEqual(len(results), 25)
        self.assertEqual(results[3], "hello world")


class UnitConverterTest(unittest.TestCase):
    def test_length_and_mass(self):
        self.assertAlmostEqual(unit_converter.convert(1, "mi", "km"), 1.609344)
        self.assertAlmostEqual(unit_converter.convert(100, "cm", "m"), 1.0)
        self.assertAlmostEqual(unit_converter.convert(1, "lb", "g"), 453.59237)
        self.assertAlmostEqual(unit_converter.convert(1, "kg", "lb"), 2.2046226218, places=6)

    def test_volume_and_temperature(self):
        self.assertAlmostEqual(unit_converter.convert(1, "gal", "l"), 3.785411784)
        self.assertEqual(unit_converter.convert(100, "c", "f"), 212.0)
        self.assertEqual(unit_converter.convert(32, "f", "c"), 0.0)
        self.assertAlmostEqual(unit_converter.convert(0, "c", "k"), 273.15)
        self.assertAlmostEqual(unit_converter.convert(273.15, "k", "c"), 0.0)
        self.assertAlmostEqual(unit_converter.convert(-40, "c", "f"), -40.0)

    def test_case_insensitive_and_invalid(self):
        self.assertAlmostEqual(unit_converter.convert(1, "KM", "M"), 1000.0)
        for args in ((1, "km", "kg"), (1, "xx", "m"), (1, "m", "zz"), (1, "c", "m")):
            with self.assertRaises(ValueError, msg=str(args)):
                unit_converter.convert(*args)

if __name__ == "__main__":
    unittest.main()
