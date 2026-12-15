"""Run from the repository root: python -m unittest discover -s perks/tests"""
import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

PERKS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PERKS))

import build  # noqa: E402

SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">{}</svg>'
SHAPE = '<path d="M2 2h20v20z"/>'


class CatalogueTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "perks"
        shutil.copytree(PERKS, self.root, ignore=shutil.ignore_patterns("tests", "__pycache__"))
        self.path = next((self.root / "items").rglob("obsidian.json"))

    def edit(self, change, path=None):
        path = path or self.path
        value = json.loads(path.read_text(encoding="utf-8"))
        change(value)
        path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")

    def run_main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = build.main(argv, self.root)
        return code, out.getvalue(), err.getvalue()

    def fails(self, message, change=None, path=None):
        if change:
            self.edit(change, path)
        with self.assertRaisesRegex(ValueError, message):
            build.build(self.root)


class ValidCatalogue(CatalogueTest):
    def test_current_files_are_valid_and_fresh(self):
        self.assertEqual(self.run_main("--check")[0], 0)

    def test_build_is_deterministic(self):
        self.run_main()
        first = (self.root / "perks.json").read_bytes()
        self.run_main()
        self.assertEqual(first, (self.root / "perks.json").read_bytes())
        self.assertEqual(first, (PERKS / "perks.json").read_bytes().replace(b"\r\n", b"\n"))

    def test_no_offer_is_lost(self):
        outputs, items = build.build(self.root)
        files = {p.stem for p in (self.root / "items").rglob("*.json")}
        self.assertEqual(files, {p["id"] for p in outputs["perks.json"]["perks"]})
        self.assertEqual(files, {p["id"] for p in outputs["index.json"]["items"]})
        self.assertEqual(len(files), len(items))

    def test_app_sees_term_renewal_and_restrictions(self):
        outputs, items = build.build(self.root)
        perks = {p["id"]: p for p in outputs["perks.json"]["perks"]}
        for item in items:
            perk = perks[item["id"]]
            for lang in build.LANGS:
                shown = "\n".join(perk["benefits"][lang] + perk["requirements"][lang])
                for text in (item["duration"][lang], item["renewal"][lang],
                             *item["restrictions"][lang], *item["verification"][lang]):
                    self.assertIn(text, shown, item["id"])

    def test_v1_contract_has_no_unknown_fields(self):
        outputs, _ = build.build(self.root)
        for perk in outputs["perks.json"]["perks"]:
            self.assertLessEqual(set(perk), {*build.LEGACY, "until"})
            self.assertNotIn("kind", perk)

    def test_end_date_reaches_the_app(self):
        def change(item):
            item["expiresAt"] = "2027-01-31"
            for lang in build.LANGS:
                item["duration"][lang] = "31.01.2027"
        self.edit(change)
        outputs, _ = build.build(self.root)
        perk = next(p for p in outputs["perks.json"]["perks"] if p["id"] == "obsidian")
        self.assertEqual(perk["until"], "2027-01-31")


class LawfulExceptions(CatalogueTest):
    def test_international_name(self):
        self.edit(lambda i: i.update(name="Obsidian"))
        build.build(self.root)

    def test_missing_official_logo(self):
        self.edit(lambda i: i.pop("logo"))
        (self.root / "logos" / "obsidian.svg").unlink()
        self.run_main()
        code, out, _ = self.run_main("--check")
        self.assertEqual(code, 0)
        self.assertIn("obsidian has no logo", out)

    def test_unpublished_price(self):
        def change(item):
            item["priceNote"] = {"ru": "Цена видна при оплате", "kz": "Баға төлем кезінде көрінеді",
                                 "en": "The price appears at checkout"}
        self.fails("needs a price", change)
        self.edit(lambda i: i.update(priceUnknown=True))
        build.build(self.root)


