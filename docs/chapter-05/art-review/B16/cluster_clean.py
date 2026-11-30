"""Conservative logical-pixel speckle removal for already paletted scene art.

Replace only tiny 4-connected islands with a similar adjacent swatch. No blur,
palette interpolation, resampling, line thickening or new RGB colors.
"""

from collections import Counter, deque

from PIL import Image


def clean_small_clusters(image: Image.Image, max_area: int = 10,
                         max_delta: int = 56) -> tuple[Image.Image, int]:
    assert image.mode == "RGB"
    width, height = image.size
    old = list(image.getdata())
    new = old.copy()
    visited = bytearray(width * height)
    replacements = 0

    def four_neighbors(index):
        x, y = index % width, index // width
        if x > 0:
            yield index - 1
        if x < width - 1:
            yield index + 1
        if y > 0:
            yield index - width
        if y < height - 1:
            yield index + width

    for start in range(width * height):
        if visited[start]:
            continue
        swatch = old[start]
        visited[start] = 1
        component = [start]
        queue = deque([start])
        while queue:
            idx = queue.popleft()
            for nxt in four_neighbors(idx):
                if not visited[nxt] and old[nxt] == swatch:
                    visited[nxt] = 1
                    queue.append(nxt)
                    component.append(nxt)
        if len(component) > max_area:
            continue
        adjacent = Counter()
        for idx in component:
            for nxt in four_neighbors(idx):
                other = old[nxt]
                if other == swatch:
                    continue
                if sum((a - b) ** 2 for a, b in zip(swatch, other)) <= max_delta ** 2:
                    adjacent[other] += 1
        if not adjacent:
            continue
        replacement, votes = adjacent.most_common(1)[0]
        if votes < max(2, len(component) // 2):
            continue
        for idx in component:
            new[idx] = replacement
        replacements += len(component)
    result = Image.new("RGB", image.size)
    result.putdata(new)
    return result, replacements
