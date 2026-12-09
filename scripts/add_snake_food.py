"""Add blue decorative food along the generated contribution snake's path."""
import re
import sys
from pathlib import Path


def add_food(svg):
    duration = re.search(r'\.s\{[^}]*?linear\s+(\d+)ms\s+infinite', svg)
    head = re.search(r'@keyframes s0\{(.*?)\}\.s\.s0\{', svg)
    if not duration or not head:
        raise ValueError('Unexpected snake SVG format')
    points = []
    for selectors, x, y in re.findall(
        r'([\d.,%\s]+)\{transform:translate\((-?[\d.]+)px,\s*(-?[\d.]+)px\)\}',
        head.group(1),
    ):
        for percent in selectors.split(','):
            points.append((float(percent.strip().rstrip('%')), float(x), float(y)))
    points.sort()
    if len(points) < 2:
        raise ValueError('Snake path is missing')
    styles, circles = [], []
    previous = 0.0
    for i, hit in enumerate((12, 24, 36, 65, 80)):
        for left, right in zip(points, points[1:]):
            if left[0] <= hit <= right[0] and right[0] > left[0]:
                ratio = (hit - left[0]) / (right[0] - left[0])
                x = left[1] + ratio * (right[1] - left[1])
                y = left[2] + ratio * (right[2] - left[2])
                if abs(right[1] - left[1]) >= abs(right[2] - left[2]) and right[1] != left[1]:
                    x = round(x / 16) * 16
                    ratio = (x - left[1]) / (right[1] - left[1])
                elif right[2] != left[2]:
                    y = round(y / 16) * 16
                    ratio = (y - left[2]) / (right[2] - left[2])
                hit = left[0] + ratio * (right[0] - left[0])
                x += 8
                y += 8
                break
        else:
            raise ValueError('Could not find a food position')
        styles.append(
            f'@keyframes food{i}{{0%{{visibility:hidden}}'
            f'{previous:.2f}%{{visibility:visible}}{hit:.2f}%,100%{{visibility:hidden}}}}'
            f'.food{i}{{animation:food{i} {duration.group(1)}ms steps(1,end) infinite}}'
        )
        circles.append(f'<circle class="food{i}" cx="{x:.2f}" cy="{y:.2f}" r="6" fill="#2456D9" stroke="#FFFFFF" stroke-width="1"/>')
        previous = float(hit)
    svg = svg.replace('</style>', ''.join(styles) + '</style>', 1)
    marker = '<rect class="s s0"'
    if marker not in svg:
        raise ValueError('Snake head not found')
    return svg.replace(marker, ''.join(circles) + marker, 1)


if __name__ == '__main__':
    path = Path(sys.argv[1])
    path.write_text(add_food(path.read_text(encoding='utf-8')), encoding='utf-8')

