
import csv
import json
import io


def csv_to_records(text):
    reader = csv.DictReader(io.StringIO(text))
    return list(reader)


def parse_settings(lines):
    result = {}
    current_key = None

    for line in lines:
        line = line.strip()

        if not line or line.startswith("#"):
            continue

        if line.startswith("- "):
            if current_key is not None:
                result[current_key].append(
                    parse_value(line[2:].strip())
                )
            continue

        if ":" in line:
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()

            if not value:
                result[key] = []
                current_key = key
            else:
                result[key] = parse_value(value)
                current_key = None

    return result


def parse_value(value):
    value = value.split("#", 1)[0].strip()

    if value.lower() in ("true", "yes"):
        return True

    if value.lower() in ("false", "no"):
        return False

    if value.isdigit():
        return int(value)

    try:
        if "." in value:
            return float(value)
    except ValueError:
        pass

    return value


def merge_by_key(rows, extra, key):
    result = []

    for row in rows:
        new_row = extra.get(row.get(key), {})
        merged = dict(new_row)
        merged.update(row)
        result.append(merged)

    return result


def records_to_json(records):
    return json.dumps(
        records,
        ensure_ascii=False,
        indent=2,
        sort_keys=True
    )
