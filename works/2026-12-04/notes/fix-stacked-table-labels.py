#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""为窄屏堆叠态的表格单元格注入可见列标签（--c 变量）。

背景：现代网页指南 responsive-table 要求窄屏堆叠时隐藏表头，
并把列名注入每个单元格。本脚本按「行内列序」注入列标签。
先清掉历史注入残留，再逐表重写，避免重复或错标。
"""
import io
import re

PATH = '/app/working/shared/showcase/works/2026-12-04/research/2026-12-04-pqc-migration-eight-giants.html'


def strip_labels(text):
    """删除所有已注入的 --c 声明，并清掉随之变空的 style 属性。"""
    text = re.sub(r"\s*--c:'[^']*';?", "", text)
    text = re.sub(r'\s*style=""', "", text)
    text = re.sub(r'style="(\s*)"', lambda m: 'style="%s"' % m.group(1), text)
    return text


def tag_tds(text, table_id, labels):
    pattern = r'(<table class="sheet" id="%s">)(.*?)(</table>)' % table_id
    found = re.search(pattern, text, re.S)
    assert found, table_id
    body = found.group(2)

    def row_repl(row_match):
        state = {'col': 0}

        def td_repl(td_match):
            label = labels[min(state['col'], len(labels) - 1)]
            state['col'] += 1
            whole = td_match.group(0)
            if 'style="' in whole:
                whole = whole.replace('style="', "style=\"--c:'%s'; " % label, 1)
            else:
                whole = whole[:-1] + " style=\"--c:'%s'\">" % label
            return whole

        return re.sub(r'<td\b[^>]*>', td_repl, row_match.group(0))

    body2 = re.sub(r'<tr\b.*?</tr>', row_repl, body, flags=re.S)
    return text[:found.start(2)] + body2 + text[found.end(2):], len(re.findall(r'<td\b', body2))


def main():
    text = io.open(PATH, encoding='utf-8').read()
    text = strip_labels(text)
    text, n1 = tag_tds(text, 'sheet-close', ['收盘／结算价', '涨跌'])
    text, n2 = tag_tds(text, 'sheet-policy', ['事件与数据'])
    text, n3 = tag_tds(text, 'sheet-gaps', ['素材给出的线索'])
    io.open(PATH, 'w', encoding='utf-8').write(text)
    print('td 数：close=%d policy=%d gaps=%d' % (n1, n2, n3))


if __name__ == '__main__':
    main()
