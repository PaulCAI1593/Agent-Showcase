# -*- coding: utf-8 -*-
"""表格生成助手：统一产出带 data-label 的语义表格（移动端堆叠布局依赖该属性）。"""


def table(caption, headers, rows, aria, cls=""):
    """headers: 列名列表；rows: 每行 = [行首 th 内容, 单元格1, 单元格2, ...]
    单元格可为字符串，或 {'v': 文本, 'cls': 类名, 'html': 原始 HTML}。"""
    out = []
    out.append('<div class="tbl-wrap" tabindex="0" role="region" aria-label="%s">' % aria)
    out.append('<table class="tbl%s">' % ((" " + cls) if cls else ""))
    out.append('<caption>%s</caption>' % caption)
    out.append('<thead><tr>')
    for h in headers:
        out.append('<th scope="col">%s</th>' % h)
    out.append('</tr></thead>')
    out.append('<tbody>')
    for row in rows:
        out.append('<tr>')
        out.append('<th scope="row">%s</th>' % row[0])
        for i, cell in enumerate(row[1:]):
            label = headers[i + 1] if i + 1 < len(headers) else headers[-1]
            if isinstance(cell, dict):
                attrs = ' data-label="%s"' % label
                if cell.get("cls"):
                    attrs += ' class="%s"' % cell["cls"]
                out.append('<td%s>%s</td>' % (attrs, cell.get("html", cell.get("v", ""))))
            else:
                out.append('<td data-label="%s">%s</td>' % (label, cell))
        out.append('</tr>')
    out.append('</tbody></table>')
    out.append('</div>')
    return "\n".join(out)


def book(name):
    """行首账本标记。"""
    return '<span class="book">%s</span>' % name
