"""Compare the Russian adaptation with the English source. Run with python3 ci/check_ru.py."""
import re
from collections import Counter

from audit_locale import FILES, parse_cfg

# Russian plural branches differ from English. Only the parameter must match.
TOKEN = re.compile(r"__\d+__|__CONTROL__[\w-]+__|__plural_for_parameter__\d+__")


def main():
    failures = []
    for path in FILES.values():
        source = parse_cfg(path)
        target = parse_cfg(path.parent.parent / "ru" / path.name)
        for key in sorted(source.keys() ^ target.keys()):
            missing = "ru" if key in source else "en"
            failures.append(f"{path.name}: {key} missing in {missing}")
        for key in sorted(source.keys() & target.keys()):
            if Counter(TOKEN.findall(source[key])) != Counter(TOKEN.findall(target[key])):
                failures.append(f"{path.name}: {key} has mismatched placeholders")
        print(f"{path.name}: {len(source)} English keys, {len(target)} Russian keys")
    if failures:
        raise SystemExit("\n".join(failures))


if __name__ == "__main__":
    main()
