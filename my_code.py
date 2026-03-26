import matplotlib.pyplot as plt
import numpy as np

tablets_compact = [
    {
        "model": "iPad Pro 12.9",
        "screen_size_in": 12.9,
        "resolution_px": "2732x2048",
        "ram_gb": 16,
        "storage_gb": 256,
        "battery_mah": 10758,
        "weight_g": 682,
        "stylus_support": True,
        "price_rub": 119990,
    },
    {
        "model": "Samsung Galaxy Tab S9 Ultra",
        "screen_size_in": 14.6,
        "resolution_px": "2960x1848",
        "ram_gb": 12,
        "storage_gb": 256,
        "battery_mah": 11200,
        "weight_g": 732,
        "stylus_support": True,
        "price_rub": 99990,
    },
    {
        "model": "Microsoft Surface Pro 9",
        "screen_size_in": 13.0,
        "resolution_px": "2880x1920",
        "ram_gb": 16,
        "storage_gb": 512,
        "battery_mah": 5070,
        "weight_g": 891,
        "stylus_support": True,
        "price_rub": 129990,
    },
    {
        "model": "Xiaomi Pad 6",
        "screen_size_in": 11.0,
        "resolution_px": "2880x1800",
        "ram_gb": 8,
        "storage_gb": 256,
        "battery_mah": 8840,
        "weight_g": 490,
        "stylus_support": False,
        "price_rub": 39990,
    },
]

characteristics = [
    {"key": "screen_size_in", "name": "Диагональ экрана", "weight": 0.10},
    {"key": "display_ppi", "name": "Плотность пикселей", "weight": 0.20},
    {"key": "ram_gb", "name": "Оперативная память", "weight": 0.20},
    {"key": "storage_gb", "name": "Встроенная память", "weight": 0.20, "scale": "sqrt"},
    {"key": "battery_mah", "name": "Аккумулятор", "weight": 0.15},
    {"key": "weight_g", "name": "Вес", "weight": 0.15, "reverse": True},
]


def get_models(items):
    return [item["model"] for item in items]


def get_ppi(resolution, diagonal):
    width, height = map(int, resolution.split("x"))
    return (width ** 2 + height ** 2) ** 0.5 / diagonal


def get_value(item, key):
    if key == "display_ppi":
        return get_ppi(item["resolution_px"], item["screen_size_in"])
    value = item[key]
    if isinstance(value, bool):
        return int(value)
    return value


def get_values(items, specs):
    values = []
    for item in items:
        row = []
        for spec in specs:
            row.append(get_value(item, spec["key"]))
        values.append(row)
    return values


def get_normal(values, specs):
    normal = []
    base_values = values[0]
    for item in values:
        row = []
        for index, value in enumerate(item):
            base_value = base_values[index]
            spec = specs[index]
            if spec.get("reverse", False):
                ratio = base_value / value if value > 0 else 1.0
            else:
                ratio = value / base_value if base_value > 0 else 1.0
            if spec.get("scale") == "sqrt":
                ratio = ratio ** 0.5
            row.append(round(ratio, 2))
        normal.append(row)
    return normal


def get_quality(normal, specs):
    result = []
    for item in normal:
        total = 0
        for index, value in enumerate(item):
            total += value * specs[index]["weight"]
        result.append(round(total, 2))
    return result


def create_bar(models, values):
    plt.figure(figsize=(10, 6))
    plt.bar(models, values, color='steelblue')
    plt.xlabel("Модель")
    plt.ylabel("Kту")
    plt.title("Коэффициент технического уровня")
    plt.xticks(rotation=15, ha="right")
    plt.tight_layout()
    plt.show()


def create_radial(models, names, values):
    radial_values = [item + item[:1] for item in values]
    angles = np.linspace(0, 2 * np.pi, len(names), endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(projection="polar"))
    for item in radial_values:
        ax.plot(angles, item, 'o-', linewidth=2)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(names, fontsize=10)
    ax.legend(models, loc="upper right", bbox_to_anchor=(1.3, 1.1))
    plt.title("Сравнение характеристик")
    plt.show()


def main():
    models = get_models(tablets_compact)
    names = [spec["name"] for spec in characteristics]
    values = get_values(tablets_compact, characteristics)
    normal_values = get_normal(values, characteristics)
    quality = get_quality(normal_values, characteristics)

    print("Коэффициент технического уровня:")
    for model, value in zip(models, quality):
        print(f"{model}: {value}")

    create_bar(models, quality)
    create_radial(models, names, normal_values)


if __name__ == "__main__":
    main()