import json, pathlib
d = json.loads(pathlib.Path("/app/working/shared/showcase/works/2026-11-25/notes/qa-audit.json").read_text(encoding="utf-8"))
print("contrast_total", d["contrast_total"], "fail", len(d["contrast_fail"]), "min", d["contrast_min"])
for f in d["contrast_fail"][:8]:
    print("  FAIL", f)
print("targets_total", d["targets_total"], "fail", len(d["targets_fail"]))
for f in d["targets_fail"][:8]:
    print("  FAIL", f)
print("timeline_keyboard", d["timeline_keyboard"])
print("timeline_click_stop4", d["timeline_click_stop4"])
print("switch_cobalt", d["switch_cobalt"])
print("switch_both", d["switch_both"])
print("metric_expand", d["metric_expand"])
print("tabs", d["tabs"])
print("touch_drag", d["touch_drag"])
print("touch_metric", d["touch_metric"])
print("reduced", d["reduced_motion"])
print("js_err", d["js_errors_desktop"])
print("hscroll", d["hscroll_desktop"], d["hscroll_mobile"])