class BrokenItems(CatalogueTest):
    def test_missing_language(self):
        self.fails("'kz' is a required property", lambda i: i["summary"].pop("kz"))

    def test_blank_text(self):
        self.fails("does not match", lambda i: i["summary"].update(kz="  "))

    def test_different_list_lengths(self):
        self.fails("different lengths", lambda i: i["steps"]["kz"].pop())

    def test_untranslated_kazakh(self):
        self.fails("same text as Russian", lambda i: i["description"].update(kz=i["description"]["ru"]))

    def test_untranslated_english(self):
        self.fails("not translated to English",
                   lambda i: i["description"].update(en=i["description"]["ru"]))

    def test_numbers_differ(self):
        self.fails("numbers differ", lambda i: i["summary"].update(
            en=i["summary"]["en"].replace("40", "45")))

    def test_placeholder(self):
        self.fails("placeholder", lambda i: i["description"].update(en="TODO write this"))

    def test_unknown_price(self):
        self.fails("price", lambda i: i.update(price="cheap"))

    def test_paid_offer_without_price_note(self):
        self.fails("priceNote", lambda i: i.pop("priceNote"))

    def test_missing_sources(self):
        self.fails("sources", lambda i: i.pop("sources"))

    def test_only_third_party_sources(self):
        self.fails("official site", lambda i: i.update(sources=["https://blog.test/obsidian"]))

    def test_insecure_link(self):
        self.fails("url", lambda i: i.update(url="http://obsidian.md"))

    def test_unknown_field(self):
        self.fails("Additional properties", lambda i: i.update(note="x"))

    def test_bad_date(self):
        self.fails("is not a 'date'", lambda i: i.update(lastVerified="2026-02-30"))

    def test_verified_in_the_future(self):
        self.fails("later than", lambda i: i.update(lastVerified="2099-01-01"))

    def test_expired_offer(self):
        self.fails("expired", lambda i: i.update(expiresAt="2020-01-01"))

    def test_open_ended_term_with_end_date(self):
        def change(item):
            item["expiresAt"] = "2099-01-01"
            item["duration"] = {"ru": "бессрочно", "kz": "мерзімсіз", "en": "forever"}
        self.fails("promises no end", change)

    def test_term_names_another_date(self):
        def change(item):
            item["expiresAt"] = "2099-01-01"
            item["duration"] = {lang: "31.12.2098" for lang in build.LANGS}
        self.fails("another date", change)

    def test_end_date_only_in_text(self):
        self.fails("expiresAt is missing", lambda i: i.update(
            duration={lang: "31.12.2098" for lang in build.LANGS}))

    def test_renewal_without_payment(self):
        self.fails("payment method", lambda i: i.update(paymentRequired="no"))

    def test_unknown_region(self):
        self.fails("unknown region", lambda i: i.update(regions=["mars"]))

    def test_duplicate_json_key(self):
        self.path.write_text('{"id": "a", "id": "b"}', encoding="utf-8")
        self.fails("duplicate JSON key")

    def test_wrong_encoding(self):
        self.path.write_bytes('{"id": "Лань"}'.encode("cp1251"))
        self.fails("not UTF-8")


class BrokenCatalogue(CatalogueTest):
    def other(self):
        return next((self.root / "items").rglob("asana-student.json"))

    def test_unknown_category(self):
        self.fails("unknown category", lambda i: i.update(category="study"))

    def test_file_in_another_category(self):
        target = self.root / "items" / "dev" / self.path.name
        self.path.rename(target)
        self.fails("path mismatch")

    def test_duplicate_order(self):
        order = json.loads(self.path.read_text(encoding="utf-8"))["order"]
        self.fails("duplicate order", lambda i: i.update(order=order), self.other())

    def test_duplicate_provider(self):
        self.fails("already used", lambda i: i.update(provider="Obsidian"), self.other())

    def test_empty_category(self):
        title = {"ru": "Техника", "kz": "Техника", "en": "Hardware"}
        (self.root / "categories" / "hardware.json").write_text(
            json.dumps({"id": "hardware", "title": title}), encoding="utf-8")
        self.edit(lambda s: s["categoryOrder"].append("hardware"), self.root / "settings.json")
        self.fails("empty categories: hardware")

    def test_stale_generated_file(self):
        self.edit(lambda c: c["perks"].pop(), self.root / "perks.json")
        code, _, err = self.run_main("--check")
        self.assertEqual(code, 1)
        self.assertIn("Regenerate stale files: perks.json", err)


class BrokenLogos(CatalogueTest):
    def svg(self, message, body=SHAPE, template=SVG):
        (self.root / "logos" / "obsidian.svg").write_text(template.format(body), encoding="utf-8")
        self.fails(message)

    def test_missing(self):
        (self.root / "logos" / "obsidian.svg").unlink()
        self.fails("missing logo")

    def test_unused(self):
        (self.root / "logos" / "extra.svg").write_text(SVG.format(SHAPE), encoding="utf-8")
        self.fails("unused logos: extra.svg")

    def test_duplicate(self):
        shutil.copy(self.root / "logos" / "asana.svg", self.root / "logos" / "obsidian.svg")
        self.fails("repeats")

    def test_broken_xml(self):
        self.svg("broken SVG", "<path")

    def test_no_view_box(self):
        self.svg("viewBox", template='<svg xmlns="http://www.w3.org/2000/svg">{}</svg>')

    def test_stretched(self):
        self.svg("close to a square", template=SVG.replace("0 0 24 24", "0 0 90 20"))

    def test_script(self):
        self.svg("<script> is not allowed", "<script>alert(1)</script>")

    def test_embedded_raster(self):
        self.svg("<image> is not allowed", '<image href="data:image/png;base64,AA=="/>')

    def test_event_handler(self):
        self.svg("event handler", '<path onload="x()" d="M0 0h1v1z"/>')

    def test_external_link(self):
        self.svg("external link", '<use href="https://host.test/a.svg#b"/>')

    def test_missing_gradient(self):
        self.svg("bad reference", '<path fill="url(#none)" d="M0 0h1v1z"/>')

    def test_empty(self):
        self.svg("nothing to draw", "<g/>")

    def test_background_that_becomes_a_square(self):
        self.svg("solid square", '<rect width="24" height="24" fill="#123456"/>'
                                 '<path d="M6 6h12v12z"/>')

    def test_colours_without_color_suffix(self):
        self.svg("several colours", '<path fill="#f00" d="M0 0h9v9z"/>'
                                    '<path fill="#00f" d="M9 9h9v9z"/>')

    def test_fake_png(self):
        (self.root / "logos" / "codedex.png").write_bytes(b"<html>not found</html>")
        self.fails("not a PNG")


if __name__ == "__main__":
    unittest.main()
