"""Build an offline Codex visualization fragment from a UTF-8 selection catalog."""
import argparse
import hashlib
import json
import re
from pathlib import Path

UI = {
    "en": dict(review="My configuration", next="Next", back="Back",
               send="Suggest settings", clear="Clear choice", notes="Other requirements",
               empty="No options selected", copy="Copy the selection into the chat",
               count="Selected: {n}", unspecified="Version unspecified",
               request="Propose settings for my selection. Leave skipped options open. Explain compatibility and verification. Design only."),
    "ru": dict(review="Моя комплектация", next="Дальше", back="Назад",
               send="Подобрать настройки", clear="Снять выбор", notes="Мои пожелания",
               empty="Пока ничего не выбрано", copy="Скопируй выбор в чат",
               count="Выбрано · {n}", unspecified="Версия не указана",
               request="Подбери настройки по моей комплектации. Неотмеченное оставь неопределённым. Укажи совместимость и проверку. Пока только проект."),
}


def string(obj, key):
    if not isinstance(obj, dict) or not isinstance(obj.get(key), str) or not obj[key].strip():
        raise ValueError(f"Expected text for {key}")
    return obj[key]


def items(obj, key):
    value = obj.get(key)
    if not isinstance(value, list) or not value:
        raise ValueError(f"Expected a nonempty list of {key}")
    return value


def prepare(catalog):
    string(catalog, "system")
    language = string(catalog, "language").lower().split("-")[0]
    translations = dict(UI.get(language, {}))
    overrides = catalog.get("ui", {})
    if not isinstance(overrides, dict):
        raise ValueError("ui must be an object")
    translations.update(overrides)
    for key in UI["en"]:
        string(translations, key)
    if "{n}" not in translations["count"]:
        raise ValueError("count must contain {n}")
    catalog["ui"] = translations
    catalog.setdefault("version", translations["unspecified"])
    string(catalog, "version")
    ids = set()
    for section in items(catalog, "sections"):
        string(section, "title")
        for group in items(section, "groups"):
            string(group, "title")
            if group.get("mode") not in ("one", "many"):
                raise ValueError("group mode must be one or many")
            for opt in items(group, "options"):
                oid = string(opt, "id")
                if not re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", oid) or oid in ids:
                    raise ValueError(f"Invalid or duplicate option ID: {oid}")
                ids.add(oid)
                for key in ("title", "detail"):
                    string(opt, key)
    return catalog


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalog", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        if args.output.resolve() == args.catalog.resolve():
            raise ValueError("Choose an output path different from the catalog")
        data = prepare(json.loads(args.catalog.read_text(encoding="utf-8-sig")))
        payload = json.dumps(data, ensure_ascii=True, separators=(",", ":"))
        scope = hashlib.sha256(payload.encode()).hexdigest()[:16]
        # Data stays inside an inert JSON script even when labels contain HTML.
        payload = payload.replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
        template = Path(__file__).resolve().parents[1] / "assets" / "picker.html"
        html = template.read_text(encoding="utf-8").replace("__SCOPE__", scope)
        args.output.write_text(html.replace("__CATALOG__", payload), encoding="utf-8")
    except (ValueError, OSError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    main()
